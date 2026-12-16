# Agora-admission-release.local.v1

Source schema: [`doc/schemas/agora-admission-release.local.v1.schema.json`](../../schemas/agora-admission-release.local.v1.schema.json)

Host-only acknowledgement of a durable exclusive prefix in an enrolled local SQLite admission feed. A successful response repeats the request fields with phase released.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-admission-release.local.v1` |  |
| [`phase`](#field-phase) | `yes` | enum: `release`, `released` |  |
| [`source/instance`](#field-source-instance) | `yes` | string |  |
| [`source/generation`](#field-source-generation) | `yes` | ref: `#/$defs/digest` |  |
| [`consumer/digest`](#field-consumer-digest) | `yes` | ref: `#/$defs/digest` |  |
| [`topic/key`](#field-topic-key) | `yes` | string | The owner also checks the Agora topic grammar and UTF-8 byte limit. |
| [`next/sequence`](#field-next-sequence) | `yes` | string | First sequence outside the acknowledged prefix, in canonical decimal, at most 9223372036854775807. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-admission-release.local.v1`

<a id="field-phase"></a>
## `phase`

- Required: `yes`
- Shape: enum: `release`, `released`

<a id="field-source-instance"></a>
## `source/instance`

- Required: `yes`
- Shape: string

<a id="field-source-generation"></a>
## `source/generation`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-consumer-digest"></a>
## `consumer/digest`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-topic-key"></a>
## `topic/key`

- Required: `yes`
- Shape: string

The owner also checks the Agora topic grammar and UTF-8 byte limit.

<a id="field-next-sequence"></a>
## `next/sequence`

- Required: `yes`
- Shape: string

First sequence outside the acknowledged prefix, in canonical decimal, at most 9223372036854775807.

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string
