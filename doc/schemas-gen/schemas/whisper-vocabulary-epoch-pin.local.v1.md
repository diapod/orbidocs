# Whisper Vocabulary Epoch Pin

Source schema: [`doc/schemas/whisper-vocabulary-epoch-pin.local.v1.schema.json`](../../schemas/whisper-vocabulary-epoch-pin.local.v1.schema.json)

Local owner fact binding one profile epoch to the exact retained P091 snapshot. Never carried in a Whisper publication or pull request.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange.md`](../../project/40-proposals/013-whisper-social-signal-exchange.md)
- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-vocabulary-epoch-pin.local.v1` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `configuration-common.v1.schema.json#/$defs/digest` |  |
| [`epoch`](#field-epoch) | `yes` | integer |  |
| [`resolution/id`](#field-resolution-id) | `yes` | ref: `configuration-common.v1.schema.json#/$defs/digest` |  |
| [`resolution/digest`](#field-resolution-digest) | `yes` | ref: `configuration-common.v1.schema.json#/$defs/digest` |  |
| [`activated/at`](#field-activated-at) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-vocabulary-epoch-pin.local.v1`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `configuration-common.v1.schema.json#/$defs/digest`

<a id="field-epoch"></a>
## `epoch`

- Required: `yes`
- Shape: integer

<a id="field-resolution-id"></a>
## `resolution/id`

- Required: `yes`
- Shape: ref: `configuration-common.v1.schema.json#/$defs/digest`

<a id="field-resolution-digest"></a>
## `resolution/digest`

- Required: `yes`
- Shape: ref: `configuration-common.v1.schema.json#/$defs/digest`

<a id="field-activated-at"></a>
## `activated/at`

- Required: `yes`
- Shape: string
