# Whisper-join-proposals-reply.v1

Source schema: [`doc/schemas/whisper-join-proposals-reply.v1.schema.json`](../../schemas/whisper-join-proposals-reply.v1.schema.json)

A response signed by the exact named holder and sealed to the request key. It carries only an operator-facing criterion for a public target and never authorizes its publication.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-join-proposals-reply.v1` |  |
| [`holder/key`](#field-holder-key) | `yes` | string |  |
| [`request/digest`](#field-request-digest) | `yes` | string |  |
| [`observed/at`](#field-observed-at) | `yes` | string |  |
| [`not-after`](#field-not-after) | `yes` | string |  |
| [`state`](#field-state) | `yes` | enum: `proposals`, `none`, `consent-absent`, `no-authorized-route`, `expired` |  |
| [`retry`](#field-retry) | `yes` | enum: `never`, `evidence-change`, `policy-change`, `dependency-recovery`, `at-deadline` |  |
| [`proposals`](#field-proposals) | `no` | array |  |
| [`signature`](#field-signature) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-join-proposals-reply.v1`

<a id="field-holder-key"></a>
## `holder/key`

- Required: `yes`
- Shape: string

<a id="field-request-digest"></a>
## `request/digest`

- Required: `yes`
- Shape: string

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: string

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: string

<a id="field-state"></a>
## `state`

- Required: `yes`
- Shape: enum: `proposals`, `none`, `consent-absent`, `no-authorized-route`, `expired`

<a id="field-retry"></a>
## `retry`

- Required: `yes`
- Shape: enum: `never`, `evidence-change`, `policy-change`, `dependency-recovery`, `at-deadline`

<a id="field-proposals"></a>
## `proposals`

- Required: `no`
- Shape: array

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string
