# Signed Matrix Mailbox Epoch

Source schema: [`doc/schemas/artifact-mailbox-epoch.v1.schema.json`](../../schemas/artifact-mailbox-epoch.v1.schema.json)

S023 timing record signed by the independently expected recipient, naming the exact P104 ad-mailbox binding.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `artifact-mailbox-epoch.v1` |  |
| [`federation/id`](#field-federation-id) | `yes` | ref: `artifact-mailbox-retirement-query.v1.schema.json#/properties/federation~1id` |  |
| [`recipient/node-id`](#field-recipient-node-id) | `yes` | ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/node-address` |  |
| [`purpose`](#field-purpose) | `yes` | const: `ad-mailbox` |  |
| [`generation`](#field-generation) | `yes` | integer | Generation of the exact bound agreement statement. |
| [`key/id`](#field-key-id) | `yes` | ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/key-id` |  |
| [`binding/sha256`](#field-binding-sha256) | `yes` | ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/digest` | SHA-256 of the entire canonical signed key-agreement-binding.v1. |
| [`epoch/start`](#field-epoch-start) | `yes` | ref: `#/$defs/timestamp` | Inclusive epoch start, matching the binding not-before. |
| [`epoch/end`](#field-epoch-end) | `yes` | ref: `#/$defs/timestamp` | Exclusive write cutoff at the epoch boundary. |
| [`receive-grace/seconds`](#field-receive-grace-seconds) | `yes` | integer | Receive grace after epoch end. The verifier applies the independently admitted profile bounds. |
| [`proof`](#field-proof) | `yes` | ref: `key-agreement-binding.v1.schema.json#/properties/proof` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`timestamp`](#def-timestamp) | string | Whole-second UTC RFC 3339 instant. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `artifact-mailbox-epoch.v1`

<a id="field-federation-id"></a>
## `federation/id`

- Required: `yes`
- Shape: ref: `artifact-mailbox-retirement-query.v1.schema.json#/properties/federation~1id`

<a id="field-recipient-node-id"></a>
## `recipient/node-id`

- Required: `yes`
- Shape: ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/node-address`

<a id="field-purpose"></a>
## `purpose`

- Required: `yes`
- Shape: const: `ad-mailbox`

<a id="field-generation"></a>
## `generation`

- Required: `yes`
- Shape: integer

Generation of the exact bound agreement statement.

<a id="field-key-id"></a>
## `key/id`

- Required: `yes`
- Shape: ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/key-id`

<a id="field-binding-sha256"></a>
## `binding/sha256`

- Required: `yes`
- Shape: ref: `artifact-mailbox-retirement-query.v1.schema.json#/$defs/digest`

SHA-256 of the entire canonical signed key-agreement-binding.v1.

<a id="field-epoch-start"></a>
## `epoch/start`

- Required: `yes`
- Shape: ref: `#/$defs/timestamp`

Inclusive epoch start, matching the binding not-before.

<a id="field-epoch-end"></a>
## `epoch/end`

- Required: `yes`
- Shape: ref: `#/$defs/timestamp`

Exclusive write cutoff at the epoch boundary.

<a id="field-receive-grace-seconds"></a>
## `receive-grace/seconds`

- Required: `yes`
- Shape: integer

Receive grace after epoch end. The verifier applies the independently admitted profile bounds.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: ref: `key-agreement-binding.v1.schema.json#/properties/proof`

## Definition Semantics

<a id="def-timestamp"></a>
## `$defs.timestamp`

- Shape: string

Whole-second UTC RFC 3339 instant.
