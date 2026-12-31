"""S4. Project a fresh S3 site onto the public Pages origin in scratch space."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
from urllib.parse import quote, unquote
from xml.etree import ElementTree as ET

from hybrid import HERE, LANGS, once, route

ROOT = "https://docs.orbiplex.ai/"
MAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"


def projection(stage):
    """Use staged Markdown, before locale-dependent macro and menu expansion."""
    canonical, groups = {}, {}
    sources = {p.relative_to(stage / "en") for p in (stage / "en").rglob("*.md")}
    for lang in LANGS:
        files = {p.relative_to(stage / lang) for p in (stage / lang).rglob("*.md")}
        if not files or files - sources:
            raise ValueError(f"Missing locale or unmatched {lang} source")
    for rel in sorted(sources):
        path = route(rel)
        original = (stage / "en" / rel).read_bytes()
        default = ROOT + quote(path)
        variants = {}
        for lang in LANGS:
            source = stage / lang / rel
            url = path if lang == "en" else lang + "/" + path
            if url in canonical:
                raise ValueError(f"Ambiguous route {url}")
            if lang == "en" or (source.exists() and source.read_bytes() != original):
                variants[lang] = ROOT + quote(url)
            canonical[url] = variants.get(lang, default)
        # A shared document need not have an English body. Avoid assigning
        # any language to a singleton merely because it has the root URL.
        links = {**variants, "x-default": default} if len(variants) > 1 else {}
        for url in variants.values():
            groups[url] = links
    return canonical, groups


def sitemap(groups):
    root = ET.Element("urlset", xmlns=MAP, **{"xmlns:xhtml": XHTML})
    for url, links in sorted(groups.items()):
        node = ET.SubElement(root, "url")
        ET.SubElement(node, "loc").text = url
        for lang, href in links.items():
            ET.SubElement(node, "xhtml:link", rel="alternate", hreflang=lang, href=href)
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def verify(site, canonical, groups):
    data = (site / "sitemap.xml").read_bytes()
    if gzip.decompress((site / "sitemap.xml.gz").read_bytes()) != data:
        raise ValueError("Stale compressed map")
    seen = set()
    for entry in ET.fromstring(data).findall(f"{{{MAP}}}url"):
        url = entry.findtext(f"{{{MAP}}}loc")
        if url in seen or url not in groups:
            raise ValueError(f"Duplicate or unexpected location {url}")
        path = unquote(url.removeprefix(ROOT))
        if not url.startswith(ROOT) or canonical.get(path) != url:
            raise ValueError(f"Location does not resolve to itself: {url}")
        seen.add(url)
        links = entry.findall(f"{{{XHTML}}}link")
        expected = [dict(rel="alternate", hreflang=k, href=v) for k, v in groups[url].items()]
        if [link.attrib for link in links] != expected:
            raise ValueError(f"Incorrect alternates for {url}")
        if any(groups.get(link.get("href")) != groups[url] for link in links):
            raise ValueError(f"Asymmetric alternates for {url}")
    if not seen or seen != set(canonical.values()):
        raise ValueError("Incomplete sitemap")
    observed = set()
    for page in site.rglob("index.html"):
        html = page.read_text()
        if 'data-md-component="content"' not in html:
            continue
        head = html.split("</head>", 1)[0]
        path = page.relative_to(site).as_posix().removesuffix("index.html")
        if path not in canonical:
            raise ValueError(f"Unexpected document {path}")
        target = canonical[path]
        if (head.count('rel="canonical"') != 1 or f'rel="canonical" href="{target}"' not in head
                or 'rel="alternate"' in head):
            raise ValueError(f"Wrong head links on {path}")
        observed.add(path)
    if observed != canonical.keys():
        raise ValueError("Incomplete route coverage")
    return dict(pages=len(observed), locations=len(seen), mirrors=len(observed) - len(seen),
                alternates=sum(map(len, groups.values())), bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest())


def deploy(stage, source, output):
    if any(output.is_relative_to(p) for p in (stage, source, HERE.parents[1])):
        raise ValueError("Use a fresh scratch directory outside both inputs and the checkout")
    canonical, groups = projection(stage)
    shutil.copytree(source, output)
    # Orca announces an untouched required input as invalid on Firefox.
    # Preserve the reset icon's visibility without making a query mandatory.
    css, = (output / "assets/stylesheets").glob("main.*.min.css")
    old = ".md-search__input:valid"
    text = css.read_text()
    if text.count(old) != 2:
        raise ValueError("Review Material's reset selectors")
    text = text.replace(old, ".md-search__input:not(:placeholder-shown)")
    name = "main." + hashlib.sha256(text.encode()).hexdigest()[:12] + ".min.css"
    css.with_name(name).write_text(text)
    css.unlink()
    for path in [*canonical, "404.html"]:
        page = output / path if path == "404.html" else output / path / "index.html"
        html = once(page.read_text(), "stylesheets/" + css.name, "stylesheets/" + name)
        query = 'data-md-component="search-query"'
        html = once(html, query + " required>", query + ">")
        if path in canonical:
            link = f'<link rel="canonical" href="{canonical[path]}">'
            html = once(html, "</head>", link + "</head>")
        page.write_text(html)
    data = sitemap(groups)
    (output / "sitemap.xml").write_bytes(data)
    (output / "sitemap.xml.gz").write_bytes(gzip.compress(data, mtime=0))
    with (output / "robots.txt").open("x") as robots:
        robots.write(f"Sitemap: {ROOT}sitemap.xml\n")
    return verify(output, canonical, groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("stage", "source", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    print(json.dumps(deploy(args.stage.resolve(), args.source.resolve(), args.output.resolve())))
