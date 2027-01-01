"""Rehearse S8 with a single disposable HTTPS origin and a warm Chrome cache."""

import argparse
from base64 import b64encode
from contextlib import contextmanager
from hashlib import sha256
from http.client import HTTPConnection, HTTPSConnection
import json
import os
from pathlib import Path
import socket
import ssl
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from urllib.parse import urljoin, urlsplit

from transition import digest, inventory, stage

HOST = "127.0.0.1"
DEEP = "/pl/doc/normative/30-core-values/CORE-VALUES"
FRAGMENT = "suwerennosc-uzytkownika-i-jego-danych"
MISSING = "/cs/absent/nested/page/"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def activate(work, site):
    """Replace only the disposable server's document root."""
    pending = work / "next"
    pending.symlink_to(site, target_is_directory=True)
    pending.replace(work / "current")


@contextmanager
def preview(work):
    # No Caddy admin API, local CA installation or system certificate changes.
    def openssl(*args, data=b""):
        return subprocess.check_output(["openssl", *args], cwd=work, input=data)

    openssl("req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:prime256v1",
            "-nodes", "-days", "1", "-subj", f"/CN={HOST}", "-addext",
            f"subjectAltName=IP:{HOST}", "-keyout", "key.pem", "-out", "cert.pem")
    key = openssl("x509", "-in", "cert.pem", "-pubkey", "-noout")
    der = openssl("pkey", "-pubin", "-outform", "DER", data=key)
    pin = b64encode(sha256(der).digest()).decode()
    tls = ssl.create_default_context(cafile=str(work / "cert.pem"))
    with socket.socket() as a, socket.socket() as b:
        a.bind((HOST, 0))
        b.bind((HOST, 0))
        plain, secure = a.getsockname()[1], b.getsockname()[1]
    origin = f"https://{HOST}:{secure}"
    (work / "Caddyfile").write_text(f"""{{
    admin off
    auto_https off
    persist_config off
}}
http://:{plain} {{
    bind {HOST}
    redir {origin}{{uri}} 308
}}
https://:{secure} {{
    bind {HOST}
    tls cert.pem key.pem
    root * current
    header Cache-Control "max-age=600"
    file_server
    handle_errors 404 {{
        rewrite * /404.html
        file_server
    }}
}}
""".replace("    ", "\t"))
    env = dict(os.environ, HOME=str(work), XDG_CONFIG_HOME=str(work), XDG_DATA_HOME=str(work))
    with subprocess.Popen(["caddy", "run", "--config", "Caddyfile"], cwd=work, env=env) as server:
        try:
            for _ in range(100):
                require(server.poll() is None, "Caddy did not start")
                try:
                    with socket.create_connection((HOST, secure), timeout=1):
                        break
                except ConnectionRefusedError:
                    time.sleep(.05)
            else:
                raise TimeoutError("Caddy startup")
            yield origin, pin, plain, secure, tls
        finally:
            server.terminate()


def get(conn, path, status, tag=None):
    try:
        conn.request("GET", path, headers={"If-None-Match": tag} if tag else {})
        response = conn.getresponse()
        require(response.status == status, (path, status, response.status))
        return response.headers, response.read()
    finally:
        conn.close()


def probe(server, site, previous, retained):
    origin, _, plain, secure, tls = server

    def request(path, status=200, tag=None):
        return get(HTTPSConnection(HOST, secure, context=tls, timeout=15), path, status, tag)

    path = DEEP + "?q=test"
    headers, _ = get(HTTPConnection(HOST, plain, timeout=10), path, 308)
    require(headers["Location"] == origin + path, "HTTPS redirect")
    headers, _ = request(path, 308)
    require(urljoin(origin, headers["Location"]) == origin + DEEP + "/?q=test", "Slash redirect")
    require(request(MISSING, 404)[1] == (site / "404.html").read_bytes(), "Deep 404")
    for name in retained:
        require(request("/" + name)[1] == (site / name).read_bytes(), name)
    tags = {}
    for url in ("/", "/pl/", "/cs/", DEEP + "/?q=test", "/styles/extra.css",
                "/search/search_index.json", "/sitemap.xml"):
        name = url.split("?")[0][1:]
        path = site / name
        if path.is_dir():
            path /= "index.html"
        headers, body = request(url)
        require(body == path.read_bytes(), url)
        require(headers["Cache-Control"] == "max-age=600", url)
        tag = tags[url] = headers["ETag"]
        require(tag and not request(url, 304, tag)[1], url)
        if previous and path.suffix == ".html":
            require(request(url, 200, previous[url])[1] == body, "Stale validator " + url)
    return tags


