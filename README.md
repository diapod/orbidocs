# Distributed Intelligence Agency Documentation

[![Orbidocs Schema Validation](https://github.com/diapod/orbidocs/actions/workflows/orbidocs-schema-validation.yml/badge.svg?branch=main)](https://github.com/diapod/orbidocs/actions/workflows/orbidocs-schema-validation.yml)

## Brand Identity

- Umbrella project / organization: **Distributed Intelligence Agency**
- System and protocol family: **Orbiplex**
- First public federation and its community: **Emergat**, primary domain **`emergat.org`**
- Website: https://distributed-intelligence.agency/
- Contact: team@distributed-intelligence.agency
- GitHub organization: https://github.com/orgs/diapod/

Proposed community call: **Emergat. Agency emerges from participation.**

## Repository Layout

The canonical documentation tree now lives under `doc/` and is divided first by
main domain, then by workflow position inside that domain.

### Domains

- `doc/normative/` – vision, values, constitution, and constitutional operational acts.
- `doc/project/` – challenges, memos, stories, proposals, requirements, and solutions.
- `doc/schemas/` – canonical machine-readable schemas and example artifacts.
- `doc/schemas-gen/` – generated human-facing schema pages and schema index.

### Normative workflow

`ideas -> vision -> core-values -> constitution -> constitutional-ops -> schemas`

Canonical positions:

- `doc/normative/10-ideas/`
- `doc/normative/20-vision/`
- `doc/normative/30-core-values/`
- `doc/normative/40-constitution/`
- `doc/normative/50-constitutional-ops/`

Supplementary normative material lives outside that main workflow:

- `doc/normative/90-supplementary/`

### Project workflow

`challenges -> memos -> stories -> proposals -> requirements -> solutions -> schemas`

Canonical positions:

- `doc/project/10-challenges/`
- `doc/project/20-memos/`
- `doc/project/30-stories/`
- `doc/project/40-proposals/`
- `doc/project/50-requirements/`
- `doc/project/60-solutions/`

Within `doc/project/60-solutions/`, keep a distinction between:

- component pages such as `node.md` or `node-ui.md`,
- generated capability overviews such as `CAPABILITY-MATRIX.*.md`,
- and hybrid contract maps such as `CAPABILITY-REGISTRY.*.md` (manual semantics
  with a generated, exhaustive host-local catalogue).

`CAPABILITY-REGISTRY.*.md` is the human-facing read model for stable
`capability_id` semantics. It should be updated whenever capability ids, wire
names, semantic role boundaries, or primary runtime ownership change in `node`
or the corresponding proposals.

Project workflow stays subordinate to the normative one. If a project document starts
governing authority, identity, sanctions, disclosure, exceptions, or other high-stakes
social rules, it should be promoted into `doc/normative/40-constitution/` or
`doc/normative/50-constitutional-ops/`.

## Key Repository Files

- `README.md` – repository entry point.
- `AGENTS.md` – guidance for documentation agents.
- `DOCS-I18N.md` – locale-detection and normalization rules.
- `TRACEABILITY.md` – linking convention across workflows and schema semantics.
- `Makefile` – schema validation, schema doc generation, PDF rendering, and HTML builds.
- `mkdocs.yml` – single-site HTML build config.
- `mkdocs.i18n.yml` – multilingual MkDocs config template.
- `mkdocs.i18n.generated.yml` – generated multilingual MkDocs config with project nav expanded from local `.nav.yml` files.
- `.github/workflows/orbidocs-pages.yml` – GitHub Pages build/deploy workflow for the `public` branch.
- `requirements-docs.txt` – Python dependencies for schema validation and MkDocs builds in CI.
- `scripts/validate-json-schemas.sh` – schema/example validator wrapper.
- `scripts/check-capability-registry.py` – checks the curated tables, generated host-local catalogues, legacy Rust projection and fixtures against `node:capability/capability-registry.v1.json`.
- `scripts/generate-capability-registry-docs.py` – refreshes the marked PL/EN host-local catalogues, grouped by canonical owner, without changing manual prose or the curated semantic tables.
- `scripts/generate-schema-docs.py` – generator for human-facing schema pages.
- `scripts/generate-workflow-coverage.py` – generator for workflow coverage overview.
- `scripts/build-site-docs.py` – staging-tree normalizer for the developer HTML build.
- `scripts/build-i18n-docs.py` – staging-tree normalizer for multilingual HTML builds and generator of `mkdocs.i18n.generated.yml`.

## Schemas

Canonical schemas live in `doc/schemas/`.

Representative files:

- `doc/schemas/transcript-segment.v1.schema.json`
- `doc/schemas/transcript-bundle.v1.schema.json`
- `doc/schemas/answer-room-metadata.v1.schema.json`
- `doc/schemas/signal-marker.v1.schema.json`
- `doc/schemas/signal-transform-event.v1.schema.json`
- `doc/schemas/proof-of-personhood-attestation.v1.schema.json`
- `doc/schemas/ubc-allocation.v1.schema.json`
- `doc/schemas/ubc-settlement.v1.schema.json`
- `doc/schemas/examples/`
- `doc/schemas/examples/invalid/`
- `doc/schemas/README.md`
- `doc/schemas-gen/schema-index.md`
- `doc/schemas-gen/schemas/*.md`

## Build and Validation

### Local documentation tools

With Python 3.12 installed, run `make docs-env` once and again after changes
to `requirements-docs.txt`. Subsequent Make invocations prefer the ignored
`local/docs-venv/bin` for MkDocs, Python and schema validation. No shell
activation is needed. CI installs the same requirements directly. Without
this opt-in, Make continues to use the tools on your path.

The local environment checks the MkDocs distribution file list. Some
packaged installations omit it, which makes mkdocs-static-i18n warn and
fall back to a built-in list of Lunr languages. This setup preserves
warning reporting and needs no changes to system packages.

To build [Zensical Classic](scripts/zensical/S5.md) independently, run
`make zensical-env`, `make html-zensical` and `make check-zensical`.
Use `make html-zensical-serve` for a local preview. The result goes to
`output/html-zensical`. Both renderers share source staging, so run them
sequentially in a checkout. With both sites built from the same sources,
run [`make check-zensical-parity`](scripts/zensical/S6.md) to compare
fragment targets, navigation, diagrams, sitemap and search artifacts.
The [validation workflow](.github/workflows/orbidocs-schema-validation.yml)
runs the two builds in parallel in separate checkouts, then checks the
staged inputs and the finished sites. See [S7](scripts/zensical/S7.md)
for local reproduction and the [migration measurements](scripts/zensical/README.md)
for the browser and accessibility checks. [S8](scripts/zensical/S8.md)
rehearses the HTTPS switch and return with cached pages. [S14](scripts/zensical/S14.md)
retains Material for recovery. The [S8 redirect criteria](scripts/zensical/S8.md#redirect-criteria)
apply to `docs.orbiplex.ai`. The GitHub alias has a separate infrastructure issue.

[S9](scripts/zensical/S9.md) trims indentation in both static menus.
`make check-pages-size` measures the Material tree and its uncompressed
Pages TAR. With both sites available, `make check-zensical-size` also
measures Classic and both transition trees. Install GNU tar as `gtar` on
macOS. Each measurement warns at 900 MB and fails at 1,000 MB (decimal).

[S10](scripts/zensical/S10.md) checks historical pages, downloads and
fragments from `public` in both link gates. Keep previous bookmarks
working when moving a heading or retiring a page.

### Documentation privacy

Use stable host/address pseudonyms and keep the reverse map local. See the
[convention and review rules](doc/ops/howto/documentation-pseudonyms-howto.md).

```sh
make test-document-privacy
make check-no-absolute-local-paths
```

After `make html-i18n`, run `make check-published-privacy` before publication. The
validation workflow runs both commands on `main` and pull requests affecting
documentation or its build inputs, without uploading or deploying the site.
Deployment remains in the separate Pages workflow for `public`.

### JSON Schema syntax only

```sh
make check-json-syntax
```

### Full schema validation

```sh
make validate-schemas
```

### Node schema mirrors

With a sibling Node checkout, compare every declared mirror without changing files:

```sh
make check-schema-mirrors
# Or select another checkout:
make check-schema-mirrors NODE_SRC=../another-node
```

The check reuses the synchronizer's whitelists and filename mappings, including
middleware, Schema Gate, shared schemas, examples, golden vectors and the media
registry. It compares exact bytes; unrelated destination files are outside its
scope. Exit 0 means all declared mirrors match; exit 1 reports `missing`,
`different` or unreadable files; exit 2 means an invalid Node root or CLI usage.
It does not fetch Node or repair drift. After reviewing discrepancies, use
`make sync-schemas` (with the same `NODE_SRC`) to copy canonical files, then check
again. `make check-sync-schema-targets` runs the synchronizer's isolated tests.

### Capability registry consistency

With the canonical Node repository checked out alongside Orbidocs:

```sh
make capability-registry-docs
make test-capability-registry-docs
make check-capability-registry
```

For a different Node checkout, regenerate with
`make capability-registry-docs NODE_SRC=path/to/node` and check the generated
blocks without writing with `make check-capability-registry-docs NODE_SRC=path/to/node`.
Missing input or missing/ambiguous block markers fail rather than silently
overwriting prose or producing an empty catalogue. Both destinations are checked
before either is updated; unchanged files are not rewritten.

`docs-gen` and HTML builds use the committed catalogue and do not require Node.
Standalone Orbidocs CI tests the generator on fixtures; checking catalogue
freshness against the canonical registry requires the explicit Node-backed check
above. It is not a live probe of host availability or a runtime readiness claim.

### Mermaid diagrams

```sh
make check-mermaid-links
make check-mermaid-syntax
```

The first check validates local `click` links. The second parses and renders
each Mermaid block under `doc/` and each standalone `.mmd` or `.mermaid` file
there. Both checks run in validation and before Pages deployment.

The syntax check needs Chrome or Chromium. Set `CHROME_BIN` if the browser
is outside the usual search path. The first run downloads Mermaid 11.17.2
from unpkg and caches it in `build/mermaid-11.17.2.min.js`. For offline
use, put the same bundle there beforehand. The check verifies its SHA-256
on every run. When updating Mermaid, review the version and checksum in
`scripts/check_mermaid_syntax.py` together.

In sequence and state diagram labels, use a period, a comma or Mermaid's
`#59;` for a literal semicolon. A raw semicolon can split a message or
silently create extra states even when the diagram renders.

### Regenerate human-facing schema pages

```sh
make schema-docs
make check-schema-pages
```

The read-only check compares the pages in `doc/schemas-gen/schemas/` with
the canonical schemas, including nested sources such as `_shared/`. Both
the check and the generator reject orphan pages and conflicting output
names. When retiring a schema, remove its generated page after checking
the references. The generator never deletes pages. CI also checks for
missing pages before regeneration and compares the generated content.

### Normalize multilingual docs tree

```sh
make i18n-docs
```

### Build developer HTML site

```sh
make html-dev
```

### Build the multilingual sites

Use the [Classic environment](scripts/zensical/S5.md) for the public renderer.

```sh
make html-zensical
make check-zensical
```

For the Material reference, run the following separately in the same checkout.

```sh
make html-i18n
make check-published-links
```

Both CI workflows check local hyperlinks in the finished HTML, including
navigation, language switches and fragment targets. A directory URL must
have an `index.html`. The check reports the referring HTML file and line
and makes no network requests.

The same gate checks the published sitemap against the staged Markdown,
its gzip copy, the pointer in `robots.txt` and each page's canonical URL.
Unchanged copies and language fallbacks point to the root-language URL.
Distinct translations link to each other in the sitemap. The language
switch stays available on every page. The gate also checks that search
accepts an empty query, including on the error page.

To check search after the multilingual build, run
`node scripts/check_published_search.mjs output/html-zensical` with Node.js 18
or newer. It exercises the generated Material worker on the three versions
of the Vision document. It needs no npm packages or network access.

The shared index keeps Polish `i`, Czech `a` and English `of` searchable
inside quoted queries. Both renderers use the same Polish and Czech
inflection dictionaries. Search preserves diacritics and supports prefixes.
It does not match all inflected forms. Some MkDocs installations omit package file
metadata, triggering a Lunr language detection warning even when the
worker and the multilingual index work. Check the generated site before
diagnosing missing results from that warning alone.

Write relative Markdown links in the source tree. The multilingual build
rebases them as it removes language directories and suffixes. When shared
pages link to translated headings, keep the translated permalink and add
the common anchor immediately above the heading. For example, the empty
block below exposes the same ID to MkDocs and the browser.

```html
<div id="culture-as-a-low-pass-filter" markdown="1"></div>
```

### Compatibility alias

```sh
make html
```

`html` remains a compatibility alias for `html-dev`. Use `html-zensical`
for a preview of the public renderer.

## GitHub Pages

The [Pages workflow](.github/workflows/orbidocs-pages.yml) runs the shared
documentation gates on each push to `public` when publication is enabled.
It retains a verified Zensical Classic and Material pair from that revision
before deploying the exact Classic archive. Manual runs default to
`verify`, which saves both archives without deploying.

**Automatic publication was enabled on 2027-01-01.** See the
[S15 rehearsal](scripts/zensical/S15.md) and [S16 release record](scripts/zensical/S16.md#release-record).
Follow the [Classic publication procedure](scripts/zensical/S16.md#publish-classic)
to verify the upload and Cloudflare responses. A nonempty repository
variable `ORBIDOCS_PAGES_PAIR` pauses ordinary publication.
[Restoring Material](scripts/zensical/S16.md#restore-material) requires
the approved manifest hash and the original hosted pair. Keep the
freeze in place after a return until [resumption](scripts/zensical/S16.md#resume-publication)
is approved.

For the custom domain:

- set **Pages -> Source** to `GitHub Actions`,
- set **Pages -> Custom domain** to `docs.orbiplex.ai`,
- create a DNS `CNAME` record:
  - `docs.orbiplex.ai -> diapod.github.io`
- verify the parent domain `orbiplex.ai` in GitHub to reduce takeover risk.

### Build PDF artifacts

```sh
make output
```

## Outputs

- `make html-dev`
  - developer single-site build
  - output: `output/html`
- `make html-i18n`
  - multilingual Material reference
  - output: `output/html-i18n`
- `make html-zensical`
  - multilingual Zensical Classic build
  - output: `output/html-zensical`
- `make output`
  - PDF artifact build
  - output: `output/pdf`

## Traceability Summary

The repository uses a stratified traceability model.

### Normative path

`doc/normative/30-core-values -> doc/normative/40-constitution -> doc/normative/50-constitutional-ops -> doc/schemas-gen -> doc/schemas`

### Project path

`doc/project/10-challenges -> doc/project/20-memos -> doc/project/30-stories -> doc/project/40-proposals -> doc/project/50-requirements -> doc/schemas`

These paths are intentionally not symmetric. Normative documents carry legitimacy and
constraints. Project documents explore, narrow, and operationalize design choices. Both
meet in data contracts under `doc/schemas/`.

## Node Implementation Bridge

The closest implementation-side counterpart of the `orbidocs` solutions layer lives in:

- `../node/docs/implementation-ledger.toml`
- `../node/docs/IMPLEMENTATION-LEDGER.md`

For capability semantics specifically, also reconcile against:

- `../node/capability/src/lib.rs`
- `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md`
- `doc/project/60-solutions/CAPABILITY-REGISTRY.pl.md`

This ledger is not generated from `orbidocs`. It is maintained manually in the
`node` repository and should be reconciled there against:

- `doc/project/60-solutions/*`
- `doc/schemas/*`
- and, where they introduce implementation-relevant decisions, selected project
  `proposals`, `requirements`, `stories`, and `memos`

That split is intentional:

- `orbidocs` remains the semantic and architectural source
- `node` keeps the repository-local implementation mapping, ownership, and coarse status
