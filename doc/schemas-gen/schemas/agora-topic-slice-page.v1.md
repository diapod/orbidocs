# Agora-topic-slice-page.v1

Source schema: [`doc/schemas/agora-topic-slice-page.v1.schema.json`](../../schemas/agora-topic-slice-page.v1.schema.json)

One topic per page. Each record is the unpadded base64url of exact bytes. Index entries bind the same ordered bytes by digest. Positions are public, zero-based and end-exclusive.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-topic-slice-page.v1` |  |
| [`index`](#field-index) | `yes` | object |  |
| [`records`](#field-records) | `yes` | array |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-topic-slice-page.v1`

<a id="field-index"></a>
## `index`

- Required: `yes`
- Shape: object

<a id="field-records"></a>
## `records`

- Required: `yes`
- Shape: array
