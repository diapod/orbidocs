# Whisper-embargo-original.v2

Source schema: [`doc/schemas/whisper-embargo-original.v2.schema.json`](../../schemas/whisper-embargo-original.v2.schema.json)

Private original consent binding a grouping descriptor, immutable rule definition, and per-holder authorization.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-embargo-original.v2` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest` |  |
| [`certificate/digest`](#field-certificate-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/certificate~1digest` |  |
| [`context/digest`](#field-context-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/context~1digest` |  |
| [`epoch`](#field-epoch) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/epoch` |  |
| [`nym/id`](#field-nym-id) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/nym~1id` |  |
| [`case/continuity-key-digest`](#field-case-continuity-key-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/case~1continuity-key-digest` |  |
| [`case/status-authority`](#field-case-status-authority) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/case~1status-authority` |  |
| [`case/not-after`](#field-case-not-after) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/case~1not-after` |  |
| [`original/nonce`](#field-original-nonce) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/original~1nonce` |  |
| [`payload/commitment`](#field-payload-commitment) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/payload~1commitment` |  |
| [`condition`](#field-condition) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/condition` |  |
| [`audiences`](#field-audiences) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/audiences` |  |
| [`executors`](#field-executors) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/executors` |  |
| [`custody`](#field-custody) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/custody` |  |
| [`grouping`](#field-grouping) | `yes` | object |  |
| [`join/policy`](#field-join-policy) | `yes` | enum: `keyed-only`, `keyed-and-confirmed-joins` |  |
| [`holder/grants`](#field-holder-grants) | `yes` | array |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-embargo-original.v2`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest`

<a id="field-certificate-digest"></a>
## `certificate/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/certificate~1digest`

<a id="field-context-digest"></a>
## `context/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/context~1digest`

<a id="field-epoch"></a>
## `epoch`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/epoch`

<a id="field-nym-id"></a>
## `nym/id`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/nym~1id`

<a id="field-case-continuity-key-digest"></a>
## `case/continuity-key-digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/case~1continuity-key-digest`

<a id="field-case-status-authority"></a>
## `case/status-authority`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/case~1status-authority`

<a id="field-case-not-after"></a>
## `case/not-after`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/case~1not-after`

<a id="field-original-nonce"></a>
## `original/nonce`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/original~1nonce`

<a id="field-payload-commitment"></a>
## `payload/commitment`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/payload~1commitment`

<a id="field-condition"></a>
## `condition`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/condition`

<a id="field-audiences"></a>
## `audiences`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/audiences`

<a id="field-executors"></a>
## `executors`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/executors`

<a id="field-custody"></a>
## `custody`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/custody`

<a id="field-grouping"></a>
## `grouping`

- Required: `yes`
- Shape: object

<a id="field-join-policy"></a>
## `join/policy`

- Required: `yes`
- Shape: enum: `keyed-only`, `keyed-and-confirmed-joins`

<a id="field-holder-grants"></a>
## `holder/grants`

- Required: `yes`
- Shape: array
