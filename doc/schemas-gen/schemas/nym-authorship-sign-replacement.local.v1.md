# Nym-authorship-sign-replacement.local.v1

Source schema: [`doc/schemas/nym-authorship-sign-replacement.local.v1.schema.json`](../../schemas/nym-authorship-sign-replacement.local.v1.schema.json)

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | string |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`certification/id`](#field-certification-id) | `yes` | string |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | string |  |
| [`preview/digest`](#field-preview-digest) | `yes` | string |  |
| [`predecessor/operation-id`](#field-predecessor-operation-id) | `yes` | string |  |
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

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: string

<a id="field-preview-digest"></a>
## `preview/digest`

- Required: `yes`
- Shape: string

<a id="field-predecessor-operation-id"></a>
## `predecessor/operation-id`

- Required: `yes`
- Shape: string
