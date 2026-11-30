# Agora-publication-read-challenge.v1

Source schema: [`doc/schemas/agora-publication-read-challenge.v1.schema.json`](../../schemas/agora-publication-read-challenge.v1.schema.json)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-publication-read-challenge.v1` |  |
| [`read/method`](#field-read-method) | `yes` | const: `GET` |  |
| [`submission/digest`](#field-submission-digest) | `yes` | string |  |
| [`challenge/nonce`](#field-challenge-nonce) | `yes` | string |  |
| [`challenge/not-after`](#field-challenge-not-after) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-publication-read-challenge.v1`

<a id="field-read-method"></a>
## `read/method`

- Required: `yes`
- Shape: const: `GET`

<a id="field-submission-digest"></a>
## `submission/digest`

- Required: `yes`
- Shape: string

<a id="field-challenge-nonce"></a>
## `challenge/nonce`

- Required: `yes`
- Shape: string

<a id="field-challenge-not-after"></a>
## `challenge/not-after`

- Required: `yes`
- Shape: string
