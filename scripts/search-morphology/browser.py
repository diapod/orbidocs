"""Optional Chromium end-to-end checks on a trusted built multilingual site."""

import argparse
import json
import re
import threading
import unicodedata
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from socketserver import TCPServer
from urllib.parse import urlencode, urljoin

from playwright.sync_api import expect, sync_playwright

from compare import HERE, rows
from lexicon import digest


class Server(ThreadingHTTPServer):
    # This file server needs no reverse lookup of its numeric bind address.
    server_bind = TCPServer.server_bind


class Files(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


@contextmanager
def serve(site):
    with Server(("127.0.0.1", 0), partial(Files, directory=str(site))) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()
            thread.join()


def worker(site, locale):
    html = (site / locale / "index.html").read_text(encoding="utf-8")
    config = re.search(r'<script id="__config"[^>]*>(.*?)</script>', html, re.S)
    path = json.loads(config[1])["search"]
    return urljoin("/" + locale + "/", path)


def check_ui(browser, base, lang, query, target):
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    path = (lang + "/" if lang else "") + "doc/normative/20-vision/VISION/"
    page.goto(base + path + "?" + urlencode({"q": query}), wait_until="domcontentloaded")
    search = page.locator('[data-md-component="search-query"]')
    match = page.locator(f'.md-search-result__link[href$="#{target}"]').first
    match.wait_for(state="visible", timeout=30000)
    assert search.input_value() == query
    assert match.locator(".md-search-result__terms").count() == 0
    assert not errors, errors
    if lang:
        assert page.locator('a[href*="search/inflection/"]').count() == 1
        assert any(f"inflection.{lang}." in w.url for w in page.workers)
        assert not any(f"inflection.{other}." in w.url for w in page.workers
                       for other in ("cs", "pl") if other != lang)
        prefix, completion = {
            "pl": ("suwerenność uż", "suwerenność użytkownika"),
            "cs": ("suverenita už", "suverenita uživatele"),
        }[lang]
        hint = page.locator('[data-md-component="search-suggest"]')
        for form in ("NFC", "NFD"):
            value = unicodedata.normalize(form, prefix)
            expected = unicodedata.normalize(form, completion)
            search.fill(value)
            search.press("End")
            expect(hint).to_have_text(expected)
            search.press("ArrowRight")
            expect(search).to_have_value(expected)
        search.fill("P104-013")
        search.dispatch_event("keyup")
        page.locator(".md-search-result__link").filter(has_text="P104-013").first.wait_for()
        search.fill(unicodedata.normalize("NFD", query))
        search.dispatch_event("keyup")
        match.wait_for()
        match.click()
        page.wait_for_url(f"**#{target}")
    else:
        assert not any("inflection." in w.url for w in page.workers)
    assert not errors, errors
    page.close()


def run(site, channel):
    files = ("queries.tsv", "supplement.tsv")
    cases = [row for name in files for row in rows(name)]
    baseline = worker(site, "")
    report = {
        "index": digest(site / "search/search_index.json"),
        "fixtures": {name: digest(HERE / name) for name in files},
        "manifest": digest(site / "search/inflection/manifest.json"),
    }
    with serve(site) as base, sync_playwright() as pw:
        browser = pw.chromium.launch(channel=channel)
        report["browser"] = browser.version
        context = browser.new_context()
        context.route("**/*", lambda route: route.continue_()
                      if route.request.url.startswith(base) else route.abort())
        for lang, query, section in [
            ("pl", "użytkownicy dane", "suwerennosc-uzytkownika-i-jego-danych"),
            ("cs", "uživatelé data", "suverenita-uzivatele-a-jeho-dat"),
            ("", '"Sovereignty of intelligence and knowledge"', "sovereignty-of-intelligence-and-knowledge"),
        ]:
            check_ui(context, base, lang, query, section)
        page = context.new_page()
        page.goto(base + "search/inflection/pl-NOTICE.txt")
        probe = Path(__file__).with_name("probe.js").read_text(encoding="utf-8")
        for lang in ("pl", "cs"):
            report[lang] = page.evaluate(probe, {
                "workers": [baseline, worker(site, lang)],
                "cases": [c for c in cases if c["locale"] == lang],
            })
            before, after = report[lang]
            if after["first"] < max(before["first"], {"pl": 25, "cs": 30}[lang]):
                raise AssertionError(f"Retrieval regression in {lang}")
        browser.close()
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--channel", default="chrome")
    args = parser.parse_args()
    print(json.dumps(run(args.site.resolve(), args.channel), ensure_ascii=False, indent=2))
