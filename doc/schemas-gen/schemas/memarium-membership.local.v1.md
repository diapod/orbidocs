# Memarium-membership.local.v1

Source schema: [`doc/schemas/memarium-membership.local.v1.schema.json`](../../schemas/memarium-membership.local.v1.schema.json)

Owner-only membership assertion or withdrawal. The producer and audience are resolved before append.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-membership.local.v1` |  |
| [`fact/ref`](#field-fact-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`operation/ref`](#field-operation-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`recorded/at`](#field-recorded-at) | `yes` | ref: `#/$defs/utc` |  |
| [`producer/id`](#field-producer-id) | `yes` | ref: `#/$defs/name` |  |
| [`domain/id`](#field-domain-id) | `yes` | ref: `#/$defs/name` |  |
| [`space`](#field-space) | `yes` | ref: `#/$defs/space` |  |
| [`record/kind`](#field-record-kind) | `yes` | ref: `#/$defs/name` |  |
| [`record/type`](#field-record-type) | `yes` | ref: `#/$defs/type` |  |
| [`record/ref`](#field-record-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`binding`](#field-binding) | `yes` | unspecified |  |
| [`effect`](#field-effect) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`reference`](#def-reference) | string |  |
| [`utc`](#def-utc) | string |  |
| [`name`](#def-name) | string |  |
| [`space`](#def-space) | enum: `personal`, `community`, `public` |  |
| [`type`](#def-type) | enum: `entry`, `fact` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-membership.local.v1`

<a id="field-fact-ref"></a>
## `fact/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-operation-ref"></a>
## `operation/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-recorded-at"></a>
## `recorded/at`

- Required: `yes`
- Shape: ref: `#/$defs/utc`

<a id="field-producer-id"></a>
## `producer/id`

- Required: `yes`
- Shape: ref: `#/$defs/name`

<a id="field-domain-id"></a>
## `domain/id`

- Required: `yes`
- Shape: ref: `#/$defs/name`

<a id="field-space"></a>
## `space`

- Required: `yes`
- Shape: ref: `#/$defs/space`

<a id="field-record-kind"></a>
## `record/kind`

- Required: `yes`
- Shape: ref: `#/$defs/name`

<a id="field-record-type"></a>
## `record/type`

- Required: `yes`
- Shape: ref: `#/$defs/type`

<a id="field-record-ref"></a>
## `record/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-binding"></a>
## `binding`

- Required: `yes`
- Shape: unspecified

<a id="field-effect"></a>
## `effect`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-reference"></a>
## `$defs.reference`

- Shape: string

<a id="def-utc"></a>
## `$defs.utc`

- Shape: string

<a id="def-name"></a>
## `$defs.name`

- Shape: string

<a id="def-space"></a>
## `$defs.space`

- Shape: enum: `personal`, `community`, `public`

<a id="def-type"></a>
## `$defs.type`

- Shape: enum: `entry`, `fact`
