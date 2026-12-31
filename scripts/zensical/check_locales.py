"""Compare complete page and navigation inventories, including localized fallbacks."""

import argparse
from collections import Counter
from html import unescape
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote

from assemble import LANGUAGES
from hybrid import locale
from localized import BLOB, HREF

NAV = re.compile(r'<a href="([^"]*)" class="md-nav__link([^"]*)"([^>]*)>')
SWITCH = re.compile(r'<a rel="alternate" lang="(\w+)" hreflang="(\w+)" href="([^"]+)"([^>]*)>')
MERMAID = re.compile(r'<pre class="mermaid"><code>(.*?)</code></pre>', re.S)


def resolve(url, href):
    return posixpath.normpath(posixpath.join(url, unquote(unescape(href))))


def primary(html, url, candidate):
    nav = html.split('md-nav--primary"', 1)[1].split('data-md-component="content"', 1)[0]
    links = []
    for href, active, attributes in NAV.findall(nav):
        if href.startswith("#"):
            continue
        path = resolve(url, href)
        if candidate and (('aria-current="page"' in attributes) != (path == url)
                          or ("--active" in active) != (path == url)):
            raise ValueError(f"Incorrect current page on {url} for {href}")
        links.append(path)
    if not links:
        raise ValueError(f"Empty menu on {url}")
    return links


def alternatives(html, url, lang):
    path = url if lang == "en" else url[len(lang) + 1:] or "/"
    matches = SWITCH.findall(html)
    if [m[0] for m in matches] != list(LANGUAGES):
        raise ValueError(f"Missing language switch on {url}")
    for code, target, href, attrs in matches:
        expected = path if code == "en" else ("/" + code + path).rstrip("/")
        if (code != target or resolve(url, href) != expected
                or ('aria-current="page"' in attrs) != (code == lang)):
            raise ValueError(f"Incorrect alternate {href} on {url}")


def check(reference, site, report, expected_node=None):
    routes = {p.relative_to(site) for p in site.rglob("*.html")}
    if reference is not None and routes != {p.relative_to(reference) for p in reference.rglob("*.html")}:
        raise ValueError("HTML route inventory changed")
    counts = Counter(html=len(routes))
    node = Counter()
    prefix = BLOB + report["node"] + "/"
    for rel in sorted(routes):
        html = (site / rel).read_text()
        if HREF.search(html):
            raise ValueError(f"Custom repository locator left on {rel}")
        if rel.name != "index.html" or 'data-md-component="content"' not in html:
            continue
        old = (reference / rel).read_text() if reference is not None else None
        node.update(link[len(prefix):] for link in re.findall(r'<a [^>]*?href="([^"]+)"', html)
                    if link.startswith(prefix))
        lang = locale(rel.as_posix())
        url = "/" + rel.as_posix().removesuffix("index.html").rstrip("/")
        if f'<html lang="{lang}"' not in html:
            raise ValueError(f"Wrong locale for {url}")
        alternatives(html, url, lang)
        links = primary(html, url, True)
        if old is not None and links != primary(old, url, False):
            raise ValueError(f"Navigation changed on {url}")
        diagrams = list(map(unescape, MERMAID.findall(html)))
        if old is not None and diagrams != list(map(unescape, MERMAID.findall(old))):
            raise ValueError(f"Mermaid source changed on {url}")
        for source in diagrams:
            for href in re.findall(r'^\s*click\s+\S+\s+"([^"]+)"', source, re.M):
                route = resolve(url, href)
                if Path(route.lstrip("/"), "index.html") not in routes or locale(route[1:]) != lang:
                    raise ValueError(f"Broken diagram link {href} at {url}")
                counts["diagram_links"] += 1
        counts.update({lang: 1, "nav": len(links), "switches": len(LANGUAGES),
                       "diagrams": len(diagrams), "node": html.count(BLOB + report["node"] + "/"),
                       "fallback": html.count('<article class="md-content__inner md-typeset" lang="en">')})
    if expected_node is not None and node != expected_node:
        raise ValueError(f"Unexpected Node links: missing {expected_node - node}, extra {node - expected_node}")
    for lang, result in report["locales"].items():
        if counts[lang] != result["html"] - 2:
            raise ValueError(f"Review coverage for {lang}")
    if (counts["node"] != sum(r["links"]["node"] for r in report["locales"].values())
            or counts["fallback"] != sum(r["fallback"] for r in report["locales"].values())
            or not counts["diagrams"]):
        raise ValueError(counts)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("reference", "site", "report"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    print(json.dumps(check(args.reference, args.site, json.loads(args.report.read_text())), indent=2))
