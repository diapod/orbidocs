# Whisper-related-target-refusal.local.v1

Source schema: [`doc/schemas/whisper-related-target-refusal.local.v1.schema.json`](../../schemas/whisper-related-target-refusal.local.v1.schema.json)

Coarse operator refusal without the target identifier or private diagnostic.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-related-target-refusal.local.v1` |  |
| [`field`](#field-field) | `yes` | const: `target/ids` |  |
| [`reason`](#field-reason) | `yes` | enum: `relation-target-list-invalid`, `relation-target-unresolved`, `relation-target-scope-mismatch` |  |
| [`retry`](#field-retry) | `yes` | enum: `never`, `evidence-change` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-related-target-refusal.local.v1`

<a id="field-field"></a>
## `field`

- Required: `yes`
- Shape: const: `target/ids`

<a id="field-reason"></a>
## `reason`

- Required: `yes`
- Shape: enum: `relation-target-list-invalid`, `relation-target-unresolved`, `relation-target-scope-mismatch`

<a id="field-retry"></a>
## `retry`

- Required: `yes`
- Shape: enum: `never`, `evidence-change`
