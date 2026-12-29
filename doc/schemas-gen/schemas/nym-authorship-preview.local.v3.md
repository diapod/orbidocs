# Nym-authorship-preview.local.v3

Source schema: [`doc/schemas/nym-authorship-preview.local.v3.schema.json`](../../schemas/nym-authorship-preview.local.v3.schema.json)

Local explicit authorship preview with private grouping consent under the existing certification and vocabulary pin.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/profile~1digest` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/operation~1id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/certification~1id` |  |
| [`work/label`](#field-work-label) | `no` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/local-passphrase` |  |
| [`content`](#field-content) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/content` |  |
| [`case`](#field-case) | `yes` | object |  |
## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/profile~1digest`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/operation~1id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/certification~1id`

<a id="field-work-label"></a>
## `work/label`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/local-passphrase`

<a id="field-content"></a>
## `content`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/content`

<a id="field-case"></a>
## `case`

- Required: `yes`
- Shape: object
