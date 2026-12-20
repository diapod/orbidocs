# Memarium-fact-rumor-link.v1

Source schema: [`doc/schemas/memarium-fact-rumor-link.v1.schema.json`](../../schemas/memarium-fact-rumor-link.v1.schema.json)

Sealed personal decision. The owner resolves the actor, record lifecycle, finding and exact public context. A link conveys no authority or authorship.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-fact-rumor-link.v1` |  |
| [`record/ref`](#field-record-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`actor/ref`](#field-actor-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`decision/ref`](#field-decision-ref) | `yes` | ref: `#/$defs/reference` |  |
| [`previous/ref`](#field-previous-ref) | `yes` | unspecified |  |
| [`record/id`](#field-record-id) | `yes` | ref: `#/$defs/digest` |  |
| [`rumor/context`](#field-rumor-context) | `yes` | unspecified |  |
| [`finding/id`](#field-finding-id) | `yes` | string |  |
| [`decision`](#field-decision) | `yes` | unspecified |  |
| [`recorded/at`](#field-recorded-at) | `yes` | ref: `#/$defs/utc` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`reference`](#def-reference) | string |  |
| [`utc`](#def-utc) | string |  |
| [`digest`](#def-digest) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-fact-rumor-link.v1`

<a id="field-record-ref"></a>
## `record/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-actor-ref"></a>
## `actor/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-decision-ref"></a>
## `decision/ref`

- Required: `yes`
- Shape: ref: `#/$defs/reference`

<a id="field-previous-ref"></a>
## `previous/ref`

- Required: `yes`
- Shape: unspecified

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-rumor-context"></a>
## `rumor/context`

- Required: `yes`
- Shape: unspecified

<a id="field-finding-id"></a>
## `finding/id`

- Required: `yes`
- Shape: string

<a id="field-decision"></a>
## `decision`

- Required: `yes`
- Shape: unspecified

<a id="field-recorded-at"></a>
## `recorded/at`

- Required: `yes`
- Shape: ref: `#/$defs/utc`

## Definition Semantics

<a id="def-reference"></a>
## `$defs.reference`

- Shape: string

<a id="def-utc"></a>
## `$defs.utc`

- Shape: string

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string
