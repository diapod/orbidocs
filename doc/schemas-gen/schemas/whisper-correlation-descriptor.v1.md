# Whisper Correlation Descriptor

Source schema: [`doc/schemas/whisper-correlation-descriptor.v1.schema.json`](../../schemas/whisper-correlation-descriptor.v1.schema.json)

Private grouping criterion. Semantic admission checks canonical field order, exact field ids and normalization against the frozen rule.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md`](../../project/40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-correlation-descriptor.v1` |  |
| [`rule`](#field-rule) | `yes` | object |  |
| [`fields`](#field-fields) | `yes` | array |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-correlation-descriptor.v1`

<a id="field-rule"></a>
## `rule`

- Required: `yes`
- Shape: object

<a id="field-fields"></a>
## `fields`

- Required: `yes`
- Shape: array
