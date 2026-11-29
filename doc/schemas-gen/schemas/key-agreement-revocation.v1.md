# Key Agreement Revocation

Source schema: [`doc/schemas/key-agreement-revocation.v1.schema.json`](../../schemas/key-agreement-revocation.v1.schema.json)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `key-agreement-revocation.v1` |  |
| [`subject`](#field-subject) | `yes` | string |  |
| [`purpose`](#field-purpose) | `yes` | string |  |
| [`generation`](#field-generation) | `yes` | integer |  |
| [`key/id`](#field-key-id) | `yes` | string |  |
| [`suite`](#field-suite) | `yes` | string |  |
| [`effective-at`](#field-effective-at) | `yes` | string |  |
| [`proof`](#field-proof) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `key-agreement-revocation.v1`

<a id="field-subject"></a>
## `subject`

- Required: `yes`
- Shape: string

<a id="field-purpose"></a>
## `purpose`

- Required: `yes`
- Shape: string

<a id="field-generation"></a>
## `generation`

- Required: `yes`
- Shape: integer

<a id="field-key-id"></a>
## `key/id`

- Required: `yes`
- Shape: string

<a id="field-suite"></a>
## `suite`

- Required: `yes`
- Shape: string

<a id="field-effective-at"></a>
## `effective-at`

- Required: `yes`
- Shape: string

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object
