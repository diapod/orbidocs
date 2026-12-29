# Agora-topic-slice-core.v1

Source schema: [`doc/schemas/agora-topic-slice-core.v1.schema.json`](../../schemas/agora-topic-slice-core.v1.schema.json)

Authenticated local response and the immutable core of a relay manifest. A complete cut can still grow. P035 checks UTF-8 bytes, ordering, page sums, uniqueness, time and coverage separately.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-topic-slice-core.v1` |  |
| [`scope`](#field-scope) | `yes` | object |  |
| [`snapshot/id`](#field-snapshot-id) | `yes` | string |  |
| [`view/generation`](#field-view-generation) | `yes` | string |  |
| [`observed/at`](#field-observed-at) | `yes` | string |  |
| [`resume/until`](#field-resume-until) | `yes` | string |  |
| [`visibility`](#field-visibility) | `yes` | const: `public-local-hide-v1` |  |
| [`canonicalization`](#field-canonicalization) | `yes` | const: `orbiplex-canonical-json-jcs-v1` |  |
| [`digest/algorithm`](#field-digest-algorithm) | `yes` | const: `sha512` |  |
| [`coverage`](#field-coverage) | `yes` | enum: `complete`, `pruned`, `coverage-unknown`, `withheld` |  |
| [`settlement`](#field-settlement) | `yes` | enum: `settled`, `may-grow` |  |
| [`topics`](#field-topics) | `yes` | array |  |
| [`records`](#field-records) | `yes` | integer |  |
| [`pages`](#field-pages) | `yes` | integer |  |
| [`bytes`](#field-bytes) | `yes` | integer |  |
| [`pages/max-bytes`](#field-pages-max-bytes) | `yes` | integer |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-topic-slice-core.v1`

<a id="field-scope"></a>
## `scope`

- Required: `yes`
- Shape: object

<a id="field-snapshot-id"></a>
## `snapshot/id`

- Required: `yes`
- Shape: string

<a id="field-view-generation"></a>
## `view/generation`

- Required: `yes`
- Shape: string

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: string

<a id="field-resume-until"></a>
## `resume/until`

- Required: `yes`
- Shape: string

<a id="field-visibility"></a>
## `visibility`

- Required: `yes`
- Shape: const: `public-local-hide-v1`

<a id="field-canonicalization"></a>
## `canonicalization`

- Required: `yes`
- Shape: const: `orbiplex-canonical-json-jcs-v1`

<a id="field-digest-algorithm"></a>
## `digest/algorithm`

- Required: `yes`
- Shape: const: `sha512`

<a id="field-coverage"></a>
## `coverage`

- Required: `yes`
- Shape: enum: `complete`, `pruned`, `coverage-unknown`, `withheld`

<a id="field-settlement"></a>
## `settlement`

- Required: `yes`
- Shape: enum: `settled`, `may-grow`

<a id="field-topics"></a>
## `topics`

- Required: `yes`
- Shape: array

<a id="field-records"></a>
## `records`

- Required: `yes`
- Shape: integer

<a id="field-pages"></a>
## `pages`

- Required: `yes`
- Shape: integer

<a id="field-bytes"></a>
## `bytes`

- Required: `yes`
- Shape: integer

<a id="field-pages-max-bytes"></a>
## `pages/max-bytes`

- Required: `yes`
- Shape: integer
