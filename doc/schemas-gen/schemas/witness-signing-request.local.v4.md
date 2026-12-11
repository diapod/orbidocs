# Witness-signing-request.local.v4

Source schema: [`doc/schemas/witness-signing-request.local.v4.schema.json`](../../schemas/witness-signing-request.local.v4.schema.json)

Protected host preparation for a projection of one committed v6 admission.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`operation`](#field-operation) | `yes` | const: `prepare-projection` |  |
| [`policy`](#field-policy) | `yes` | ref: `witness-signing-request.local.v3.schema.json#/properties/policy` |  |
| [`schema`](#field-schema) | `yes` | const: `witness-signing-request.local.v4` |  |
| [`projection`](#field-projection) | `yes` | object |  |
## Field Semantics

<a id="field-operation"></a>
## `operation`

- Required: `yes`
- Shape: const: `prepare-projection`

<a id="field-policy"></a>
## `policy`

- Required: `yes`
- Shape: ref: `witness-signing-request.local.v3.schema.json#/properties/policy`

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `witness-signing-request.local.v4`

<a id="field-projection"></a>
## `projection`

- Required: `yes`
- Shape: object
