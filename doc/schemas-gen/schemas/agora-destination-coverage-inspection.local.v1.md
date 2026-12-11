# Agora-destination-coverage-inspection.local.v1

Source schema: [`doc/schemas/agora-destination-coverage-inspection.local.v1.schema.json`](../../schemas/agora-destination-coverage-inspection.local.v1.schema.json)

Local observation of a stopped SQLite relay. The revision identifies the exact inspector executable by SHA-256. The report grants no recovery authority.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-destination-coverage-inspection.local.v1` |  |
| [`revision`](#field-revision) | `yes` | ref: `#/$defs/digest` |  |
| [`scope`](#field-scope) | `yes` | ref: `#/$defs/digest` |  |
| [`observation`](#field-observation) | `yes` | enum: `committed-matched`, `pending-matched`, `ambiguous-pending`, `coverage-unavailable` |  |
| [`sql`](#field-sql) | `yes` | ref: `#/$defs/nullableHead` |  |
| [`fence`](#field-fence) | `yes` | object |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`nullableHead`](#def-nullablehead) | unspecified |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-destination-coverage-inspection.local.v1`

<a id="field-revision"></a>
## `revision`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-scope"></a>
## `scope`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-observation"></a>
## `observation`

- Required: `yes`
- Shape: enum: `committed-matched`, `pending-matched`, `ambiguous-pending`, `coverage-unavailable`

<a id="field-sql"></a>
## `sql`

- Required: `yes`
- Shape: ref: `#/$defs/nullableHead`

<a id="field-fence"></a>
## `fence`

- Required: `yes`
- Shape: object

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-nullablehead"></a>
## `$defs.nullableHead`

- Shape: unspecified
