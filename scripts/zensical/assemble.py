"""Mount three independent Classic renders under one S2 search root."""

import argparse
from html import escape, unescape
from functools import partial
import json
from pathlib import Path
import re
import shutil
from urllib.parse import quote

from hybrid import CONFIG, DISCO, ARTICLE, HEADER, locale, once, render, route
from localized import LOCALES

HERE = Path(__file__).resolve().parent
LANGUAGES = {"en": "English", "pl": "Polski", "cs": "Česky"}
LANG_LABEL = {"en": "Language", "pl": "Język", "cs": "Jazyk"}
CURRENT = {"en": "current language", "pl": "bieżący język", "cs": "aktuální jazyk"}
SOURCE = {"en": "Diagram source and links", "pl": "Źródło i odnośniki diagramu",
          "cs": "Zdroj a odkazy diagramu"}
MERMAID = re.compile(r'<pre class="mermaid"><code>(.*?)</code></pre>', re.S)


def separate_logos(html):
    """Keep the original fragment on the header and scope the second SVG filter."""
    header, separator, drawer = html.partition('class="md-nav__title" for="__drawer"')
    if not separator:
        raise ValueError("Missing drawer logo boundary")
    for token in ('id="orbiplex-logo-rough"', 'filter="url(#orbiplex-logo-rough)"'):
        if header.count(token) != 1:
            raise ValueError("Review header logo")
        drawer = once(drawer, token, token.replace("logo-rough", "logo-rough-drawer"))
    return header + separator + drawer


def diagram_text(match, lang):
    """Keep the original text reachable after Mermaid replaces the source."""
    source = unescape(match[1])
    links = []
    for line in source.splitlines():
        if not line.strip().startswith("click "):
            continue
        # Only the reviewed, relative document links of the component map.
        pair = re.fullmatch(r'click\s+\S+\s+"((?:\.\./)+project/[\w./-]+/)"\s+"([^"]+)"', line.strip())
        if not pair:
            raise ValueError(f"Review Mermaid link: {line}")
        links.append(f'<li><a href="{escape(pair[1])}">{escape(pair[2])}</a></li>')
    targets = "<ul>" + "".join(links) + "</ul>" if links else ""
    return (match[0] + f'<details class="diagram-text"><summary lang="{lang}">{SOURCE[lang]}</summary>'
            + targets + f'<pre>{escape(source)}</pre></details>')


def switches(lang, path, prefix):
    """Use a page route, since heading anchors can change in translation."""
    # Material interprets head alternates as locale roots, fetches a sitemap
    # beneath each one and may redirect cross-language result clicks.
    menu = []
    for code, name in LANGUAGES.items():
        href = prefix + ("" if code == "en" else code + "/") + quote(path)
        target = f'hreflang="{code}" href="{escape(href)}"'
        current = ' aria-current="page"' if lang == code else ""
        label = f"{name} ({CURRENT[code]})" if lang == code else name
        menu.append(f'<a rel="alternate" lang="{code}" {target}{current} aria-label="{label}" '
                    f'title="{name}">{code.upper()}</a>')
    label = LANG_LABEL[lang]
    return f'<nav class="s3-languages" aria-label="{label}">{"".join(menu)}</nav>'


def mount(html, url, *, fallback):
    html = separate_logos(html)
    lang = locale(url)
    if f'<html lang="{lang}"' not in html:
        raise ValueError(f"Incorrect interface language on {url}")
    match, = CONFIG.finditer(html)
    settings = json.loads(match[1])
    prefix = settings["base"].rstrip("/") + "/"
    if lang != "en":
        # Relative document and navigation URLs already stay inside the
        # locale. Only the theme, styles and search artifacts share a root.
        new = "../" if prefix == "./" else "../" + prefix
        if settings["search"] != prefix + DISCO:
            raise ValueError(f"Unexpected worker on {url}")
        settings.update(base=new[:-1], search=new + DISCO)
        html = html[:match.start(1)] + json.dumps(settings).replace("<", r"\u003c") + html[match.end(1):]
        for attr in ("href", "src"):
            for folder in ("assets/", "styles/"):
                html = html.replace(f'{attr}="{prefix}{folder}', f'{attr}="{new}{folder}')
        prefix = new
    if url != "404.html":
        path = url if lang == "en" else url[len(lang) + 1:]
        menu = switches(lang, path, prefix)
        if url in fallback:
            html = once(html, ARTICLE, ARTICLE[:-1] + ' lang="en">')
        html = once(html, HEADER, menu + HEADER)
        html = MERMAID.sub(lambda match: diagram_text(match, lang), html)
    html = re.sub(r'<a (href="[^"]*" class="md-nav__link md-nav__link--active")>',
                  r'<a \1 aria-current="page">', html)
    html = once(html, "</head>", f'<link rel="stylesheet" href="{prefix}styles/s3.css"></head>')
    return once(html, "</body>", f'<script src="{prefix}styles/s3.js"></script></body>')


def assemble(source, output):
    if output.is_relative_to(source) or output.is_relative_to(HERE.parents[1]):
        raise ValueError("Use scratch space outside the input and checkout")
    report = json.loads((source / "localized.json").read_text())
    output.mkdir()
    project = output / "combined"
    site = project / "site"
    fallback = set()
    for lang in LOCALES:
        stats = report["locales"][lang]
        if any(stats[k] for k in ("exit", "warnings", "macro_errors", "items")):
            raise ValueError(f"Failed {lang} render")
        missing = json.loads((source / lang / "fallback.json").read_text())
        if len(missing) != stats["fallback"]:
            raise ValueError(f"Incomplete fallback list for {lang}")
        fallback.update(route(Path(lang) / rel) for rel in missing)
        for folder in ("docs", "site"):
            target = project / folder
            skip = None
            if lang != "en":
                target /= lang

                def skip(base, names):
                    if Path(base) == source / lang / folder:
                        return {"styles", "assets", "404.html", "search.json", "sitemap.xml"}
                    return set()

            shutil.copytree(source / lang / folder, target, ignore=skip)
    for name in ("s3.css", "s3.js"):
        shutil.copyfile(HERE / name, site / "styles" / name)
    render(project, output / "candidate", mount=partial(mount, fallback=fallback))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    assemble(args.source.resolve(), args.output.resolve())
