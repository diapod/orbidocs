# Whisper-grouping-preview-result.local.v1

Source schema: [`doc/schemas/whisper-grouping-preview-result.local.v1.schema.json`](../../schemas/whisper-grouping-preview-result.local.v1.schema.json)

Private operator preview derived from the admitted epoch vocabulary. Does not grant authoring authority.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-grouping-preview-result.local.v1` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest` |  |
| [`context/digest`](#field-context-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest` |  |
| [`epoch`](#field-epoch) | `yes` | integer |  |
| [`topic/class`](#field-topic-class) | `yes` | string |  |
| [`topic/key`](#field-topic-key) | `yes` | string |  |
| [`signal/similarity-key`](#field-signal-similarity-key) | `yes` | string |  |
| [`grouping`](#field-grouping) | `yes` | ref: `whisper-embargo-original.v2.schema.json#/properties/grouping` |  |
| [`display`](#field-display) | `yes` | object |  |
| [`warnings`](#field-warnings) | `yes` | array |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-grouping-preview-result.local.v1`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest`

<a id="field-context-digest"></a>
## `context/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest`

<a id="field-epoch"></a>
## `epoch`

- Required: `yes`
- Shape: integer

<a id="field-topic-class"></a>
## `topic/class`

- Required: `yes`
- Shape: string

<a id="field-topic-key"></a>
## `topic/key`

- Required: `yes`
- Shape: string

<a id="field-signal-similarity-key"></a>
## `signal/similarity-key`

- Required: `yes`
- Shape: string

<a id="field-grouping"></a>
## `grouping`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v2.schema.json#/properties/grouping`

<a id="field-display"></a>
## `display`

- Required: `yes`
- Shape: object

<a id="field-warnings"></a>
## `warnings`

- Required: `yes`
- Shape: array