def warm_cache(page, url, expected, mode):
    actual = page.evaluate("""async ([url, cache]) => {
        const response = await fetch(url, {cache})
        const sum = await crypto.subtle.digest("SHA-256", await response.arrayBuffer())
        return [...new Uint8Array(sum)].map(x => x.toString(16).padStart(2, "0")).join("")
    }""", [url, mode])
    require(actual == sha256(expected.read_bytes()).hexdigest(), ("HTML cache", url, mode))


def run(material, classic, work):
    if not __debug__:
        raise ValueError("Browser assertions require Python without -O")
    from playwright.sync_api import sync_playwright
    from inspect_ui import DIAGRAM, diagram
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search-morphology"))
    from browser import check_ui

    pair = work / "pair"
    report = stage(material, classic, pair)
    with preview(work) as server, sync_playwright() as pw:
        origin, pin, plain, secure, tls = server
        # Negative control. A plain directory swap strands cached HTML.
        for label, site in (("classic", classic), ("rollback", material)):
            activate(work, site)
            for name in report[label]["retained"]:
                get(HTTPSConnection(HOST, secure, context=tls, timeout=15), "/" + name, 404)
        browser = pw.chromium.launch(channel="chrome",
                                     args=["--ignore-certificate-errors-spki-list=" + pin])
        report["chrome"] = browser.version
        errors, external, metadata = [], set(), set()
        context = browser.new_context(service_workers="block")
        page = context.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))

        def inspect_response(response):
            url = urlsplit(response.url)
            if url.scheme not in ("http", "https"):
                return
            # Material treats repository statistics as optional. Preserve their
            # outcomes separately from resources needed to render the site.
            if url.hostname == "api.github.com" and url.path in (
                "/repos/diapod/orbidocs", "/repos/diapod/orbidocs/releases/latest"
            ):
                metadata.add((url.path, response.status))
                return
            if response.status >= 400 and (url.hostname != HOST or url.path != MISSING):
                errors.append((response.status, url.hostname, url.path))
            if url.hostname != HOST and response.ok:
                external.add(url.hostname)

        context.on("response", inspect_response)
        tags = previous = None
        for label, site in (("material", material), ("classic", pair / "classic"),
                            ("rollback", pair / "rollback")):
            print("Serving", label, file=sys.stderr, flush=True)
            activate(work, site)
            retained = report.get(label, {}).get("retained", {})
            tags = probe(server, site, tags, retained)
            if previous:
                print("Checking cached HTML", file=sys.stderr, flush=True)
                warm_cache(page, "/pl/", previous / "pl/index.html", "default")
                warm_cache(page, "/pl/", site / "pl/index.html", "no-cache")
            path = DEEP + f"?preview={label}#" + FRAGMENT
            response = page.goto(f"http://{HOST}:{plain}" + path)
            require(response.status == 200 and page.url == origin + path.replace("?", "/?"), page.url)
            page.locator("#" + FRAGMENT).wait_for()
            require(bool(page.locator("nav.s3-languages").count()) == (label == "classic"), label)
            warm_cache(page, "/pl/", site / "pl/index.html", "default")
            require(page.goto(origin + MISSING + "?preview=" + label).status == 404, "404 status")
            page.locator("article h1", has_text="404").wait_for()
            cold = browser.new_context(service_workers="block")
            cold.on("response", inspect_response)
            for lang, query, section in (
                ("pl", "użytkownicy dane", FRAGMENT),
                ("cs", "uživatelé data", "suverenita-uzivatele-a-jeho-dat"),
                ("", '"Sovereignty of intelligence and knowledge"', "sovereignty-of-intelligence-and-knowledge"),
            ):
                check_ui(cold, origin + "/", lang, query, section)
            cold.close()
            print("Checking diagram", file=sys.stderr, flush=True)
            page.goto(origin + "/" + DIAGRAM + "?preview=" + label)
            diagram(page, label == "classic")
            require(not errors, errors)
            report.setdefault("verified", []).append(label)
            previous = site
        browser.close()
        report["external"] = sorted(external)
        report["github_metadata"] = sorted(metadata)
    require(digest(inventory(material)) == report["rollback"]["original"], "Material changed")
    require(digest(inventory(classic)) == report["classic"]["original"], "Classic changed")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("material", type=Path)
    parser.add_argument("classic", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="orbidocs-s8-") as tmp:
        print(json.dumps(run(args.material.resolve(), args.classic.resolve(), Path(tmp)), indent=2))
