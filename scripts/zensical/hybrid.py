"""S2 and S3. Add Material 9 search to a fresh copy of the S1 Classic HTML fixture."""

import argparse
from collections import Counter
import hashlib
from html import escape
from importlib.metadata import distribution
import json
from pathlib import Path
import re
import shutil
import sys
import time
from types import SimpleNamespace

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from material.plugins.search.plugin import SearchPlugin
from mkdocs.structure.files import file_sort_key
from mkdocs.utils import meta
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from site_discovery import LANGS, route

sys.path.insert(0, str(HERE.parent / "search-morphology"))
import publish

ARTICLE = '<article class="md-content__inner md-typeset">'
HEADER = '<div class="md-header__source">'
FOOTER = '<footer class="md-footer">'
CONFIG = re.compile(r'<script id="__config" type="application/json">(.*?)</script>', re.S)
CLASSIC_JS = "assets/javascripts/bundle.3509a7a6.min.js"
CLASSIC_CSS = "assets/stylesheets/classic/main.87aac699.min.css"
DISCO = "assets/javascripts/workers/search.719e0d91.min.js"
LABELS = {"pl": "Słownik wyszukiwarki · SGJP (BSD-2-Clause)",
          "cs": "Slovník vyhledávání · zdroje a licence (CC BY-SA 4.0)"}


def once(text, needle, replacement):
    if text.count(needle) != 1:
        raise ValueError(f"Expected a single {needle!r}")
    return text.replace(needle, replacement)


def article(html):
    # The skip target and FAQ wrapper would create an empty initial section
    # in Material. Only the rendered page body belongs in its parser.
    if html.count(ARTICLE) != 1:
        raise ValueError("Missing or ambiguous Classic article")
    body, end, _ = html.split(ARTICLE, 1)[1].rpartition("</article>")
    if not end:
        raise ValueError("Unterminated article")
    body = once(body, '<a id="__skip" tabindex="-1"></a>', "").strip()
    if body.startswith('<div class="emergat-faq"') and body.endswith("</div>"):
        body = body.split(">", 1)[1][:-6].strip()
    if not body.startswith('<h1 id="'):
        raise ValueError("Review title extraction for the new article structure")
    return body


def locale(url):
    prefix = url.partition("/")[0]
    return prefix if prefix in LANGS[1:] else "en"


def order(source):
    # MkDocs visits a directory's index (including README), then files,
    # then subdirectories. Keep that order for stable ranking on ties.
    name = "index" if source.name == "README.md" else source.stem
    file = SimpleNamespace(src_uri=source.as_posix(), name=name)
    return LANGS.index(locale(source.as_posix())), file_sort_key(file)


def shared(entries):
    # A translated section can share the default URL target only at the
    # same relative path and fragment with identical indexed fields.
    default = {entry["location"]: entry for entry in entries if locale(entry["location"]) == "en"}
    for entry in entries:
        loc = entry["location"]
        if locale(loc) != "en":
            relative = loc.partition("/")[2]
            if default.get(relative) == dict(entry, location=relative):
                continue
        yield entry


def search_index():
    raw = (HERE.parents[1] / "mkdocs.i18n.yml").read_text()
    options = yaml.safe_load(raw.split("  - search:\n", 1)[1].split("  - macros:", 1)[0])
    if set(options) != {"separator", "pipeline"} or options["pipeline"] != []:
        raise ValueError("Review the Material search profile")
    plugin = SearchPlugin()
    if any(plugin.load_config(dict(options, lang=["en"]))):
        raise ValueError("Material rejected the search profile")
    plugin.on_config(None)
    return plugin.search_index


def build_index(project, site):
    docs = project / "docs"
    index = search_index()
    pages = {}
    files = sorted(p.relative_to(docs) for p in docs.rglob("*.md"))
    for source in files:
        url = route(source)
        if url in pages:
            raise ValueError(f"Duplicate route {url}")
        pages[url] = source
    for url in sorted(pages, key=lambda value: order(pages[value])):
        html = (site / url / "index.html").read_text()
        metadata = meta.get_data((docs / pages[url]).read_text())[1]
        page = SimpleNamespace(content=article(html), url=url, meta=metadata, toc=[], title="")
        index.add_entry_from_context(page)
    if not pages or len(set(e["location"] for e in index.entries)) != len(index.entries):
        raise ValueError("Empty corpus or duplicate section locations")
    total = len(index.entries)
    index.entries = list(shared(index.entries))
    encoded = index.generate_search_index(None).encode()
    (site / "search").mkdir()
    (site / "search/search_index.json").write_bytes(encoded)
    return pages, dict(pages=len(pages), raw=total, shared=len(index.entries),
                       languages=dict(Counter(locale(e["location"]) for e in index.entries)),
                       bytes=len(encoded), sha256=hashlib.sha256(encoded).hexdigest())


