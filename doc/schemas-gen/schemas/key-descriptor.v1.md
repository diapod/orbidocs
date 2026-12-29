# Orbiplex Key Descriptor Candidate

Source schema: [`doc/schemas/key-descriptor.v1.schema.json`](../../schemas/key-descriptor.v1.schema.json)

Structural ingress contract. Registry admission, canonical base64url, component validation, and purpose checking apply after the descriptor CID matches.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`suite`](#field-suite) | `yes` | string |  |
| [`public-key`](#field-public-key) | `yes` | string |  |
## Field Semantics

<a id="field-suite"></a>
## `suite`

- Required: `yes`
- Shape: string

<a id="field-public-key"></a>
## `public-key`

- Required: `yes`
- Shape: string
