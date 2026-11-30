# Whisper-grouping-preview-request.local.v1

Source schema: [`doc/schemas/whisper-grouping-preview-request.local.v1.schema.json`](../../schemas/whisper-grouping-preview-request.local.v1.schema.json)

Operator selection of a private grouping criterion. No signature, consent or transport operation.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-grouping-preview-request.local.v1` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest` |  |
| [`topic/term`](#field-topic-term) | `yes` | string |  |
| [`rule/id`](#field-rule-id) | `yes` | ref: `whisper-correlation-descriptor.v1.schema.json#/properties/rule/properties/id` |  |
| [`rule/version`](#field-rule-version) | `yes` | ref: `whisper-correlation-descriptor.v1.schema.json#/properties/rule/properties/version` |  |
| [`fields`](#field-fields) | `yes` | ref: `whisper-correlation-descriptor.v1.schema.json#/properties/fields` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-grouping-preview-request.local.v1`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `whisper-embargo-original.v1.schema.json#/properties/profile~1digest`

<a id="field-topic-term"></a>
## `topic/term`

- Required: `yes`
- Shape: string

<a id="field-rule-id"></a>
## `rule/id`

- Required: `yes`
- Shape: ref: `whisper-correlation-descriptor.v1.schema.json#/properties/rule/properties/id`

<a id="field-rule-version"></a>
## `rule/version`

- Required: `yes`
- Shape: ref: `whisper-correlation-descriptor.v1.schema.json#/properties/rule/properties/version`

<a id="field-fields"></a>
## `fields`

- Required: `yes`
- Shape: ref: `whisper-correlation-descriptor.v1.schema.json#/properties/fields`
