# Simplemma 2.0.0 · redistribution review for S1

Reviewed 2026-12-31 for the [Orbidocs morphology comparison](README.md).
This is an engineering release recommendation for the two measured artifacts.
It does not settle whether a particular linguistic fact attracts protection.

| Artifact | Recommendation | Reason |
|---|---|---|
| S0/S1 harness, fixtures and measurements | Keep in Orbidocs | The fixtures are our own examples. The report includes scores and diagnostic pairs over those examples. No upstream lookup table, override file, wheel or generated search table ships here. |
| Polish grouped JSON, 259,766 bytes | Hold publication | Two permissive Polish notices cover named sources. Other possible inputs include non-commercial and GPL material. The release does not trace the retained rows back to their sources. |
| Czech grouped JSON, 85,938 bytes | Hold publication | Possible sources include ODbL lists and both commercial-use-compatible and non-commercial treebanks. Provenance for the combined mapping is missing. |

These holds apply equally to downloads, browser assets and embedded copies
of the tables. They express uncertainty about the rights needed to publish
the particular combination. They do not establish that either table is
unconditionally prohibited or that the documentation or worker inherits a
dictionary license.

## What was measured

The [pinned wheel](requirements.txt) comes from [PyPI 2.0.0](https://pypi.org/project/simplemma/2.0.0/#credits-and-licenses).
Its installed license directory contains only the MIT text. Its own metadata
refers readers elsewhere for the linguistic data. The matching
[source tag](https://github.com/adbar/simplemma/tree/22a19bd457e332fd9b109ebf30ffdbb867d999ad)
has a separate [licenses directory](https://github.com/adbar/simplemma/tree/22a19bd457e332fd9b109ebf30ffdbb867d999ad/licenses).
The [MIT notice](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/LICENSE)
must accompany copies or substantial portions of the software. Invoking a
locally installed copy does not establish a license for its data.

S1 retains groups of at least two observed forms under the analyzer's
key. That key can itself be absent from the documentation. Sending this
map to a browser gives the recipient reusable form-to-lemma associations.

| Count | PL | CS |
|---|---:|---:|
| Entries decoded from the shipped dictionary | 3,669,768 | 362,550 |
| S1 group keys | 3,787 | 1,668 |
| Keys absent from the local vocabulary | 996 | 394 |
| Retained form-to-key pairs | 16,103 | 5,457 |
| Exact matches in the shipped dictionary | 15,470 | 5,160 |
| Exact matches in the tagged override file | 384 | 517 |
| Of those override matches, form differs from key | 338 | 298 |

The rows overlap. They cannot be added to assign origins. An identical
pair may come from a general rule, several sources or independent observation.
Conversely, an unmatched row need not be free of upstream contributions.

To reproduce the counts, use the [S0 build and environment](README.md#reproduction).
Take the pinned site's `docs`, call `vocabulary`, then `analyze("simplemma", ...)`
on that vocabulary and keep the multi-form groups from `families` in
[compare.py](compare.py). Enumerate each distinct `(form, key)` in those groups.
Compare each UTF-8 form and key with the exact bytes in
[`_load_dictionary_from_disk`](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/simplemma/strategies/dictionaries/dictionary_factory.py).
Also intersect with each tagged [PL](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/overrides/pl.tsv)
or [CS](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/overrides/cs.tsv)
TSV after swapping its lemma and form columns. Preserve case and spelling.
The following SHA-256 values identify the files used.

| File | SHA-256 |
|---|---|
| `pl.plzma` | `c1289648973342d30a02c9715134dee64b07c3439fd23b3a54812c4b613c19f6` |
| `cs.plzma` | `1c36d9db67219fc1ddc90ff977552c66397ba500c989910f9bf727c2b836df77` |
| `training/overrides/pl.tsv` | `1582ade2019e3f287d221f9e3620de90c10edad8d77e72bf485491e4167fc5fb` |
| `training/overrides/cs.tsv` | `e5fb7234e7399dcdad15d9f34522bb0e2184ea8f7c2c7ef43c7dd1813e3cfac4` |

## Provenance and version boundary

The [2.0.0 builder](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/dictionary_builder.py)
combines a base, a Wikidata fill layer enabled for both languages and reviewed
overrides. The [training instructions](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/README.rst#L275-L305)
and [dictionary update](https://github.com/adbar/simplemma/commit/34ee261152b7383d251b27ad98fb4a106c39de10)
identify the training splits as inputs to the corrections. This use goes
beyond scoring the dictionaries against held-out data.

The [downloader](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/download_eval_data.py)
pins Universal Dependencies 2.18. The [miner](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/build_override.py)
pools the [matching train splits](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/training/eval_gate.py)
without a license filter. These r2.18 repositories have files matching
`*-ud-train.conllu` and the following license notices.

| Language | Possible inputs under the tagged procedure |
|---|---|
| PL | [PDB](https://github.com/UniversalDependencies/UD_Polish-PDB/blob/r2.18/LICENSE.txt) CC BY-NC-SA 4.0, [LFG](https://github.com/UniversalDependencies/UD_Polish-LFG/blob/r2.18/LICENSE.txt) GNU GPL 3.0, [MPDT](https://github.com/UniversalDependencies/UD_Polish-MPDT/blob/r2.18/LICENSE.txt) CC BY-SA 4.0 |
| CS | [FicTree](https://github.com/UniversalDependencies/UD_Czech-FicTree/blob/r2.18/LICENSE.txt) CC BY-NC-SA 4.0, [CAC](https://github.com/UniversalDependencies/UD_Czech-CAC/blob/r2.18/LICENSE.txt) and [CLTT](https://github.com/UniversalDependencies/UD_Czech-CLTT/blob/r2.18/LICENSE.txt) CC BY-SA 4.0 |

The [FicTree README](https://github.com/UniversalDependencies/UD_Czech-FicTree/blob/r2.18/README.md)
also mentions 3.0 in prose. Its license file and metadata specify 4.0.
Both versions restrict commercial reuse. The split filenames in the
[PDTC Git tree](https://github.com/UniversalDependencies/UD_Czech-PDTC/tree/r2.18)
have extra suffixes. The Git tree alone does not establish the packaged
archive layout. This is an input risk list, not an exhaustive build manifest
or proof that a particular corpus contributed a retained row.

**Later correction.** Simplemma [changed the license filter](https://github.com/adbar/simplemma/commit/487cc7430c3975feaa82a25765acf41ffcb9f809)
after 2.0.0. The [UD 2.19 notice](https://github.com/adbar/simplemma/blob/487cc7430c3975feaa82a25765acf41ffcb9f809/licenses/UD_Treebanks.txt)
lists only MPDT for PL and CAC plus CLTT for CS, all CC BY-SA 4.0.
That is evidence about later corrections. It cannot retroactively clear
the pinned dictionaries. The [later build notes](https://github.com/adbar/simplemma/blob/ab032ddc9fb080b91d994a15003dbd626fadc439/training/README.rst#L116-L126)
also explain that the base merges earlier lists and cannot be reconstructed
from the publicly available sources alone. Rebuilding from the shipped
dictionary preserves this uncertainty.

## Conditions to check before public reuse

Apply each condition only where the relevant rights or license terms
actually cover the reused material. The following source notices have
different scopes.

- **Polish inputs.** [PL_License.txt](https://github.com/adbar/simplemma/blob/22a19bd457e332fd9b109ebf30ffdbb867d999ad/licenses/PL_License.txt)
  has separate two-condition notices for Polimorf and SGJP dated 2020-05-03.
  Both allow modified and unmodified redistribution. Retain the copyright
  lines, conditions and warranty disclaimer for each in source form.
  Reproduce them in documentation or accompanying materials for binary
  distribution. Carry both complete notices alongside a covered table.
  These grants do not cover every other source in the Polish dictionary.
- **Lemma lists.** [Měchura's project](https://github.com/michmech/lemmatization-lists/tree/943c9d5f04ed714d9a76970fdb00437e94bb9afb)
  declares ODbL and names both languages. Its checked tree contains
  [the Czech list](https://github.com/michmech/lemmatization-lists/blob/943c9d5f04ed714d9a76970fdb00437e94bb9afb/lemmatization-cs.txt)
  but lacks the advertised Polish file. Comparing its 36,400 distinct
  Czech pairs by the TSV method above, stripping the UTF-8 BOM, yields
  2,647 exact matches with S1. This cannot identify the release's source.
  [ODbL 1.0 §§1, 2.4 and 4](https://opendatacommons.org/licenses/odbl/1-0/)
  distinguish database rights from rights in individual contents. For a
  covered derivative database, keep notices and the license or URI with
  the data and documentation, use ODbL or an allowed alternative and offer
  recipients the complete machine-readable derivative or sufficient changes
  and additional contents to reconstruct it, free online. Avoid further
  restrictions or supply an unrestricted parallel copy. A public produced
  work needs a visible source and license notice. Publishing a work made from
  a derivative database can also trigger §§4.4(c) and 4.6. Treat a reusable
  JSON lookup as a potential database even when served compressed.
- **Creative Commons.** For covered material retain supplied credits,
  copyright, license and disclaimer notices and source links. Identify
  modifications and keep earlier modification notices. Link the applicable
  license and avoid added restrictions. [BY](https://creativecommons.org/licenses/by/4.0/legalcode.en)
  requires attribution. [BY-SA](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en)
  requires an allowed share-alike license for shared adaptations.
  [BY-NC-SA](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en)
  also limits licensed use to non-commercial purposes. A free website
  alone does not settle that test. Section 4 covers qualifying database
  rights and substantial reuse. Check the actual Wiktionary edition and
  revision behind any Kaikki extracts. For example, [English Wiktionary](https://en.wiktionary.org/wiki/Wiktionary:Copyrights)
  describes CC BY-SA and GFDL terms. [Wikidata lexeme data](https://www.wikidata.org/wiki/Wikidata:Licensing)
  uses CC0, which cannot clear other layers.
- **GPL.** If the table conveys a covered modification of Polish LFG,
  [GPLv3 §§1–6](https://opensource.org/license/gpl-3-0) require preserving
  notices, supplying the license, marking changes and dates, licensing the
  covered modified work accordingly and providing corresponding source
  when distributing non-source forms. A match on a linguistic fact alone
  does not establish such a modification. Verify any other upstream inputs
  listed in the [release credits](https://pypi.org/project/simplemma/2.0.0/#credits-and-licenses)
  against the actual source versions before assigning terms.

## Release decision

Under [Poland's Database Protection Act, arts. 2, 6–7](https://eli.gov.pl/api/acts/DU/2024/1769/text.html)
and [Directive 96/9/EC, arts. 3, 7–8](https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX%3A31996L0009),
consider protection of selection or arrangement separately from substantial
investment and extraction. A lawful user can reuse insubstantial parts of
a publicly available database within statutory limits. Check both quality
and quantity for each original database, normal exploitation, legitimate
interests and cumulative effects of repeated extraction. Neither gzip size
nor the fraction of a merged wheel establishes an exemption. Keep the
statutory analysis separate from contractual terms and individual rights.

For a public pilot, obtain a source manifest and authority for the intended
reuse, or rebuild each table from independently documented inputs.
Verify compatibility for the actual combined artifact before choosing
a license. Stacking notices does not resolve incompatible restrictions.
Separate the language assets from the worker and search index, publish
the required notices and data access with each asset, and repeat S0/S1
on any changed input. If provenance remains unresolved, keep these tables
offline and evaluate a rule-based alternative or an independently curated
vocabulary.