def install(site):
    package = distribution("mkdocs-material")
    if package.version != "9.8.3":
        raise ValueError("Review Classic compatibility before changing Material")
    templates = package.locate_file("material/templates")
    assets = templates / "assets"
    bundle, = assets.glob("javascripts/bundle.*.min.js")
    worker, = assets.glob("javascripts/workers/search.*.min.js")
    css, = assets.glob("stylesheets/main.*.min.css")
    for path in (bundle, worker, css):
        shutil.copyfile(path, site / path.relative_to(templates))
    license_file, = [f for f in package.files if str(f).endswith(".dist-info/licenses/LICENSE")]
    shutil.copyfile(package.locate_file(license_file), site / "assets/material-LICENSE.txt")
    env = Environment(loader=FileSystemLoader(templates), undefined=StrictUndefined)
    publish.on_env(env, config=SimpleNamespace(site_dir=site), files=None)
    languages = {}
    for lang in LANGS:
        strings = env.get_template(f"partials/languages/{lang}.html").module
        panel = env.get_template("partials/search.html").render(
            lang=strings, features=["search.suggest"], config={"theme": {"icon": {
                "search": "material/magnify", "previous": "material/arrow-left", "close": "material/close"
            }}})
        # Classic inserts the partial directly, bypassing Material's header override.
        dialog = 'data-md-component="search" role="dialog"'
        panel = once(panel, dialog, dialog + f' aria-label="{escape(strings.t("search"))}"')
        # Announce the count, never the entire list of snippets.
        meta = '<div class="md-search-result__meta"'
        panel = once(panel, meta, meta + ' role="status" aria-atomic="true"')
        icon = (templates / ".icons/material/magnify.svg").read_text()
        button = f'<label class="md-header__button md-icon" for="__search">{icon}</label>'
        languages[lang] = (strings, button + panel)
    return SimpleNamespace(bundle=bundle.name, worker=worker.name, css=css.name,
                           languages=languages, localize=env.globals["localize_search"])


def integrate(html, lang, assets):
    strings, panel = assets.languages[lang]
    config, = CONFIG.finditer(html)
    settings = json.loads(config[1])
    for key in settings["translations"]:
        if key.startswith("search."):
            settings["translations"][key] = strings.t(key)
    prefix = settings["base"].rstrip("/") + "/"
    if settings["search"] != prefix + DISCO:
        raise ValueError("Unexpected Classic worker")
    settings["search"] = prefix + "assets/javascripts/workers/" + assets.worker
    payload = assets.localize(json.dumps(settings).replace("<", r"\u003c"), lang)
    html = html[:config.start(1)] + payload + html[config.end(1):]
    html = once(html, HEADER, panel + HEADER)
    html = once(html, CLASSIC_JS, 'assets/javascripts/' + assets.bundle)
    html = once(html, CLASSIC_CSS, 'assets/stylesheets/' + assets.css)
    if lang in LABELS:
        link = prefix + "search/inflection/" + publish.NOTICES[lang]
        notice = f'<div class="md-grid md-typeset"><small><a href="{link}">{LABELS[lang]}</a></small></div>'
        html = once(html, FOOTER, notice + FOOTER)
        if f'<html lang="{lang}"' not in html:
            html = once(html, '<html lang="en"', f'<html lang="{lang}"')
    return html


def build(project, output):
    if output.is_relative_to(project) or output.is_relative_to(HERE.parents[1]):
        raise ValueError("Use a new scratch output outside the checkout and input")
    run = json.loads((project / "result.json").read_bytes())
    if (run["scope"], run["separator"], run["exit"], run["items"], run["macro_errors"]) != (
            "all", "off", 0, 0, 0):
        raise ValueError("Expected the combined S1 search-off fixture")
    render(project, output)


def render(project, output, *, mount=None):
    """The S2 and S3 callers validate their respective builds before copying."""
    output.mkdir()
    site = output / "site"
    start = time.monotonic()
    unused = {CLASSIC_JS, CLASSIC_CSS, DISCO, "search.json"}

    def skip(directory, names):
        prefix = Path(directory).relative_to(project / "site")
        return [name for name in names if (prefix / name).as_posix() in unused]

    shutil.copytree(project / "site", site, ignore=skip)
    indexing = time.monotonic()
    pages, result = build_index(project, site)
    result["index_seconds"] = round(time.monotonic() - indexing, 3)
    assets = install(site)
    for url in [*pages, "404.html"]:
        path = site / url if url == "404.html" else site / url / "index.html"
        html = path.read_text()
        if mount:
            html = mount(html, url)
        path.write_text(integrate(html, locale(url), assets))
    result["total_seconds"] = round(time.monotonic() - start, 3)
    report = json.dumps(result, indent=2) + "\n"
    (output / "result.json").write_text(report)
    print(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.project.resolve(), args.output.resolve())
