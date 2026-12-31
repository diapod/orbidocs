"""Exercise S3 and sample WCAG rules in Chrome. Only serve trusted local sites."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_hybrid import expect, serve, sync_playwright
from check_mermaid_syntax import bundle

AXE = "880970c081707360e64f34cea25ff91892f5bc95675b0776925b9709dd8a68bb"
VALUES = "doc/normative/30-core-values/CORE-VALUES/"
DIAGRAM = "doc/diagrams/architecture/host-capability-authorization-strata/"
CODE = "doc/ops/howto/documentation-pseudonyms-howto/"
SAMPLES = ("", VALUES, DIAGRAM)
TITLES = {"en": "Core Values", "pl": "Wartości podstawowe", "cs": "Základní hodnoty"}


def audit(page, axe):
    page.add_script_tag(path=str(axe))
    return page.evaluate("""async () => {
      const report = await axe.run({runOnly: {type: "tag", values:
        ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]}})
      return Object.fromEntries(report.violations.map(v => [v.id, v.nodes.length]))
    }""")


def diagram(page, candidate):
    # Material mounts the inline SVG inside a closed shadow root. Inspect its
    # actual rendered geometry, then require a fresh SVG inside the dialog.
    host = page.locator(".diagram-zoom-host .mermaid")
    expect(host).to_be_visible(timeout=12000)
    page.wait_for_function("""() => {
        const node = document.querySelector(".diagram-zoom-host div.mermaid")
        return node && node.getBoundingClientRect().height > 40
    }""", timeout=12000)
    button = page.locator(".diagram-zoom-button")
    button.press("Enter")
    dialog = page.locator(".diagram-lightbox")
    expect(dialog.locator("svg")).to_be_visible()
    controls = dialog.locator("button")
    if candidate:
        expect(controls.last).to_be_focused()
        page.keyboard.press("Tab")
        expect(controls.first).to_be_focused()
    svg = dialog.locator("svg")
    before = svg.bounding_box()["width"]
    controls.nth(1).press("Enter")
    expect(dialog.locator(".diagram-lightbox__diagram")).to_have_css("--diagram-lightbox-zoom", "1.2")
    if svg.bounding_box()["width"] <= before:
        raise AssertionError("Zoom did not change the rendered width")
    controls.nth(2).press("Enter")
    page.keyboard.press("Escape")
    expect(dialog).to_be_hidden()
    if candidate:
        expect(button).to_be_focused()


def component_map(page, root):
    page.goto(root + "doc/diagrams/architecture/orbiplex-root-component-map/")
    page.wait_for_function('document.querySelector("div.mermaid")?.getBoundingClientRect().height > 40')
    page.locator(".diagram-zoom-button").press("Enter")
    links = page.locator(".diagram-lightbox svg a")
    expect(links).to_have_count(57, timeout=12000)
    targets = links.evaluate_all("nodes => nodes.map(n => n.href.baseVal)")
    if any(not urljoin(page.url, href).startswith(root + "doc/project/") for href in targets):
        raise AssertionError("Unexpected destination or changed locale in diagram")
    links.first.click()
    page.wait_for_url(root + "doc/project/60-solutions/001-node-ui/001-node-ui/", wait_until="networkidle")


def navigation(page, url, lang, width):
    root = url + ("" if lang == "en" else lang + "/")
    page.goto(root)
    if width == 390:
        page.locator('.md-header label[for="__drawer"]').press("Enter")
        expect(page.locator("#__drawer")).to_be_checked()
        page.locator('label.md-nav__title[for="__nav_1"]').click()
        page.locator('label[for="__nav_2"][id]').click()
    target = page.locator('.md-nav--primary a[href$="CORE-VALUES/"]')
    expect(target).to_have_text(TITLES[lang])
    target.click(timeout=5000)
    page.wait_for_url(root + VALUES)
    active = page.locator('.md-nav--primary a[aria-current="page"]')
    expect(active).to_have_text(TITLES[lang])
    expect(page.locator("#__toc")).to_have_count(1)
    other = {"pl": "cs", "cs": "en", "en": "pl"}[lang]
    link = page.locator(f'.s3-languages a[lang="{other}"]')
    expect(link).to_be_in_viewport()
    link.press("Enter")
    page.wait_for_url(url + ("" if other == "en" else other + "/") + VALUES)
    expect(page.locator("html")).to_have_attribute("lang", other)
    expect(page.locator('.s3-languages [aria-current="page"]')).to_have_attribute("lang", other)
    page.goto(root + CODE)
    # Stop at the clipboard boundary. Never touch the operator's clipboard.
    page.evaluate("""() => { document.execCommand = cmd => {
        if (cmd !== 'copy') throw Error(cmd)
        window.copiedText = String(getSelection())
        return true
    }}""")
    copy = page.locator('button[data-clipboard-target]').first
    expect(copy).to_be_visible()
    expect(copy).to_have_accessible_name(re.compile(".+"))
    copy.press("Enter")
    expected = page.locator(copy.get_attribute("data-clipboard-target")).text_content()
    if not expected or page.evaluate("window.copiedText") != expected.rstrip():
        raise AssertionError("Code copy selection differs")
    page.goto(root + "doc/ops/faq/emergat-faq/")
    expect(page.locator(".emergat-faq")).to_have_attribute("lang", lang)
    page.keyboard.press("Tab")
    expect(page.locator("a.md-skip")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("#__skip")).to_be_focused()
    if width == 1360:
        component_map(page, root)
    if lang == "cs":
        page.goto(root + "doc/project/PROJECTS/")
        expect(page.locator("article")).to_have_attribute("lang", "en")
        expect(page.locator("html")).to_have_attribute("lang", "cs")


def inspect(browser, site, axe, mermaid, candidate):
    results = {}
    sitemap_errors = set()
    with serve(site) as url:
        def serve_local(route):
            link = route.request.url
            if link.startswith(url):
                route.continue_()
            elif link == "https://unpkg.com/mermaid@11/dist/mermaid.min.js":
                route.fulfill(body=mermaid, content_type="application/javascript")
            else:
                route.abort()

        for width in (1360, 390):
            for lang in TITLES:
                print(site.name, width, lang, file=sys.stderr, flush=True)
                root = url + ("" if lang == "en" else lang + "/")
                errors = []

                def new_page():
                    page = browser.new_page(viewport={"width": width, "height": 844})
                    page.set_default_timeout(12000)
                    page.on("pageerror", lambda e: errors.append(str(e)))
                    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
                    page.route("**/*", serve_local)
                    return page

                if candidate:
                    page = new_page()
                    navigation(page, url, lang, width)
                    page.close()
                for path in SAMPLES:
                    # Each axe run gets a clean document and browser context.
                    page = new_page()
                    page.goto(root + path)
                    if path == DIAGRAM:
                        diagram(page, candidate)
                    if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                        raise AssertionError(f"Horizontal overflow on {page.url}")
                    result = audit(page, axe)
                    results[f"{lang}-{width}/{path}"] = result
                    if result:
                        print(path, result, file=sys.stderr, flush=True)
                    page.close()
                if not candidate:
                    sitemap_errors.update(s.removeprefix(url) for s in errors)
                if errors and (candidate or any(not error.endswith("/sitemap.xml") for error in errors)):
                    raise AssertionError(errors)
    return {"axe": results, "missing_sitemaps": sorted(sitemap_errors)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("axe", type=Path)
    args = parser.parse_args()
    if hashlib.sha256(args.axe.read_bytes()).hexdigest() != AXE:
        raise ValueError("Expected axe-core 4.10.3")
    script = bundle()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        report = {"chrome": browser.version}
        for name in ("candidate", "reference"):
            report[name] = inspect(browser, getattr(args, name), args.axe, script, name == "candidate")
        print(json.dumps(report, indent=2))
        if any(report["candidate"]["axe"].values()):
            raise ValueError("Review candidate accessibility findings")
