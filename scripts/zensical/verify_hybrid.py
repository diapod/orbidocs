"""Check the S2 site against the reference index and exercise real browser navigation."""

import argparse
from filecmp import cmp
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search-morphology"))
from browser import expect, run, serve, sync_playwright, worker
from baseline import inventory
from compare_routes import compare as compare_routes


def compare(reference, site):
    paths = ["search/search_index.json", "search/inflection/manifest.json"]
    for locale in ("", "pl", "cs"):
        path = worker(reference, locale)
        if path != worker(site, locale):
            raise ValueError(f"Different worker for {locale!r}")
        paths.append(path.lstrip("/"))
    for rel in paths:
        if not cmp(reference / rel, site / rel, shallow=False):
            raise ValueError(f"Artifact differs: {rel}")
    if (site / "search.json").exists():
        raise ValueError("Unexpected Disco index")
    docs = json.loads((site / paths[0]).read_bytes())["docs"]
    missing = compare_routes({}, inventory(site), docs)["lost_targets"]
    if missing:
        raise ValueError(f"Missing index targets: {missing[:5]}")
    return len(docs)


def navigate(site):
    checks = [
        ("pl/", 1360, "Szukaj", '"Suverenita uživatele a jeho dat"',
         "cs/", "suverenita-uzivatele-a-jeho-dat"),
        ("cs/doc/project/PROJECTS/", 390, "Hledat", '"User and Data Sovereignty"',
         "", "user-and-data-sovereignty"),
        ("", 1360, "Search", '"Suwerenność użytkownika"',
         "pl/", "suwerennosc-uzytkownika-i-jego-danych"),
    ]
    completed = []
    with serve(site) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for start, width, label, query, target, fragment in checks:
            print(f"Checking {start or '/'} at {width}px", file=sys.stderr, flush=True)
            page = browser.new_page(viewport={"width": width, "height": 844})
            errors, requests = [], []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("request", lambda request: requests.append(request.url))
            page.route("**/*", lambda route: route.continue_()
                       if route.request.url.startswith(url) else route.abort())
            page.goto(url + start)
            search = page.locator('[data-md-component="search-query"]')
            expect(search).to_have_attribute("aria-label", label)
            if width < 600:
                page.locator('.md-header__button[for="__search"]').click()
                search.fill("suverenita už")
                search.press("End")
                expect(page.locator('[data-md-component="search-suggest"]')).to_have_text(
                    "suverenita uživatele", timeout=15000)
                search.press("ArrowRight")
                expect(search).to_have_value("suverenita uživatele")
                search.select_text()
                search.press_sequentially(query)
            else:
                search.fill(query)
                search.dispatch_event("keyup")
            match = page.locator(f'.md-search-result__link[href$="#{fragment}"]').first
            match.wait_for(state="visible", timeout=30000)
            indexes = [p for p in requests if p.endswith(("/search.json", "/search_index.json"))]
            if indexes != [url + "search/search_index.json"]:
                raise AssertionError(indexes)
            match.click()
            expected_path = target + "doc/normative/30-core-values/CORE-VALUES/"
            page.wait_for_url(f"**/{expected_path}**#{fragment}")
            expect(page.locator(f'[id="{fragment}"]')).to_be_visible()
            if errors:
                raise AssertionError(errors)
            completed.append(dict(start=start, width=width, destination=expected_path + "#" + fragment))
            page.close()
        browser.close()
    return completed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    site = args.candidate.resolve()
    checked = compare(args.reference.resolve(), site)
    report = run(site, "chrome")
    report["checked_locations"] = checked
    report["cross_language"] = navigate(site)
    print(json.dumps(report, indent=2, ensure_ascii=False))
