# Nym-authorship-publication-reissue-eligibility.local.v1

Source schema: [`doc/schemas/nym-authorship-publication-reissue-eligibility.local.v1.schema.json`](../../schemas/nym-authorship-publication-reissue-eligibility.local.v1.schema.json)

Local eligibility snapshot for starting an explicitly reviewed replacement publication.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-publication-reissue-eligibility.local.v1` |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`record/id`](#field-record-id) | `yes` | string |  |
| [`reissue/state`](#field-reissue-state) | `yes` | enum: `blocked`, `eligible-for-review` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-publication-reissue-eligibility.local.v1`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: string

<a id="field-reissue-state"></a>
## `reissue/state`

- Required: `yes`
- Shape: enum: `blocked`, `eligible-for-review`
