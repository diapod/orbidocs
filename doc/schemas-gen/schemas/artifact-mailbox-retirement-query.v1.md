# Mailbox Retirement Query

Source schema: [`doc/schemas/artifact-mailbox-retirement-query.v1.schema.json`](../../schemas/artifact-mailbox-retirement-query.v1.schema.json)

Private challenge for one original mailbox attempt over an already authorized peer session.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `artifact-mailbox-retirement-query.v1` | Closed mailbox control family. |
| [`federation/id`](#field-federation-id) | `yes` | string | Federation of the authenticated route. |
| [`sender/node-id`](#field-sender-node-id) | `yes` | ref: `#/$defs/node-address` |  |
| [`recipient/node-id`](#field-recipient-node-id) | `yes` | ref: `#/$defs/node-address` |  |
| [`transfer/id`](#field-transfer-id) | `yes` | string | Logical transfer that survives resealing. |
| [`attempt/ref`](#field-attempt-ref) | `yes` | ref: `#/$defs/digest` | Digest of the previous exact sealed payload. |
| [`prior`](#field-prior) | `yes` | ref: `#/$defs/epoch-reference` | Epoch used for the previous attempt. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh challenge of exactly 32 decoded bytes. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`node-address`](#def-node-address) | string | Node address selected by the independently authorized route profile. |
| [`key-id`](#def-key-id) | string | Canonical P108 agreement or signing key identifier, according to its enclosing field. |
| [`digest`](#def-digest) | string | SHA-256 of exact canonical or opaque bytes, encoded as prefixed unpadded base64url. |
| [`epoch-reference`](#def-epoch-reference) | object | One exact epoch in the recipient's authenticated ad-mailbox schedule. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `artifact-mailbox-retirement-query.v1`

Closed mailbox control family.

<a id="field-federation-id"></a>
## `federation/id`

- Required: `yes`
- Shape: string

Federation of the authenticated route.

<a id="field-sender-node-id"></a>
## `sender/node-id`

- Required: `yes`
- Shape: ref: `#/$defs/node-address`

<a id="field-recipient-node-id"></a>
## `recipient/node-id`

- Required: `yes`
- Shape: ref: `#/$defs/node-address`

<a id="field-transfer-id"></a>
## `transfer/id`

- Required: `yes`
- Shape: string

Logical transfer that survives resealing.

<a id="field-attempt-ref"></a>
## `attempt/ref`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Digest of the previous exact sealed payload.

<a id="field-prior"></a>
## `prior`

- Required: `yes`
- Shape: ref: `#/$defs/epoch-reference`

Epoch used for the previous attempt.

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh challenge of exactly 32 decoded bytes.

## Definition Semantics

<a id="def-node-address"></a>
## `$defs.node-address`

- Shape: string

Node address selected by the independently authorized route profile.

<a id="def-key-id"></a>
## `$defs.key-id`

- Shape: string

Canonical P108 agreement or signing key identifier, according to its enclosing field.

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

SHA-256 of exact canonical or opaque bytes, encoded as prefixed unpadded base64url.

<a id="def-epoch-reference"></a>
## `$defs.epoch-reference`

- Shape: object

One exact epoch in the recipient's authenticated ad-mailbox schedule.
