"""One multilingual discovery projection for Material and the Classic preview."""

import argparse
import gzip
import hashlib
from pathlib import Path
import re
from urllib.parse import quote, unquote
from xml.etree import ElementTree as ET

from jinja2 import ChoiceLoader, DictLoader

LANGS = ("en", "cs", "pl")
ROOT = "https://docs.orbiplex.ai/"
MAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"


def route(source):
    path = source.parent if source.name in ("index.md", "README.md") else source.with_suffix("")
    return path.as_posix() + "/" if path.parts else ""


def projection(stage, root=ROOT):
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
        default = root + quote(path)
        variants = {}
        for lang in LANGS:
            source = stage / lang / rel
            url = path if lang == "en" else lang + "/" + path
            if url in canonical:
                raise ValueError(f"Ambiguous route {url}")
            if lang == "en" or (source.exists() and source.read_bytes() != original):
                variants[lang] = root + quote(url)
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


QUERY = re.compile(r'<input\b[^>]*\bdata-md-component="search-query"[^>]*>')


def verify_search(html, path):
    fields = QUERY.findall(html)
    if len(fields) != 1 or re.search(r'\s(?:aria-)?required\b', fields[0]):
        raise ValueError(f"Expected one optional search field on {path}")


def verify(site, canonical, groups):
    if (site / "robots.txt").read_text().strip() != f"Sitemap: {ROOT}sitemap.xml":
        raise ValueError("Wrong sitemap in robots.txt")
    verify_search((site / "404.html").read_text(), "404.html")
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
        verify_search(html, path)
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


# Material uses head alternates as roots for additional sitemap requests.
# Only remove language metadata from the head, keeping the language picker.
LANG_LINK = re.compile(r'<link rel="alternate" href="[^"]*" hreflang="[^"]*">')
CANONICAL = re.compile(r'<link rel="canonical" href="[^"]*">')


def metadata(head, page, canonical):
    head = LANG_LINK.sub("", str(head))
    if not page:
        return head
    path = page.file.dest_uri.removesuffix("index.html")
    link = f'<link rel="canonical" href="{canonical[path]}">'
    if len(CANONICAL.findall(head)) != 1:
        raise ValueError(f"Expected one Material canonical link on {path}")
    return CANONICAL.sub(link, head)


def on_env(env, *, config, files):
    # Each locale renders the same complete map, even on the first pass.
    # Let MkDocs write and gzip it through its normal theme template path.
    root = config.site_url
    if not root or not root.endswith("/") or not config.use_directory_urls:
        raise ValueError("Set site_url with a trailing slash and use directory URLs")
    canonical, groups = projection(Path(config.docs_dir), root)
    env.globals["discovery_meta"] = lambda head, page: metadata(head, page, canonical)
    env.globals["discovery_xml"] = sitemap(groups).decode("utf-8")
    config.theme.static_templates.add("robots.txt")
    templates = DictLoader({
        "sitemap.xml": "{{ discovery_xml | safe }}",
        "robots.txt": f"Sitemap: {root}sitemap.xml\n",
    })
    env.loader = ChoiceLoader([templates, env.loader])
    return env


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("site", type=Path)
    args = parser.parse_args()
    print(verify(args.site, *projection(args.stage)))
