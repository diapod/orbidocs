# Whisper-candidate-review.local.v1

Source schema: [`doc/schemas/whisper-candidate-review.local.v1.schema.json`](../../schemas/whisper-candidate-review.local.v1.schema.json)

Private P013 candidate basis before certification. Its digest covers every field except review/digest in the candidate review domain.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange.md`](../../project/40-proposals/013-whisper-social-signal-exchange.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-candidate-review.local.v1` |  |
| [`subject/ref`](#field-subject-ref) | `yes` | string |  |
| [`draft/ref`](#field-draft-ref) | `yes` | string |  |
| [`draft/revision`](#field-draft-revision) | `yes` | integer |  |
| [`candidate/digest`](#field-candidate-digest) | `yes` | string |  |
| [`provenance/digest`](#field-provenance-digest) | `yes` | string |  |
| [`audience/digest`](#field-audience-digest) | `yes` | string |  |
| [`conditions/digest`](#field-conditions-digest) | `yes` | string |  |
| [`disclosure/scope`](#field-disclosure-scope) | `yes` | enum: `federation-scoped`, `cross-federation`, `public-aggregate-only` |  |
| [`review/until`](#field-review-until) | `yes` | string |  |
| [`review/digest`](#field-review-digest) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-candidate-review.local.v1`

<a id="field-subject-ref"></a>
## `subject/ref`

- Required: `yes`
- Shape: string

<a id="field-draft-ref"></a>
## `draft/ref`

- Required: `yes`
- Shape: string

<a id="field-draft-revision"></a>
## `draft/revision`

- Required: `yes`
- Shape: integer

<a id="field-candidate-digest"></a>
## `candidate/digest`

- Required: `yes`
- Shape: string

<a id="field-provenance-digest"></a>
## `provenance/digest`

- Required: `yes`
- Shape: string

<a id="field-audience-digest"></a>
## `audience/digest`

- Required: `yes`
- Shape: string

<a id="field-conditions-digest"></a>
## `conditions/digest`

- Required: `yes`
- Shape: string

<a id="field-disclosure-scope"></a>
## `disclosure/scope`

- Required: `yes`
- Shape: enum: `federation-scoped`, `cross-federation`, `public-aggregate-only`

<a id="field-review-until"></a>
## `review/until`

- Required: `yes`
- Shape: string

<a id="field-review-digest"></a>
## `review/digest`

- Required: `yes`
- Shape: string
