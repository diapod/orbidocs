# Polish and Czech search morphology · S0 and S1

**Current multilingual build.** See the [integration and browser checks](INTEGRATION.md)
for the shipped dictionaries, boundaries, performance and refresh procedure.
The sections below record the earlier baseline.

Measured on 2026-12-31. This is an offline experiment. It does not change the
published search worker, its configuration, CI, or the site's assets.

**Recommendation.** Keep Simplemma as the offline quality reference for both languages.
It reached the target section in the first five results in 19 of 20 cases per
language and introduced four extra lexical collisions across both sets.
Hunspell recovered the other two sections at a cost of 29 extra collisions
relative to the baseline. Retain it as the recall comparator.
**Hold public distribution of both Simplemma 2.0.0 tables.** The
[redistribution review](simplemma-redistribution.md) found mixed source terms,
including potential non-commercial inputs in both languages. A public pilot
needs traceable inputs and a fresh evaluation on other parts of the site.

**Follow-up.** The [offline dictionary generator](GENERATOR.md) uses SGJP
for Polish and independently sourced Czech data (variant B). Its separate
[measurement](generator-results.json) preserves this S1 reference.

## S0 · frozen reference

- Orbidocs revision `6b8452ff58686fe3c1fda82f0659e106814225ad` built with
  `make html-i18n` from an isolated archive. The sibling Node revision was
  `1e42bfea5dd42b7ef6d4aec904eedb9ab8c38ecf`. The parallel documentation
  changes subsequently committed in `58d36adb` are outside the frozen corpus.
- The index has 30,670 records. The `pl/` subset has 1,574 and `cs/` has 218.
  All other records stay in the search. The configured language is `en`
  with an empty pipeline. The comparison pins index, worker and fixture
  digests in [compare.py](compare.py).
- [families.tsv](families.tsv) contains 26 groups per language with positive
  forms and deliberately confusable negatives. Every form and contrast
  occurs in the corresponding title or text vocabulary. Strip markup,
  decode entities, lowercase and take Unicode letter runs of at least three
  characters. This yields 22,502 Polish-side and 9,194 Czech-side types,
  including technical fragments and words from other languages.
- [queries.tsv](queries.tsv) fixes one expected section per two-word
  query before S1. These are deliberately difficult cases from the translated
  normative documents Vision and Core Values. They are a regression
  suite, not a random sample of user traffic. Four query terms are absent
  from their local vocabulary (`edukacji`, `energetycznego`, `doba`, `energetické`).
- [rank.mjs](rank.mjs) exercises the actual bundled Material worker against
  the complete multilingual index. For a common section metric, flatten the
  article groups, exclude root pages and zero-score entries and sort sections
  by decreasing worker score with stable ties. The rank is one-based, with
  `null` for an absent target. This does not measure rendered article order.
- Before adding expansions, the worker scored **3/20 PL and 10/20 CS** at
  rank five. The five existing quoted Vision checks passed across EN, PL and
  CS. We also saved each first location for `P104-013`, `nym/dh`, `did:obx`,
  `pseudonym-vault.v1` and `X25519MLKEM768`. All 40 baseline ranks and all
  five locations matched on replay. Existing quoted checks use a Vision
  subset. These controls do not establish UI compatibility for a future change.

## S1 · comparison

### Section retrieval

The proposed threshold is 19/20 in each language, retaining each baseline
top-five hit. Each cell below counts queries out of 20. The main comparison
uses a static vocabulary. The last column also analyzes unseen query forms
offline and allows them to reach singleton groups.

| Locale | Variant | First | First five | First five with query analysis |
|---|---|---:|---:|---:|
| PL | Current | 2 | 3 | — |
| PL | Hunspell | 14 | 20 | 20 |
| PL | Simplemma | 13 | 19 | 19 |
| PL | Snowball | 9 | 16 | 17 |
| CS | Current | 8 | 10 | — |
| CS | Hunspell | 17 | 20 | 20 |
| CS | Simplemma | 17 | 19 | 19 |
| CS | Snowball | 17 | 19 | 19 |

No variant lost a baseline top-five hit. Simplemma ranked the relevant
sections for `użytkownicy dane` and `uživatelé data` sixth and eighth.
Hunspell ranked both first. Query analysis added one top-five hit to
Snowball PL (`edukacji rozwoju`). An unchanged hit count can hide rank
changes. See [results.json](results.json) for all ranks.

The offline harness selects the query language from the fixture. Hunspell
uses all stems from `-s`, Simplemma uses its non-greedy lemma and Snowball
uses the respective language stemmer. The static variant keeps only groups
with at least two observed forms. It builds the inverse lookup from those
forms alone. An ambiguous form can reach several groups in one step.
The groups never merge transitively. The original terms retain Material's
prefix expansion. Each extra form is an optional exact term with unit
boost (`^1`), excluding forms already reachable by a query prefix.
This flattening can reward matches on multiple variants of one word.
Only simple lowercase alphabetic queries participate in this simulation.

### Lexical coverage and false matches

For each group, test every ordered pair of distinct positive forms and
both directions of each form against each contrast. Deduplicate pairs.
A pure analyzer match means any shared analysis key. The combined measure
also counts a target beginning with the query token. It approximates token
matching separately from actual worker ranking. A negative is an unwanted
link under the fixture's strict inflection criterion. Related words and
ambiguous forms may still be useful in other contexts.

