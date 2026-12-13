# Memarium-view-result.local.v1

Source schema: [`doc/schemas/memarium-view-result.local.v1.schema.json`](../../schemas/memarium-view-result.local.v1.schema.json)

One private result for the admitted operation. Content is an authorized projection, never a raw storage row.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`reference`](#def-reference) | string |  |
| [`type`](#def-type) | enum: `entry`, `fact` |  |
| [`utc`](#def-utc) | string |  |
| [`space`](#def-space) | enum: `personal`, `community`, `public` |  |
| [`name`](#def-name) | string |  |
| [`summary`](#def-summary) | object |  |
| [`continuation`](#def-continuation) | string |  |
## Field Semantics

## Definition Semantics

<a id="def-reference"></a>
## `$defs.reference`

- Shape: string

<a id="def-type"></a>
## `$defs.type`

- Shape: enum: `entry`, `fact`

<a id="def-utc"></a>
## `$defs.utc`

- Shape: string

<a id="def-space"></a>
## `$defs.space`

- Shape: enum: `personal`, `community`, `public`

<a id="def-name"></a>
## `$defs.name`

- Shape: string

<a id="def-summary"></a>
## `$defs.summary`

- Shape: object

<a id="def-continuation"></a>
## `$defs.continuation`

- Shape: string
