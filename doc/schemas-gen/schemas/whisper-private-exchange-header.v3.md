# Whisper-private-exchange-header.v3

Source schema: [`doc/schemas/whisper-private-exchange-header.v3.schema.json`](../../schemas/whisper-private-exchange-header.v3.schema.json)

Authenticated private framing for a join-proposals query and its named holder reply.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-private-exchange-header.v3` |  |
| [`family`](#field-family) | `yes` | enum: `join-proposals-request`, `join-proposals-reply` |  |
| [`exchange/handle`](#field-exchange-handle) | `yes` | string |  |
| [`recipient/key-digest`](#field-recipient-key-digest) | `yes` | string |  |
| [`sender/ephemeral-key`](#field-sender-ephemeral-key) | `yes` | string |  |
| [`nonce`](#field-nonce) | `yes` | string |  |
| [`issued/at`](#field-issued-at) | `yes` | string |  |
| [`expires/at`](#field-expires-at) | `yes` | string |  |
| [`plaintext/size`](#field-plaintext-size) | `yes` | integer |  |
| [`response/public-key`](#field-response-public-key) | `no` | string |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "family": {
      "const": "join-proposals-request"
    }
  }
}
```

Then:

```json
{
  "required": [
    "response/public-key"
  ]
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-private-exchange-header.v3`

<a id="field-family"></a>
## `family`

- Required: `yes`
- Shape: enum: `join-proposals-request`, `join-proposals-reply`

<a id="field-exchange-handle"></a>
## `exchange/handle`

- Required: `yes`
- Shape: string

<a id="field-recipient-key-digest"></a>
## `recipient/key-digest`

- Required: `yes`
- Shape: string

<a id="field-sender-ephemeral-key"></a>
## `sender/ephemeral-key`

- Required: `yes`
- Shape: string

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

<a id="field-issued-at"></a>
## `issued/at`

- Required: `yes`
- Shape: string

<a id="field-expires-at"></a>
## `expires/at`

- Required: `yes`
- Shape: string

<a id="field-plaintext-size"></a>
## `plaintext/size`

- Required: `yes`
- Shape: integer

<a id="field-response-public-key"></a>
## `response/public-key`

- Required: `no`
- Shape: string
