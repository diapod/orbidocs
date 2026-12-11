# Nym-authorship-sign-retraction-reissue.local.v1

Source schema: [`doc/schemas/nym-authorship-sign-retraction-reissue.local.v1.schema.json`](../../schemas/nym-authorship-sign-retraction-reissue.local.v1.schema.json)

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/profile~1digest` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/operation~1id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/certification~1id` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/local-passphrase` |  |
| [`preview/digest`](#field-preview-digest) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/preview~1digest` |  |
| [`predecessor/operation-id`](#field-predecessor-operation-id) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/predecessor~1operation-id` |  |
| [`predecessor/certification-id`](#field-predecessor-certification-id) | `yes` | ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/certification~1id` |  |
## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/profile~1digest`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/operation~1id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/certification~1id`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/local-passphrase`

<a id="field-preview-digest"></a>
## `preview/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/preview~1digest`

<a id="field-predecessor-operation-id"></a>
## `predecessor/operation-id`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/predecessor~1operation-id`

<a id="field-predecessor-certification-id"></a>
## `predecessor/certification-id`

- Required: `yes`
- Shape: ref: `nym-authorship-sign-replacement.local.v1.schema.json#/properties/certification~1id`
