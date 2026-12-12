# Nym-authorship-preview.local.v1

Source schema: [`doc/schemas/nym-authorship-preview.local.v1.schema.json`](../../schemas/nym-authorship-preview.local.v1.schema.json)

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | string |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`certification/id`](#field-certification-id) | `yes` | string |  |
| [`work/label`](#field-work-label) | `no` | string | Optional user label for this operator's private retained work. Sealed at the first checkpoint only. Never enters the signed document. |
| [`local-passphrase`](#field-local-passphrase) | `no` | string |  |
| [`content`](#field-content) | `yes` | ref: `whisper-signal-draft.local.v1.schema.json` |  |
| [`case`](#field-case) | `no` | object |  |
## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: string

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: string

<a id="field-work-label"></a>
## `work/label`

- Required: `no`
- Shape: string

Optional user label for this operator's private retained work. Sealed at the first checkpoint only. Never enters the signed document.

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: string

<a id="field-content"></a>
## `content`

- Required: `yes`
- Shape: ref: `whisper-signal-draft.local.v1.schema.json`

<a id="field-case"></a>
## `case`

- Required: `no`
- Shape: object
