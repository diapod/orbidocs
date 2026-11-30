# Whisper-join-proposals-request.v1

Source schema: [`doc/schemas/whisper-join-proposals-request.v1.schema.json`](../../schemas/whisper-join-proposals-request.v1.schema.json)

An author continuity key authenticates a deliberate read by the named holder through one exact PEX exchange and response key.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-join-proposals-request.v1` |  |
| [`case/anchor`](#field-case-anchor) | `yes` | string |  |
| [`holder/key`](#field-holder-key) | `yes` | string |  |
| [`request/id`](#field-request-id) | `yes` | string |  |
| [`exchange`](#field-exchange) | `yes` | string |  |
| [`issued/at`](#field-issued-at) | `yes` | string |  |
| [`not-after`](#field-not-after) | `yes` | string |  |
| [`response/key-digest`](#field-response-key-digest) | `yes` | string |  |
| [`signature`](#field-signature) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-join-proposals-request.v1`

<a id="field-case-anchor"></a>
## `case/anchor`

- Required: `yes`
- Shape: string

<a id="field-holder-key"></a>
## `holder/key`

- Required: `yes`
- Shape: string

<a id="field-request-id"></a>
## `request/id`

- Required: `yes`
- Shape: string

<a id="field-exchange"></a>
## `exchange`

- Required: `yes`
- Shape: string

<a id="field-issued-at"></a>
## `issued/at`

- Required: `yes`
- Shape: string

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: string

<a id="field-response-key-digest"></a>
## `response/key-digest`

- Required: `yes`
- Shape: string

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string
