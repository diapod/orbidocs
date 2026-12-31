"""S4. Project a fresh S3 site onto the public Pages origin in scratch space."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil

from hybrid import HERE, once
from site_discovery import MAP, ROOT, XHTML, projection, sitemap, verify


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
