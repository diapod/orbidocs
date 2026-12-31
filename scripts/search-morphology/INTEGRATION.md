# Polish and Czech inflections in Material search

## Scope

The multilingual site uses a separate inflection table for each of Polish
and Czech. English keeps the original Material worker. All three query the
same index and can return pages from any locale. The interface language
selects the dictionary, including on translated pages with fallback content.
This is a local, static build with no external search service.

## Delivery and behavior

The [MkDocs hook](publish.py) verifies the [reviewed bundle](data/manifest.json)
and publishes it at `search/inflection/`. The PL and CS footers link to the
corresponding license notices. Each locale's versioned worker embeds only
its table, then imports the stock worker from the same directory. The name
depends on the wrapper, table and original worker filename. The raw JSON
copies remain available for inspection. The browser does not request them
during search. Ordinary builds need no network dictionary downloads,
Hunspell, Simplemma or Playwright.

The [adapter](worker.js) normalizes plain word queries to NFC before lookup
and expansion. It also sends NFC to Material when no alternatives exist.
It preserves the original words for prefix matching. Extra forms get a unit
boost to prevent another wildcard. Matching follows direct groups only.
Article links retain the actual matched spellings for highlighting. The
adapter removes missing-term labels for synthetic alternatives and for
words matched by one of those alternatives. It relies on Material returning
one response per query in order.

Material 9 asks Lunr to require every query term as a title prefix when
suggesting completions. Inside each localized worker the adapter wraps
`Query.prototype.term` to skip the added alternatives only for that
required, trailing-wildcard, title-only lookup. The full-text search still
receives every alternative. This reuses the loaded index and avoids a second
full-text search. The final suggestion preserves the exact prefix typed by
the user, including decomposed characters, so Material can display it and
accept it with the right arrow. The input field itself stays under UI control.

- Quoted strings, operators, numbers, technical punctuation and multi-letter
  uppercase tokens bypass expansion for the whole query. Initial capitals
  work. English text typed on a translated page may match a local spelling.
- Over 256 UTF-16 code units, 12 words or 48 added alternatives, the original
  query passes through unchanged. Unknown words retain prefix matching.
- Expanded terms change ranking. An inflected spelling absent from the
  table has no inferred family. The table cannot
  disambiguate homographs. Quoted searches keep Material's own semantics.

## Verification

Run the following from the Orbidocs root on a trusted build. CI runs
`check-published-search` on both the validation and Pages paths. It checks
the generated assets, deep relative paths, real worker protocol, phrases,
title suggestions and passthrough. Against the full multilingual index,
each of the 32 targets per language must rank in the first five. At least
25 Polish and 30 Czech targets must rank first. Decomposed forms must send
the same query to Material. Use `--stock` on the Node script only
when replaying the pre-integration S0 build.

```sh
set -eu
make docs-env
make html-i18n
make check-published-search
work=$(mktemp -d)
python3.12 -m venv "$work/env"
py="$work/env/bin/python"
"$py" -m pip install --only-binary=:all: playwright==1.66.1
"$py" -B scripts/search-morphology/browser.py output/html-i18n > "$work/browser.json"
```

The optional [browser test](browser.py) needs an installed Google Chrome.
It starts a temporary loopback HTTP server and a fresh headless browser,
blocks external page requests, opens search by URL in EN, PL and CS, edits
the localized queries, accepts suggestions in NFC and NFD, checks a
technical identifier and follows section links from decomposed queries.
The [probe](probe.js) sends the same queries and index to the stock
and localized workers, alternating order after one warm-up per worker.
It checks identical result items across Unicode forms, compares suggestions
with Material for two prefixes per language, and compares complete results
for two phrases and five technical controls.

### Browser measurement (2026-12-31)

The [recorded run](browser-results.json) uses Orbidocs `4dc19694` with the
worker fixes applied and Material 9.8.3. Each language lists stock and
localized results on the same index, in that order.
Ranks and times follow [S0 queries](queries.tsv) then the
[supplement](supplement.tsv), filtered by locale. A missing section has
rank `null`. These ranks use all positive-scoring anchored hits in descending
score order as in [S1](README.md). The UI groups hits by article, so this
metric alone cannot verify the rendered order.

| Locale and worker | First | First five | Median query | p95 query | Setup |
| --- | ---: | ---: | ---: | ---: | ---: |
| PL original | 4/32 | 7/32 | 0.50 ms | 7.5 ms | 2.38 s |
| PL inflected | 25/32 | 32/32 | 1.25 ms | 9.6 ms | 2.30 s |
| CS original | 16/32 | 20/32 | 0.20 ms | 10.3 ms | 2.51 s |
| CS inflected | 30/32 | 32/32 | 0.40 ms | 13.1 ms | 2.45 s |

All 42 queries whose NFD spelling differs from NFC produced identical
result items in both forms. The remaining 22 have identical input bytes.
Chrome displayed and accepted the first completion for each language
in both forms. The following medians cover ten complete worker replies
per prefix and worker, alternating which worker ran first.

| Input | Suggested last word | Original | Inflected |
| --- | --- | ---: | ---: |
| `suwerenność uż` | użytkownika | 2.05 ms | 2.00 ms |
| `suwerenność int` | inteligencji | 42.50 ms | 44.05 ms |
| `suverenita už` | uživatele | 0.30 ms | 0.30 ms |
| `suverenita int` | inteligence | 42.60 ms | 43.20 ms |

Chrome 159.0.8154.113 and Playwright 1.66.1 ran on macOS. The extra worker
script sizes were 206,016 B for PL and 65,869 B for CS (49,166 and 18,476 B
with gzip level 9). Only the worker for the selected locale is requested.
The original worker still loads. A separate comparison on the same
documentation revision (`fcf3a1f3`) produced byte-identical indexes with
and without the worker fixes. On the labeled
[lexical pairs](families.tsv) all 536 positive pairs shared a group.
No new match appeared among the 554 negative pairs. Existing prefix matches
remain possible. These counts do not measure false positives on all pages.

Each query time includes transfer of the result back to the page. Setup
includes script loading, index cloning and worker initialization from an
already parsed index. Both timings exclude UI rendering. These are local
measurements on a small regression suite. The two Czech corrections were
chosen after examining S0. Timing differences depend on the machine, load
and cache state. Initialization always ran the stock worker first.

## Refresh and failure handling

The manifest's index hash records the vocabulary snapshot. Routine text
edits need no table regeneration. To add new families, run the
[offline generator](GENERATOR.md) twice against the new multilingual
index. Compare the bundles, review provenance and changes, then replace
the six files in `data/` together. Run the document gates and repeat the
browser test. Keep the [Polish notice](data/pl-NOTICE.txt) and
[Czech attribution and ShareAlike terms](data/cs-NOTICE.md) with the data.

A missing table, mismatched digest or unknown Material worker URL stops
the build. When upgrading Material, check message types, reply ordering,
query parsing, suggestions and highlights against the new worker before
publishing. Test additional queries and slower devices before extending
the measured performance claims.
