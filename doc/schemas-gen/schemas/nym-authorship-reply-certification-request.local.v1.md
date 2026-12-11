# Nym-authorship-reply-certification-request.local.v1

Source schema: [`doc/schemas/nym-authorship-reply-certification-request.local.v1.schema.json`](../../schemas/nym-authorship-reply-certification-request.local.v1.schema.json)

An operator-local lookup for a locally admitted public Whisper statement. This command can open an existing Vault session and cannot prepare, sign or publish a signal.

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`record/id`](#field-record-id) | `yes` | string |  |
| [`profile/digest`](#field-profile-digest) | `yes` | string |  |
| [`context/digest`](#field-context-digest) | `yes` | string |  |
| [`topic/key`](#field-topic-key) | `yes` | string |  |
| [`disclosure/scope`](#field-disclosure-scope) | `yes` | enum: `federation-scoped`, `cross-federation`, `public-aggregate-only` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | string |  |
## Field Semantics

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: string

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: string

<a id="field-context-digest"></a>
## `context/digest`

- Required: `yes`
- Shape: string

<a id="field-topic-key"></a>
## `topic/key`

- Required: `yes`
- Shape: string

<a id="field-disclosure-scope"></a>
## `disclosure/scope`

- Required: `yes`
- Shape: enum: `federation-scoped`, `cross-federation`, `public-aggregate-only`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: string
