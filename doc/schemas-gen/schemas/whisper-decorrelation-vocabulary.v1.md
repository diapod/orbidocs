# Whisper Decorrelation Vocabulary

Source schema: [`doc/schemas/whisper-decorrelation-vocabulary.v1.schema.json`](../../schemas/whisper-decorrelation-vocabulary.v1.schema.json)

Factory or resolved node-local vocabulary. Semantic admission verifies term keys, parents, rule definitions and golden vectors.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange.md`](../../project/40-proposals/013-whisper-social-signal-exchange.md)
- [`doc/project/40-proposals/091-file-backed-configuration-and-explainable-composition.md`](../../project/40-proposals/091-file-backed-configuration-and-explainable-composition.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-decorrelation-vocabulary.v1` |  |
| [`vocabulary/version`](#field-vocabulary-version) | `yes` | integer |  |
| [`terms`](#field-terms) | `yes` | array |  |
| [`rules`](#field-rules) | `yes` | array |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`term`](#def-term) | object |  |
| [`rule`](#def-rule) | object |  |
| [`field`](#def-field) | object |  |
| [`field-value`](#def-field-value) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-decorrelation-vocabulary.v1`

<a id="field-vocabulary-version"></a>
## `vocabulary/version`

- Required: `yes`
- Shape: integer

<a id="field-terms"></a>
## `terms`

- Required: `yes`
- Shape: array

<a id="field-rules"></a>
## `rules`

- Required: `yes`
- Shape: array

## Definition Semantics

<a id="def-term"></a>
## `$defs.term`

- Shape: object

<a id="def-rule"></a>
## `$defs.rule`

- Shape: object

<a id="def-field"></a>
## `$defs.field`

- Shape: object

<a id="def-field-value"></a>
## `$defs.field-value`

- Shape: object
