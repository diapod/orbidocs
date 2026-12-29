# Memarium-personal-record.v1

Source schema: [`doc/schemas/memarium-personal-record.v1.schema.json`](../../schemas/memarium-personal-record.v1.schema.json)

Neutral private record. The owner stamps recorded/at, checks UTF-8 and decoded byte limits, and verifies all content sizes and digests before capture.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-personal-record.v1` |  |
| [`record/kind`](#field-record-kind) | `yes` | string |  |
| [`recorded/at`](#field-recorded-at) | `yes` | string |  |
| [`event/at`](#field-event-at) | `yes` | string |  |
| [`provenance/class`](#field-provenance-class) | `yes` | enum: `first-person-report`, `observed-source` |  |
| [`classification`](#field-classification) | `yes` | const: `personal` |  |
| [`counterparty`](#field-counterparty) | `no` | string |  |
| [`subject/title`](#field-subject-title) | `no` | string |  |
| [`note`](#field-note) | `no` | string |  |
| [`attachments`](#field-attachments) | `yes` | array |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`attachment`](#def-attachment) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-personal-record.v1`

<a id="field-record-kind"></a>
## `record/kind`

- Required: `yes`
- Shape: string

<a id="field-recorded-at"></a>
## `recorded/at`

- Required: `yes`
- Shape: string

<a id="field-event-at"></a>
## `event/at`

- Required: `yes`
- Shape: string

<a id="field-provenance-class"></a>
## `provenance/class`

- Required: `yes`
- Shape: enum: `first-person-report`, `observed-source`

<a id="field-classification"></a>
## `classification`

- Required: `yes`
- Shape: const: `personal`

<a id="field-counterparty"></a>
## `counterparty`

- Required: `no`
- Shape: string

<a id="field-subject-title"></a>
## `subject/title`

- Required: `no`
- Shape: string

<a id="field-note"></a>
## `note`

- Required: `no`
- Shape: string

<a id="field-attachments"></a>
## `attachments`

- Required: `yes`
- Shape: array

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-attachment"></a>
## `$defs.attachment`

- Shape: object