| Locale | Variant | Pure matches (+ / −) | Combined positive | Combined negative | Extra negative |
|---|---|---:|---:|---:|---:|
| PL | Prefix | — | 36/242 | 26/282 | — |
| PL | Hunspell | 234 / 26 | 234/242 | 52/282 | 26 |
| PL | Simplemma | 220 / 4 | 224/242 | 30/282 | 4 |
| PL | Snowball | 196 / 14 | 197/242 | 38/282 | 12 |
| CS | Prefix | — | 51/294 | 25/272 | — |
| CS | Hunspell | 282 / 6 | 283/294 | 28/272 | 3 |
| CS | Simplemma | 294 / 0 | 294/294 | 25/272 | 0 |
| CS | Snowball | 250 / 54 | 251/294 | 72/272 | 47 |

Hunspell links `nazwę` with `nazwać` and misses `człowiek` with `ludzi`.
Simplemma links `uprawnienie` with `uprawniony` and misses `prawa` with
`prawo`. Snowball links Czech `síti` with `síto` and `právo` with `právě`.
The counts describe the labeled lexical pairs. No one judged the relevance
of every returned section, so they cannot estimate site-wide precision.

### Size in bytes

| Locale | Variant | Build input | Groups | Static JSON | gzip -9 |
|---|---|---:|---:|---:|---:|
| PL | Hunspell | 5,509,638 | 4,115 | 296,642 | 63,314 |
| PL | Simplemma | 1,037,872 | 3,787 | 259,766 | 59,447 |
| PL | Snowball | 8,772 | 4,095 | 256,773 | 59,567 |
| CS | Hunspell | 3,767,937 | 1,927 | 101,276 | 24,888 |
| CS | Simplemma | 318,096 | 1,668 | 85,938 | 21,731 |
| CS | Snowball | 10,159 | 1,689 | 83,262 | 21,380 |

Build inputs use different representations. Hunspell counts raw `.aff`
plus `.dic`. Simplemma counts compressed `.plzma` files. Snowball needs
no dictionary and the figures count its generated language-specific
Python source. Shared runtime and engine code are excluded. The last
two columns compare the same representation, a sorted, minified UTF-8
JSON map from analysis key to observed forms. The tables exist only in
memory during this measurement. Sizes exclude any client code and do
not predict browser memory use.

### Licensing inventory

| Engine | Software | Data |
|---|---|---|
| Hunspell 1.7.3 | [MPL 1.1, GPL 2+ or LGPL 2.1+](https://github.com/hunspell/hunspell/blob/v1.7.3/src/hunspell/hunspell.hxx) | [PL spellchecker](https://github.com/LibreOffice/dictionaries/blob/79195b017e6d70151337856c59e7d13d311d6630/pl_PL/README_pl_PL.txt) lists GPL 2, LGPL 2.1, MPL 1.1, Apache 2.0 and CC BY 4.0. [CS spellchecker](https://github.com/LibreOffice/dictionaries/blob/79195b017e6d70151337856c59e7d13d311d6630/cs_CZ/README_en.txt) specifies GNU GPL without a version in the spellchecker paragraph. Exclude the thesaurus and hyphenation notices. |
| Simplemma 2.0.0 | [MIT](https://pypi.org/project/simplemma/2.0.0/#credits-and-licenses) | [Polish notices](https://github.com/adbar/simplemma/blob/v2.0.0/licenses/PL_License.txt) include attribution and redistribution conditions. Upstream lists several sources, including ODbL and CC BY 4.0 data. The [license directory](https://github.com/adbar/simplemma/tree/v2.0.0/licenses) does not establish a single license for each complete PL or CS lookup. |
| Snowball | [snowballstemmer 3.2.1, BSD-3-Clause](https://pypi.org/project/snowballstemmer/3.2.1/) | Rule-based, no separate dictionary in this experiment. |

The [Simplemma review](simplemma-redistribution.md) separates the software
license, the two input dictionaries and the specific S1 outputs. It gives
the release conditions and the limits of the evidence for each language.
No dictionaries, generated lookup tables or third-party implementations are
bundled here.

## Reproduction

Use an isolated, trusted build at the S0 revision. Keep this experiment
in a separate checkout from that build. The site used MkDocs 1.6.1,
Material 9.7.7, static-i18n 1.3.1, awesome-nav 3.3.0 and macros 1.5.0.
Run `make html-i18n` in the clean S0 checkout with its normal prerequisites.
Set `SITE` to its absolute `output/html-i18n` directory. Run the following
from the Orbidocs root containing this experiment. The comparison used
Node 26.8.2, Hunspell 1.7.3, Python 3.12.2 and zlib 1.2.12.
The worker executes in Node and must come from a trusted source.

```sh
set -eu
bench=scripts/search-morphology
work=$(mktemp -d)
python3.12 -m venv "$work/env"
py="$work/env/bin/python"
"$py" -m pip install --only-binary=:all: --require-hashes -r "$bench/requirements.txt"
rev=79195b017e6d70151337856c59e7d13d311d6630
base=https://raw.githubusercontent.com/LibreOffice/dictionaries
for lang in pl_PL cs_CZ; do
  for ext in aff dic; do
    curl -fsSL "$base/$rev/$lang/$lang.$ext" -o "$work/$lang.$ext"
  done
done
node scripts/check_published_search.mjs "$SITE" --stock
"$py" -B "$bench/test_compare.py"
"$py" -B "$bench/compare.py" "$SITE" "$work" > "$work/results.json"
diff -u "$bench/results.json" "$work/results.json"
```

The runner rejects dictionary, fixture, worker and index drift. Compressed
byte counts may vary with zlib. Inspect differences before updating any
reference. Two runs with different Python hash seeds produced identical
[results](results.json). A second build from the S0 archive also reproduced
the index and the entire results file byte for byte. No search changes or
deployment follow from S1.
