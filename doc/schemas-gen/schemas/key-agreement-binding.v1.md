# Key Agreement Binding

Source schema: [`doc/schemas/key-agreement-binding.v1.schema.json`](../../schemas/key-agreement-binding.v1.schema.json)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `key-agreement-binding.v1` |  |
| [`subject`](#field-subject) | `yes` | string |  |
| [`purpose`](#field-purpose) | `yes` | string |  |
| [`generation`](#field-generation) | `yes` | integer |  |
| [`key/id`](#field-key-id) | `yes` | string |  |
| [`key/descriptor`](#field-key-descriptor) | `yes` | ref: `key-descriptor.v1.schema.json` |  |
| [`not-before`](#field-not-before) | `yes` | string |  |
| [`not-after`](#field-not-after) | `yes` | string |  |
| [`supersedes`](#field-supersedes) | `no` | string |  |
| [`proof`](#field-proof) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `key-agreement-binding.v1`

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

<a id="field-key-descriptor"></a>
## `key/descriptor`

- Required: `yes`
- Shape: ref: `key-descriptor.v1.schema.json`

<a id="field-not-before"></a>
## `not-before`

- Required: `yes`
- Shape: string

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: string

<a id="field-supersedes"></a>
## `supersedes`

- Required: `no`
- Shape: string

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object
