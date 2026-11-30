# Whisper-adc-author-basis-reply.v1

Source schema: [`doc/schemas/whisper-adc-author-basis-reply.v1.schema.json`](../../schemas/whisper-adc-author-basis-reply.v1.schema.json)

Private authority-signed readback bound to one author request and proposal. A null current minimum denotes an audience removed by a narrowing. An unavailable response carries no basis.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-adc-author-basis-reply.v1` |  |
| [`case/authority`](#field-case-authority) | `yes` | string |  |
| [`request/digest`](#field-request-digest) | `yes` | string |  |
| [`proposal/digest`](#field-proposal-digest) | `yes` | string |  |
| [`observed/at`](#field-observed-at) | `yes` | string |  |
| [`state`](#field-state) | `yes` | enum: `as-proposed`, `superseded-by-narrowing`, `unavailable` |  |
| [`proposal/head`](#field-proposal-head) | `no` | string |  |
| [`current/head`](#field-current-head) | `no` | string |  |
| [`proposal/required-others`](#field-proposal-required-others) | `no` | integer |  |
| [`current/required-others`](#field-current-required-others) | `no` | integer \| null |  |
| [`signature`](#field-signature) | `yes` | string |  |
| [`proposal/epoch`](#field-proposal-epoch) | `no` | integer |  |
| [`proposal/counting-basis`](#field-proposal-counting-basis) | `no` | enum: `author-epoch-exact`, `later-epoch-conservative` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-adc-author-basis-reply.v1`

<a id="field-case-authority"></a>
## `case/authority`

- Required: `yes`
- Shape: string

<a id="field-request-digest"></a>
## `request/digest`

- Required: `yes`
- Shape: string

<a id="field-proposal-digest"></a>
## `proposal/digest`

- Required: `yes`
- Shape: string

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: string

<a id="field-state"></a>
## `state`

- Required: `yes`
- Shape: enum: `as-proposed`, `superseded-by-narrowing`, `unavailable`

<a id="field-proposal-head"></a>
## `proposal/head`

- Required: `no`
- Shape: string

<a id="field-current-head"></a>
## `current/head`

- Required: `no`
- Shape: string

<a id="field-proposal-required-others"></a>
## `proposal/required-others`

- Required: `no`
- Shape: integer

<a id="field-current-required-others"></a>
## `current/required-others`

- Required: `no`
- Shape: integer | null

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string

<a id="field-proposal-epoch"></a>
## `proposal/epoch`

- Required: `no`
- Shape: integer

<a id="field-proposal-counting-basis"></a>
## `proposal/counting-basis`

- Required: `no`
- Shape: enum: `author-epoch-exact`, `later-epoch-conservative`
