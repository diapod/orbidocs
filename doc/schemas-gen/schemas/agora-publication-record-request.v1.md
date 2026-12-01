# Agora-publication-record-request.v1

Source schema: [`doc/schemas/agora-publication-record-request.v1.schema.json`](../../schemas/agora-publication-record-request.v1.schema.json)

Exact ordinary Agora author bytes with a signed SQLite destination binding.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-publication-record-request.v1` |  |
| [`submission`](#field-submission) | `yes` | ref: `agora-publication-submission.v1.schema.json` |  |
| [`author/bytes`](#field-author-bytes) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-publication-record-request.v1`

<a id="field-submission"></a>
## `submission`

- Required: `yes`
- Shape: ref: `agora-publication-submission.v1.schema.json`

<a id="field-author-bytes"></a>
## `author/bytes`

- Required: `yes`
- Shape: string
