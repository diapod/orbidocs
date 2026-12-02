# Whisper-case-publication-registration.local.v1

Source schema: [`doc/schemas/whisper-case-publication-registration.local.v1.schema.json`](../../schemas/whisper-case-publication-registration.local.v1.schema.json)

Prepare private source registration from a retained, confirmed named publication.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/private-case-continuity.md`](../../project/40-proposals/013-whisper-social-signal-exchange/private-case-continuity.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-case-publication-registration.local.v1` |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`continuity/key-digest`](#field-continuity-key-digest) | `yes` | string |  |
| [`audience`](#field-audience) | `yes` | array |  |
| [`source`](#field-source) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-case-publication-registration.local.v1`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

<a id="field-continuity-key-digest"></a>
## `continuity/key-digest`

- Required: `yes`
- Shape: string

<a id="field-audience"></a>
## `audience`

- Required: `yes`
- Shape: array

<a id="field-source"></a>
## `source`

- Required: `yes`
- Shape: object
