# Agora-detached-admission.v1

Source schema: [`doc/schemas/agora-detached-admission.v1.schema.json`](../../schemas/agora-detached-admission.v1.schema.json)

Witness projection of a committed v6 source. The projection attests the detached manifest without carrying the full-record admission evidence.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-detached-admission.v1` |  |
| [`receipt/profile`](#field-receipt-profile) | `yes` | const: `detached-manifest` |  |
| [`receipt/source`](#field-receipt-source) | `yes` | enum: `sqlite-deferred-admission`, `matrix-homeserver-observation` |  |
| [`author/bytes-digest`](#field-author-bytes-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/author~1bytes-digest` |  |
| [`manifest/digest`](#field-manifest-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/manifest~1digest` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/profile~1digest` |  |
| [`policy/digest`](#field-policy-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/policy~1digest` |  |
| [`witness/node-id`](#field-witness-node-id) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1node-id` |  |
| [`accepted/at`](#field-accepted-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/accepted~1at` |  |
| [`committed/at`](#field-committed-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/committed~1at` |  |
| [`attested/at`](#field-attested-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/attested~1at` |  |
| [`witness/delegation-digest`](#field-witness-delegation-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation-digest` |  |
| [`witness/delegation`](#field-witness-delegation) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation` |  |
| [`signature`](#field-signature) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/signature` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-detached-admission.v1`

<a id="field-receipt-profile"></a>
## `receipt/profile`

- Required: `yes`
- Shape: const: `detached-manifest`

<a id="field-receipt-source"></a>
## `receipt/source`

- Required: `yes`
- Shape: enum: `sqlite-deferred-admission`, `matrix-homeserver-observation`

<a id="field-author-bytes-digest"></a>
## `author/bytes-digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/author~1bytes-digest`

<a id="field-manifest-digest"></a>
## `manifest/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/manifest~1digest`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/profile~1digest`

<a id="field-policy-digest"></a>
## `policy/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/policy~1digest`

<a id="field-witness-node-id"></a>
## `witness/node-id`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1node-id`

<a id="field-accepted-at"></a>
## `accepted/at`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/accepted~1at`

<a id="field-committed-at"></a>
## `committed/at`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/committed~1at`

<a id="field-attested-at"></a>
## `attested/at`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/attested~1at`

<a id="field-witness-delegation-digest"></a>
## `witness/delegation-digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation-digest`

<a id="field-witness-delegation"></a>
## `witness/delegation`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation`

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/signature`
