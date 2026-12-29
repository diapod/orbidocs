# Memarium-personal-forget-command.local.v1

Source schema: [`doc/schemas/memarium-personal-forget-command.local.v1.schema.json`](../../schemas/memarium-personal-forget-command.local.v1.schema.json)

Withdraw one manually captured Personal lifecycle in the active participant partition. Repeat the same reference to finish interrupted link removal.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-personal-forget-command.local.v1` |  |
| [`record/ref`](#field-record-ref) | `yes` | string |  |
| [`action`](#field-action) | `yes` | const: `forget` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-personal-forget-command.local.v1`

<a id="field-record-ref"></a>
## `record/ref`

- Required: `yes`
- Shape: string

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `forget`
