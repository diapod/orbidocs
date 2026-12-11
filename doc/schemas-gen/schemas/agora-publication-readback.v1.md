# Agora-publication-readback.v1

Source schema: [`doc/schemas/agora-publication-readback.v1.schema.json`](../../schemas/agora-publication-readback.v1.schema.json)

A receiving relay's signed observation for one challenged publication submission.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`statement`](#field-statement) | `yes` | object |  |
| [`signature`](#field-signature) | `yes` | string |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`publication-scope`](#def-publication-scope) | object |  |
## Field Semantics

<a id="field-statement"></a>
## `statement`

- Required: `yes`
- Shape: object

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string

## Definition Semantics

<a id="def-publication-scope"></a>
## `$defs.publication-scope`

- Shape: object
