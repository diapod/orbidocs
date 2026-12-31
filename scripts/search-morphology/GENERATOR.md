# Building Polish and Czech inflection groups offline

## Result (2026-12-31)

The [generator](generate.py) produced separate dictionaries for Polish (SGJP)
and Czech (variant B). The offline scorer found the target section among the
first five for all 64 queries, compared with 62 for Simplemma. Two builds with
independent source directories and different Python hash seeds reproduced all
six bundle files and the [measurement](generator-results.json) byte for byte.
This measurement predates the [multilingual integration](INTEGRATION.md).

## Context

The [S1 redistribution review](simplemma-redistribution.md) left the source
terms for shipping both Simplemma tables unresolved. Here the generator reads
the site's vocabulary and [locked linguistic inputs](sources.json). It runs
without Python packages, query fixtures or reference tables. Only the offline
scorer needs Simplemma. No Simplemma dictionary is included in the bundle.

## Data and licenses

Keep the two data files and their notices separate. Distribute the notices,
source lock and manifest with the tables. The license choices below concern
the generated linguistic data. No third-party executable is bundled.

- **Polish** uses the [SGJP form list](https://morfeusz.sgjp.pl/doc/license/)
  from the dated 2026-12-13 archive. Its internal ID is
  `pl.sgjp.sgjp-2026.12.14`. The generator copies the full copyright,
  redistribution conditions and disclaimer from the verified archive into
  `pl-NOTICE.txt`. Retain them under BSD-2-Clause, including with binary
  distributions.
- **Czech** uses the Universal Dependencies Czech CAC and CLTT treebanks
  under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
  The Czech adaptation is offered under that license. Preserve attribution,
  links to the sources and license, and indicate changes. Share further
  adaptations under the same or a compatible license. The supplementary
  Czech Hunspell data and Wikidata lexemes are CC0. The
  [Czech notice](cs-NOTICE.md) identifies contributors, source revisions and
  transformations. The lock includes the two small sets of Czech forms and
  their Wikidata revision IDs so a build never depends on mutable entity data.
- **Source updates** require reviewing terms and credits again, updating the
  lock and notices together, then rerunning both builds and inspecting rank
  changes. SHA-256 detects byte drift. It cannot determine licensing terms.

## Selection and output

[Shared operations](lexicon.py) reproduce the [S0 vocabulary](README.md#s0--frozen-reference)
from localized titles and body text. Every output word occurs on that side of
the index. Words absent from the local vocabulary get no expansion.

1. For Polish, keep SGJP analyses with lowercase lemma initials. Group by
   grammatical class and lemma, preserving homonym labels. Separate verbal
   nouns and participles from the verb and distinguish polarity. Prefer noun
   and verbal noun readings when present. Among remaining alternatives keep
   all ties for the most distinct observed forms, counting support before
   selection.
2. For Czech, pool all six CAC and CLTT CoNLL-U splits as lexical sources.
   No UD split serves as a test set. Count ordinary tokens with lowercase
   alphabetic lemmas for NOUN, ADJ, ADV, VERB and AUX. Each token votes for
   its form's lemma and adds a self-vote for the lemma. Ties prefer the form
   itself, then the lexicographically greatest lemma. Fill missing analyses
   using Hunspell with the pinned Czech CC0 files. The reviewed forms of
   `uzel` and `právo` take precedence over both.
3. Each JSON file is a sorted array of sorted, distinct UTF-8 form arrays.
   Drop singletons and duplicate arrays. A form may occur in multiple groups.
   Only expand within groups containing the query term, never transitively.
   The manifest binds both files, notices and source lock to the index hash.

## Measurements and trade-offs

The unchanged Material worker searched the full multilingual S0 index.
Each cell gives the number of target sections ranked first and in the first
five, respectively. [Query expansion and section ranking](README.md) follow
S1. The scorer rechecks every S0 baseline and Simplemma rank plus five control
locations before reporting. This measures section retrieval offline.

| Set | Queries | Original | Simplemma 2.0.0 | Generated |
| --- | ---: | ---: | ---: | ---: |
| PL S0 | 20 | 2 / 3 | 13 / 19 | 15 / 20 |
| CS S0 | 20 | 8 / 10 | 17 / 19 | 18 / 20 |
| PL supplement | 12 | 2 / 4 | 10 / 12 | 10 / 12 |
| CS supplement | 12 | 8 / 10 | 12 / 12 | 12 / 12 |

| Data | Groups | Unique forms | JSON bytes | gzip bytes | Linked positives | Extra false matches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PL | 4,079 | 15,252 | 201,949 | 47,308 | 242/242 | 0/282 |
| CS | 1,599 | 5,009 | 61,999 | 16,682 | 294/294 | 0/272 |

The negative controls already include 26 PL and 25 CS prefix matches.
No extra collisions occurred on the labeled pairs. The counts cover only
these pairs. Sizes exclude notices and the manifest. The nine input files
total 110,644,517 bytes and stay outside the bundle.

**Sensitivity to the Czech sources.** UD alone linked 246/294 positive
pairs and scored 14 / 18 on Czech S0. Adding the Czech CC0 Hunspell input
raised these to 270/294 and 16 / 20. The two Wikidata corrections brought
them to 294/294 and 18 / 20. All three scored 12 / 12 on the supplement.
The corrections were chosen after inspecting S0. The [24 extra cases](supplement.tsv)
use FAQ and supplementary sections of the same index. Neither set estimates
population accuracy or resolves homographs in context.

## Failure modes and reproduction

Use a trusted S0 build. Follow the [S0 setup](README.md#reproduction) at
Orbidocs `6b8452ff58686fe3c1fda82f0659e106814225ad` with sibling Node
`1e42bfea5dd42b7ef6d4aec904eedb9ab8c38ecf`. Set `SITE` to its absolute
`output/html-i18n` directory. Run the commands below from the checkout
containing this generator. Use Python 3.12.2, Hunspell 1.7.3, Node 26.8.2
and zlib 1.2.12 for the reference run. Other zlib versions may change gzip
counts. The scorer executes the pinned worker in Node.

```sh
set -eu
bench=scripts/search-morphology
work=$(mktemp -d)
python3.12 -B -S -m unittest discover -s "$bench" -p 'test_*.py'
python3.12 -B -S "$bench/generate.py" fetch "$work/sources"
for seed in 1 42; do
  PYTHONHASHSEED=$seed python3.12 -B -S "$bench/generate.py" build \
    "$SITE/search/search_index.json" "$work/sources" "$work/bundle-$seed"
done
diff -qr "$work/bundle-1" "$work/bundle-42"

python3.12 -m venv "$work/env"
py="$work/env/bin/python"
"$py" -m pip install --only-binary=:all: --require-hashes -r "$bench/requirements.txt"
node scripts/check_published_search.mjs "$SITE" --stock
for seed in 1 42; do
  PYTHONHASHSEED=$seed "$py" -B "$bench/measure.py" "$SITE" \
    "$work/bundle-$seed" "$work/sources" > "$work/report-$seed.json"
  cmp "$bench/generator-results.json" "$work/report-$seed.json"
done
```

Only `fetch` needs curl and network access for the nine files. Reuse an
existing verified cache for offline builds. Keep it separate from S1's
LibreOffice inputs, which have overlapping filenames. A mismatched cache
entry aborts the run. Fetch into a new directory to diagnose drift.
The build requires a new output directory under an existing parent outside
the site. It checks all inputs before analysis and installs the completed
bundle by rename. Other bilingual indexes may be used for generation.
The comparison refuses changed S0 inputs, fixtures or worker. Keep the
reference results under version control and experimental bundles outside it.
Only the reviewed [publication bundle](data/manifest.json) is tracked.

## Open questions and next checks

Before any deployment, measure additional unseen queries, ambiguous forms,
load time, memory and displayed article order in a separate browser trial.
Check how users reach both notices in any proposed distribution. No browser
integration is part of this experiment.
