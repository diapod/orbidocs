# Witness-signing-request.local.v3

Source schema: [`doc/schemas/witness-signing-request.local.v3.schema.json`](../../schemas/witness-signing-request.local.v3.schema.json)

Protected host preparation for one SQLite deferred admission witness decision.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`operation`](#field-operation) | `yes` | const: `prepare-source` |  |
| [`policy`](#field-policy) | `yes` | object |  |
| [`schema`](#field-schema) | `yes` | const: `witness-signing-request.local.v3` |  |
| [`source`](#field-source) | `yes` | object |  |
## Field Semantics

<a id="field-operation"></a>
## `operation`

- Required: `yes`
- Shape: const: `prepare-source`

<a id="field-policy"></a>
## `policy`

- Required: `yes`
- Shape: object

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `witness-signing-request.local.v3`

<a id="field-source"></a>
## `source`

- Required: `yes`
- Shape: object
