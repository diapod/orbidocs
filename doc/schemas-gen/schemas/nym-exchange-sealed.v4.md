# Nym-exchange-sealed.v4

Source schema: [`doc/schemas/nym-exchange-sealed.v4.schema.json`](../../schemas/nym-exchange-sealed.v4.schema.json)

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | enum: `nym-issuance-request-sealed.v4`, `nym-issuance-decision-sealed.v4` |  |
| [`payload/schema`](#field-payload-schema) | `yes` | enum: `nym-issuance-request.v4`, `nym-issuance-decision.v4` |  |
| [`recipient/key-ref`](#field-recipient-key-ref) | `yes` | string |  |
| [`sender/ephemeral-key`](#field-sender-ephemeral-key) | `yes` | string |  |
| [`nonce`](#field-nonce) | `yes` | string |  |
| [`ciphertext`](#field-ciphertext) | `yes` | string |  |
| [`exchange/handle`](#field-exchange-handle) | `yes` | string | Independent opaque 256-bit transport correlation; never the private signed request digest. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: enum: `nym-issuance-request-sealed.v4`, `nym-issuance-decision-sealed.v4`

<a id="field-payload-schema"></a>
## `payload/schema`

- Required: `yes`
- Shape: enum: `nym-issuance-request.v4`, `nym-issuance-decision.v4`

<a id="field-recipient-key-ref"></a>
## `recipient/key-ref`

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

<a id="field-ciphertext"></a>
## `ciphertext`

- Required: `yes`
- Shape: string

<a id="field-exchange-handle"></a>
## `exchange/handle`

- Required: `yes`
- Shape: string

Independent opaque 256-bit transport correlation; never the private signed request digest.
