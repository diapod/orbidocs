# Whisper-join-proposals-operation.local.v1

Source schema: [`doc/schemas/whisper-join-proposals-operation.local.v1.schema.json`](../../schemas/whisper-join-proposals-operation.local.v1.schema.json)

Deliberate local operator pull of private join proposals. The case registration, holder and carriage are explicit; no passive read starts a pull.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-join-proposals-operation.local.v1` |  |
| [`command`](#field-command) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`operation-id`](#def-operation-id) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-join-proposals-operation.local.v1`

<a id="field-command"></a>
## `command`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-operation-id"></a>
## `$defs.operation-id`

- Shape: string
