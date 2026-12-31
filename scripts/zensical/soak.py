"""Run S4 at the public URL in one Chrome tab with all network requests intercepted."""

import argparse
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
import sys
import time
from urllib.parse import unquote, urlsplit

from inspect_ui import (AXE, DIAGRAM, SAMPLES, TITLES, audit, bundle, diagram,
                        expect, navigation, sync_playwright)

ROOT = "https://docs.orbiplex.ai/"
MISSING = ROOT + "pl/absent/nested/page/"


def recover(page):
    page.set_viewport_size({"width": 390, "height": 844})
    response = page.goto(MISSING)
    if response.status != 404:
        raise ValueError("Expected HTTP 404")
    expect(page.locator("article h1")).to_contain_text("404")
    expect(page.locator('link[rel="canonical"]')).to_have_count(0)
    page.locator('.md-header__button[for="__search"]').click()
    query = page.locator('[data-md-component="search-query"]')
    expect(query).to_have_js_property("required", False)
    expect(page.locator(".md-search__input:invalid")).to_have_count(0)
    reset = page.locator('.md-search__options button[type="reset"]')
    expect(reset).to_have_css("pointer-events", "none")
    query.fill("test")
    expect(reset).to_have_css("pointer-events", "auto")
    reset.click()
    expect(query).to_have_value("")
    query.fill('"Suwerenność użytkownika"')
    query.dispatch_event("keyup")
    fragment = "suwerennosc-uzytkownika-i-jego-danych"
    match = page.locator(f'.md-search-result__link[href$="#{fragment}"]').first
    match.click(timeout=30000)
    # Material may append a highlight query before the fragment.
    target = re.escape(ROOT + "pl/" + SAMPLES[1])
    page.wait_for_url(re.compile("^" + target + r"(?:\?[^#]*)?#" + fragment + "$"))
    expect(page.locator("#" + fragment)).to_be_visible()


def exercise(site, axe, cycles):
    mermaid = bundle()
    counts = Counter()
    errors = []

    def fixture(route):
        url = route.request.url
        if url == "https://unpkg.com/mermaid@11/dist/mermaid.min.js":
            return route.fulfill(body=mermaid, content_type="application/javascript")
        if not url.startswith(ROOT):
            return route.abort()
        rel = unquote(urlsplit(url).path[1:])
        path = (site / rel).resolve()
        if path.is_dir():
            path = (path / "index.html").resolve()
        if url == MISSING:
            return route.fulfill(status=404, path=site / "404.html")
        if not path.is_relative_to(site) or not path.is_file():
            errors.append(url)
            return route.abort()
        counts["requests"] += 1
        if rel in ("search/search_index.json", "sitemap.xml"):
            counts[rel] += 1
        return route.fulfill(path=path)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        context = browser.new_context(service_workers="block")
        context.route("**/*", fixture)
        page = context.new_page()
        page.set_default_timeout(20000)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("crash", lambda _: errors.append("crash"))
        page.on("load", lambda _: counts.update(["loads"]))
        start = time.monotonic()
        for cycle in range(cycles):
            before = counts["search/search_index.json"]
            recover(page)
            if errors or counts["search/search_index.json"] <= before:
                raise ValueError((errors, counts))
            counts["recovered"] += 1

            for width in (1360, 390):
                page.set_viewport_size({"width": width, "height": 844})
                for lang in TITLES:
                    print(cycle, width, lang, dict(counts), file=sys.stderr, flush=True)
                    navigation(page, ROOT, lang, width)
                    counts["navigation"] += 1
                    for path in SAMPLES:
                        url = ROOT + ("" if lang == "en" else lang + "/") + path
                        page.goto(url)
                        target = ROOT + path if path == DIAGRAM else url
                        expect(page.locator('link[rel="canonical"]')).to_have_attribute("href", target)
                        if path == DIAGRAM:
                            diagram(page, True)
                            counts["diagrams"] += 1
                        violations = audit(page, axe)
                        if violations or errors:
                            raise ValueError((url, violations, errors))
                        counts["audits"] += 1

        report = dict(chrome=browser.version, cycles=cycles, counts=counts,
                      seconds=round(time.monotonic() - start, 1))
        context.close()
        browser.close()
        return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("axe", type=Path)
    parser.add_argument("--cycles", type=int, default=3)
    args = parser.parse_args()
    if args.cycles < 1 or hashlib.sha256(args.axe.read_bytes()).hexdigest() != AXE:
        raise ValueError("Expected a positive cycle count and axe-core 4.10.3")
    print(json.dumps(exercise(args.site.resolve(), args.axe, args.cycles), indent=2))
