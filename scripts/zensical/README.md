# Zensical migration · S0 to S17

**2027-01-01. Production runs Zensical Classic.** Automatic publication
from `public` is enabled. Use [S17](S17.md#publish-and-verify-classic) to publish Classic,
[verify the deployment](S16.md#check-the-edge) or [restore a release](S17.md#recovery-and-trade-offs).
The earlier reports describe the publication policy at each stage.

**Initial decision, superseded by S13.** Keep Material during evaluation.
A combined Classic
site can preserve our addresses with a staging adapter. Stock Disco cannot
index that corpus with either separator tested. Separate default indexes fit
today but lose cross-language retrieval and much of our PL and CS recall.

[S2](S2.md) reproduced the shared Material index from Zensical HTML
and tested the existing search interface in Chrome. The S2 experiment remains an
opt-in diagnostic with a separate output directory.

[S3](S3.md) restores full localized menus, checks the rendered diagrams
and accessibility, and resolves all 378 warnings in a temporary projection.
It keeps the Material publication path intact.

[S4](S4.md) maps canonical URLs and translated variants at the Pages root,
checks a deep 404 and exercises the preview with Orca and a long-lived
Chrome tab. Material now shares the map and search-field fixes.

[S5](S5.md) builds and checks the multilingual site independently from
staged Markdown. The optional target keeps the shared search adapter and
uses a reviewed Node link inventory. S5 kept Material on Pages.

[S6](S6.md) compares public fragments, menus and keyboard journeys against
Material. It adds diagram links in text, names search results and checks
the active language and result announcements with Orca.

[S7](S7.md) runs Material and Classic in parallel on a single validation
runner. Both sites stay on that runner. At S7 the separate Pages workflow
still published Material from `public`.

[S8](S8.md) exercises redirects, conditional requests and a warm browser
across a local HTTPS switch and return. Cloudflare passed the
[custom domain checks](S8.md#redirect-criteria). The HTTP downgrade at
the [GitHub alias](S8.md#github-pages-alias) remains open independently.

[S9](S9.md) measures the two sites, the staged switch and the return
to Material. Both static builds trim menu indentation. Validation checks
all four size budgets and Pages checks its own build again before upload.

[S10](S10.md) preserves public paths, including the retired Nym Succession
v1 page, and renamed fragments. Both rendered link checks enforce a pinned
inventory from the public Material build.

[S11](S11.md) adds opt-in preparation of verified switch and return
archives from the published Material revision. The manual selector
defaults to verification. S12 qualified a hosted pair and rehearsed it
locally over HTTPS. S13 deployed Classic, restored Material after cached
404s and then switched successfully with the same pair.
[S14](S14.md) extends the selector to new pairs from the Pages workflow.

[S15](S15.md) verified both hosted workflows while the S13 freeze held.
[S16](S16.md#release-record) lifted the freeze and published Classic with
a fresh Material return. The manual release and its CDN checks passed.
The [first enabled push](S17.md#first-enabled-push) also passed.
[S17](S17.md) separates ordinary Classic builds from the comparison job.

S0 and S1 are isolated measurements on Orbidocs `9b9bef54`, before concurrent
edits to the corpus. [Results](results.json) include the revision, hashes,
Chrome samples, individual builds and field counts. No candidate artifacts
go to Pages. The original measurements predate the Material changes recorded in S4.

## S0 · Material reference

- Python 3.12.2, MkDocs 1.6.1, Material 9.8.3, static-i18n 1.3.1,
  macros 1.5.0, awesome-nav 3.3.0, Markdown 3.11.5 and pymdown-extensions 14.1.
- The multilingual build took 181.89 s excluding staging. The publication
  gates passed for search, 2,115,319 local links and documentation privacy.
  The generated search index matched the [previous browser measurement](../search-morphology/browser-results.json)
  byte for byte. It has 30,692 entries, including 29,037 fragment locations,
  in 27,462,897 bytes.
- [Inventory](baseline.py) uses the publication link parser. It records
  directory URLs, literal HTML filenames and all distinct IDs or named anchors
  per page, including theme controls. The 4,723 routes comprise 1,575 at
  the root including the error page and 1,574 each under PL and CS.
  The reference has 306,455 page/anchor pairs. Regenerate the full inventory
  locally and compare the two SHA-256 values in `results.json`.
- Chrome 159.0.8154.113 passed the EN, PL and CS UI checks, including title
  completion and decomposed queries. The first attempt started while the
  shared index was still being built and timed out on a Czech link. The
  recorded run used the completed artifact. Always wait for build exit.

<a id="s1-classic-compatibility"></a>

## S1 · Classic compatibility

[Probe](probe.py) uses Zensical 0.1.8 with zensical-ui 0.0.47 in its own
environment. The direct test retains the generated YAML with Classic
selected and a private output directory. It copies the stage, overrides
and macro module. It carries the hook declaration without installing the
Material hook in the candidate. See the upstream [plugin compatibility
notes](https://zensical.org/docs/compatibility/mkdocs/plugins/).

| Measurement | Observed outcome |
| --- | --- |
| Direct build | Exit 1, 595 warnings, 21 macro failures, 4,659 HTML files, 85,489 search items before rejection. |
| Paths and locale | EN remained under `en/`, the root landing page was absent and the PL and CS landing pages declared English. The stage lacks 64 Czech Markdown files supplied by fallback in Material. |
| Opt-in lists | The macros expect `page.file`. The Polish FAQ rendered an error page. Counting HTML files alone would miss this failure. |
| Isolated corpus fixture | Overlay each locale on EN, expand the opt-in lists using our own module and source paths, retain the Markdown extensions, static styles and overrides. Each locale has 1,573 Markdown files and 11 opted-in renders. |
| Navigation | Individual builds use their generated navigation. The combined fixture uses three landing links to bound template cost. Its interface is English. Neither fixture implements the full language switch or localized search hooks. |
| Combined, search off | Exit 0, 47.68 s, empty search index, 4,723 HTML files, 307,135 checked local links. The thinner navigation makes a speed comparison invalid. |

[Route comparison](compare_routes.py) found no added or missing URLs and
no lost Material search targets. The combined search-off tree has 146,441
page/anchor pairs. All 164,734 missing reference IDs were theme controls
(163,628 `__nav_*`, 1,106 `__toc`). The Emergat FAQ wrapper, CSS and JS
references rendered in EN. Visual parity, diagram interactions and localized
menus still need browser checks before a switch.

Each locale reported 126 missing-page warnings. The source positions point
to 122 `node:` links, two `orbidocs:` links and two multiline P104 links.
The latter resolve in the generated HTML. The local link gate skips custom
schemes. Count these 378 warnings separately and settle their handling
before enabling a strict build. Do not suppress warnings globally.

## Disco limits on the published content

The [search documentation](https://zensical.org/docs/setup/search/) describes
the separator. The exact build check lives in
`crates/zensical/src/compat/mkdocs/plugin/search.rs` in the
[0.1.8 source distribution](https://pypi.org/project/zensical/0.1.8/#files)
(SHA-256 `6fe2fd4ec62ee6bfd318cb16714aa7657a8b658155d655c0891c5a236c1ea0f8`).
It reserves two bits for the field. For N section items the field limit is
`1 << (30 - max(1, bit_length(N - 1)))` for positive N up to 2^30.
Title, text and the sum of path components each have that limit.
A field at the limit passes. A custom separator enforces UTF-8 bytes.
With the exact built-in separator, larger fields get a second check
using actual token positions.

| Corpus | Items | Limit | Over with our separator | Over with default | Default search.json bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| EN | 28,899 | 32,768 | 21 | 0 | 26,854,862 |
| PL | 28,876 | 32,768 | 21 | 0 | 26,976,598 |
| CS | 28,899 | 32,768 | 21 | 0 | 26,817,791 |
| Combined | 86,674 | 8,192 | 549 | 30 | Build refused |

Each row was built with both separators. Zensical stops at the first
offending field. [The counter](limits.py) computes the totals from the
three successful indexes. The combined row projects their fields at the
observed combined item count. Navigation paths differ between projections.
All excess fields were text. In both combined builds the first refusal was
`cs/doc/COVERAGE/#schema-workflow` with 178,334 bytes or 15,006 positions.
The three single-language custom builds rejected the same section at
32,768 bytes. All three default builds completed with zero macro errors.

Ten sections per language exceed 8,192 positions. They span schema-index,
three COVERAGE tables, the MVP readiness history, P064, P094, two P104
sections and the capability matrix. The largest field, schema-index,
has 243,139 bytes and 29,892 positions. The audit writes every candidate
location and both measurements to `long-fields.json`.

**Measured growth boundary.** [The padding test](boundary.py) adds only
short sections to the full EN build. 32,768 items passed. At 32,769
the limit fell to 16,384 and schema-project-lineage failed at 23,543
positions. Three existing fields per language exceed the lower limit.
The present EN and CS indexes have room for 3,869 more items each,
PL for 3,892, assuming existing field sizes remain fixed.

## Browser retrieval

Both probes used Chrome 159.0.8154.113 and the same 32 targets per language.
The [Disco probe](disco.py) loads the actual stock worker on loopback,
passes the UI's empty filter and measures first-page item order. Every
target existed exactly once. A null rank means absent from that page.
Material measures positive anchored hits in score order on the shared
index with the [existing adapter](../search-morphology/INTEGRATION.md).
The two rankings and corpus scopes differ. These results test replacement
readiness, without attributing the difference to one algorithm.

| Language | Material first / top five | Disco first / top five | Material median / p95 query ms |
| --- | --- | --- | --- |
| PL | 25 / 32 | 5 / 5 | 1.3 / 9.5 |
| CS | 30 / 32 | 9 / 10 | 0.4 / 12.1 |

## Decision after S1

We selected a separate static search layer that keeps the current shared
retrieval contract, dictionaries, licenses and suggestion tests while
changing the renderer. An alternative would split oversized sections at stable
anchors and qualify a new Disco query adapter. Per-language indexes alone
would require a policy for searching across locales, a growth check and a
decision on technical punctuation. Do not discard oversized fields, change
the publication separator or publish the diagnostic site.

## Reproduction

Run from the Orbidocs root with Python 3.12, Node.js (measured on 26.8.2)
and Chrome. Use a fresh scratch directory outside the checkout with about
35 GiB free. The direct test alone uses about 19 GiB including cache.
Only use a trusted checkout because both builds execute project macros.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
w=$(mktemp -d)
p="$PWD/scripts/zensical"
git clone --no-hardlinks --no-checkout . "$w/base"
git -C "$w/base" checkout --detach 9b9bef54b9b2691a98ebd1895f04e3c39f3a07cb
python3.12 -m venv "$w/material"
"$w/material/bin/python" -m pip install -r "$w/base/requirements-docs.txt" \
  mkdocs==1.6.1 mkdocs-material==9.8.3 mkdocs-static-i18n==1.3.1 \
  mkdocs-macros-plugin==1.5.0 mkdocs-awesome-nav==3.3.0 \
  Markdown==3.11.5 pymdown-extensions==14.1
(
  cd "$w/base"
  export PATH="$w/material/bin:$PATH"
  make html-i18n
  git diff --exit-code -- doc
  make check-published-search check-published-links check-published-privacy
)
python3.12 -m venv "$w/browser"
b="$w/browser/bin/python"
"$b" -m pip install --only-binary=:all: playwright==1.66.1
"$b" "$w/base/scripts/search-morphology/browser.py" "$w/base/output/html-i18n" > "$w/ready.json"
python3.12 "$p/baseline.py" "$w/base/output/html-i18n" "$w/s0"
python3.12 -m venv "$w/zen"
z="$w/zen/bin/python"
"$z" -m pip install --only-binary=:all: -r "$p/requirements.txt"
"$z" -m unittest discover -s "$p" -p 'test_*.py'
"$z" "$p/probe.py" "$w/base" "$w/direct" direct custom
for scope in en pl cs all; do
  "$z" "$p/probe.py" "$w/base" "$w/$scope-standard" "$scope" default
  "$z" "$p/probe.py" "$w/base" "$w/$scope-custom" "$scope" custom
done
"$z" "$p/probe.py" "$w/base" "$w/all-off" all off
"$z" "$w/base/scripts/check_published_links.py" --site "$w/all-off/site"
"$z" "$p/compare_routes.py" "$w"
"$z" "$p/limits.py" "$w"
"$z" "$p/boundary.py" "$w"
"$b" "$p/disco.py" "$w" > "$w/disco.json"
```

The probe records the CLI exit and limit refusal in each project's
`result.json` so the matrix continues. Other build errors stop the probe.
Review the results and logs before removing the scratch directory. Keep
the report and small result set in Git, with large, reproducible artifacts
outside the checkout.
