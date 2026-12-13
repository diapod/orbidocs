# Memarium-participant-view.local.v1

Source schema: [`doc/schemas/memarium-participant-view.local.v1.schema.json`](../../schemas/memarium-participant-view.local.v1.schema.json)

Owner-resolved selection for one subject. The revision is immutable and grants no read rights.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-participant-view.local.v1` |  |
| [`view/ref`](#field-view-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`view/revision`](#field-view-revision) | `yes` | integer |  |
| [`participant/ref`](#field-participant-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`select`](#field-select) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`reference`](#def-reference) | string |  |
| [`name`](#def-name) | string |  |
| [`type`](#def-type) | enum: `entry`, `fact` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-participant-view.local.v1`

<a id="field-view-ref"></a>
## `view/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-view-revision"></a>
## `view/revision`

- Required: `yes`
- Shape: integer

<a id="field-participant-ref"></a>
## `participant/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-select"></a>
## `select`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-reference"></a>
## `$defs.reference`

- Shape: string

<a id="def-name"></a>
## `$defs.name`

- Shape: string

<a id="def-type"></a>
## `$defs.type`

- Shape: enum: `entry`, `fact`
