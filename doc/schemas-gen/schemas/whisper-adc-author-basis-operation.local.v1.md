# Whisper-adc-author-basis-operation.local.v1

Source schema: [`doc/schemas/whisper-adc-author-basis-operation.local.v1.schema.json`](../../schemas/whisper-adc-author-basis-operation.local.v1.schema.json)

Prepare or read a private ADC source-author observation in the local operator session. Begin, offer binding and AD handoff use the original case workflow.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-adc-author-basis-operation.local.v1` |  |
| [`command`](#field-command) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`operation-id`](#def-operation-id) | string |  |
| [`digest`](#def-digest) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-adc-author-basis-operation.local.v1`

<a id="field-command"></a>
## `command`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-operation-id"></a>
## `$defs.operation-id`

- Shape: string

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string
