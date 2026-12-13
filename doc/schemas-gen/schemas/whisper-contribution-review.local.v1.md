# Whisper-contribution-review.local.v1

Source schema: [`doc/schemas/whisper-contribution-review.local.v1.schema.json`](../../schemas/whisper-contribution-review.local.v1.schema.json)

Private P013 approval of one exact P015 preview for the reviewed candidate. This decision grants no publication or delivery authority.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange.md`](../../project/40-proposals/013-whisper-social-signal-exchange.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-contribution-review.local.v1` |  |
| [`subject/ref`](#field-subject-ref) | `yes` | string |  |
| [`candidate-review/digest`](#field-candidate-review-digest) | `yes` | string |  |
| [`certification/ref`](#field-certification-ref) | `yes` | string |  |
| [`certificate/digest`](#field-certificate-digest) | `yes` | string |  |
| [`profile/digest`](#field-profile-digest) | `yes` | string |  |
| [`context/digest`](#field-context-digest) | `yes` | string |  |
| [`epoch`](#field-epoch) | `yes` | integer |  |
| [`preview/digest`](#field-preview-digest) | `yes` | string |  |
| [`review/until`](#field-review-until) | `yes` | string |  |
| [`review/digest`](#field-review-digest) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-contribution-review.local.v1`

<a id="field-subject-ref"></a>
## `subject/ref`

- Required: `yes`
- Shape: string

<a id="field-candidate-review-digest"></a>
## `candidate-review/digest`

- Required: `yes`
- Shape: string

<a id="field-certification-ref"></a>
## `certification/ref`

- Required: `yes`
- Shape: string

<a id="field-certificate-digest"></a>
## `certificate/digest`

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

<a id="field-epoch"></a>
## `epoch`

- Required: `yes`
- Shape: integer

<a id="field-preview-digest"></a>
## `preview/digest`

- Required: `yes`
- Shape: string

<a id="field-review-until"></a>
## `review/until`

- Required: `yes`
- Shape: string

<a id="field-review-digest"></a>
## `review/digest`

- Required: `yes`
- Shape: string
