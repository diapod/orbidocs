# Whisper-held-custody-withdrawal.v1

Source schema: [`doc/schemas/whisper-held-custody-withdrawal.v1.schema.json`](../../schemas/whisper-held-custody-withdrawal.v1.schema.json)

Private authority statement that withdrawal is durable and the named release had no committed slot.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md`](../../project/40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-held-custody-withdrawal.v1` |  |
| [`case/anchor`](#field-case-anchor) | `yes` | ref: `#/$defs/digest` |  |
| [`case/authority`](#field-case-authority) | `yes` | ref: `#/$defs/node` |  |
| [`case/not-after`](#field-case-not-after) | `yes` | string |  |
| [`release/id`](#field-release-id) | `yes` | ref: `#/$defs/digest` |  |
| [`manifest/digest`](#field-manifest-digest) | `yes` | ref: `#/$defs/digest` |  |
| [`recipient/node`](#field-recipient-node) | `yes` | ref: `#/$defs/node` |  |
| [`signature`](#field-signature) | `yes` | string |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`node`](#def-node) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-held-custody-withdrawal.v1`

<a id="field-case-anchor"></a>
## `case/anchor`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-case-authority"></a>
## `case/authority`

- Required: `yes`
- Shape: ref: `#/$defs/node`

<a id="field-case-not-after"></a>
## `case/not-after`

- Required: `yes`
- Shape: string

<a id="field-release-id"></a>
## `release/id`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-manifest-digest"></a>
## `manifest/digest`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-recipient-node"></a>
## `recipient/node`

- Required: `yes`
- Shape: ref: `#/$defs/node`

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-node"></a>
## `$defs.node`

- Shape: string
