# Nym-authorship-reply-certification-result.local.v1

Source schema: [`doc/schemas/nym-authorship-reply-certification-result.local.v1.schema.json`](../../schemas/nym-authorship-reply-certification-result.local.v1.schema.json)

The unique local certification reference, when found by scope and certificate validity. Ordinary authorship independently verifies current authority.

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-reply-certification-result.local.v1` |  |
| [`record/id`](#field-record-id) | `yes` | string |  |
| [`profile/digest`](#field-profile-digest) | `yes` | string |  |
| [`context/digest`](#field-context-digest) | `yes` | string |  |
| [`topic/key`](#field-topic-key) | `yes` | string |  |
| [`disclosure/scope`](#field-disclosure-scope) | `yes` | enum: `federation-scoped`, `cross-federation`, `public-aggregate-only` |  |
| [`match`](#field-match) | `yes` | enum: `none`, `unique`, `multiple` |  |
| [`certification/id`](#field-certification-id) | `yes` | string \| null |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-reply-certification-result.local.v1`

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

<a id="field-match"></a>
## `match`

- Required: `yes`
- Shape: enum: `none`, `unique`, `multiple`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: string | null
