# Memarium-personal-forget-result.local.v1

Source schema: [`doc/schemas/memarium-personal-forget-result.local.v1.schema.json`](../../schemas/memarium-personal-forget-result.local.v1.schema.json)

The source membership was withdrawn and the active link checkpoint no longer contains decisions for that lifecycle. No erasure claim for append-only history or backups.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-personal-forget-result.local.v1` |  |
| [`record/ref`](#field-record-ref) | `yes` | string |  |
| [`result`](#field-result) | `yes` | const: `forgotten` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-personal-forget-result.local.v1`

<a id="field-record-ref"></a>
## `record/ref`

- Required: `yes`
- Shape: string

<a id="field-result"></a>
## `result`

- Required: `yes`
- Shape: const: `forgotten`
