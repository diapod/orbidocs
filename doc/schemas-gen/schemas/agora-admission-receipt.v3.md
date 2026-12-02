# Agora-admission-receipt.v3

Source schema: [`doc/schemas/agora-admission-receipt.v3.schema.json`](../../schemas/agora-admission-receipt.v3.schema.json)

A witness claim for an admitted full record under the two-clock SQLite policy. Intake does not imply admission. The verifier checks the clock interval, exact source evidence and separate policy grant.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-admission-receipt.v3` |  |
| [`receipt/profile`](#field-receipt-profile) | `yes` | const: `full-record` |  |
| [`receipt/source`](#field-receipt-source) | `yes` | const: `sqlite-deferred-admission` |  |
| [`record/id`](#field-record-id) | `yes` | ref: `#/$defs/digest` |  |
| [`case/continuity-key-digest`](#field-case-continuity-key-digest) | `no` | ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1continuity-key-digest` |  |
| [`case/status-authority`](#field-case-status-authority) | `no` | ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1status-authority` |  |
| [`case/not-after`](#field-case-not-after) | `no` | ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1not-after` |  |
| [`author/bytes-digest`](#field-author-bytes-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/author~1bytes-digest` |  |
| [`certificate/digest`](#field-certificate-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/certificate~1digest` |  |
| [`issuer/id`](#field-issuer-id) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/issuer~1id` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/profile~1digest` |  |
| [`policy/digest`](#field-policy-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/policy~1digest` |  |
| [`status/digest`](#field-status-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/status~1digest` |  |
| [`status/revision`](#field-status-revision) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/status~1revision` |  |
| [`witness/node-id`](#field-witness-node-id) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1node-id` |  |
| [`accepted/at`](#field-accepted-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/accepted~1at` |  |
| [`committed/at`](#field-committed-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/committed~1at` |  |
| [`attested/at`](#field-attested-at) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/attested~1at` |  |
| [`outcome`](#field-outcome) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/outcome` |  |
| [`witness/delegation-digest`](#field-witness-delegation-digest) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation-digest` |  |
| [`witness/delegation`](#field-witness-delegation) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/witness~1delegation` |  |
| [`signature`](#field-signature) | `yes` | ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/signature` |  |
| [`intake`](#field-intake) | `yes` | object |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`time`](#def-time) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-admission-receipt.v3`

<a id="field-receipt-profile"></a>
## `receipt/profile`

- Required: `yes`
- Shape: const: `full-record`

<a id="field-receipt-source"></a>
## `receipt/source`

- Required: `yes`
- Shape: const: `sqlite-deferred-admission`

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-case-continuity-key-digest"></a>
## `case/continuity-key-digest`

- Required: `no`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1continuity-key-digest`

<a id="field-case-status-authority"></a>
## `case/status-authority`

- Required: `no`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1status-authority`

<a id="field-case-not-after"></a>
## `case/not-after`

- Required: `no`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/source-fields/properties/case~1not-after`

<a id="field-author-bytes-digest"></a>
## `author/bytes-digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/author~1bytes-digest`

<a id="field-certificate-digest"></a>
## `certificate/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/certificate~1digest`

<a id="field-issuer-id"></a>
## `issuer/id`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/issuer~1id`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/profile~1digest`

<a id="field-policy-digest"></a>
## `policy/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/policy~1digest`

<a id="field-status-digest"></a>
## `status/digest`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/status~1digest`

<a id="field-status-revision"></a>
## `status/revision`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/status~1revision`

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

<a id="field-outcome"></a>
## `outcome`

- Required: `yes`
- Shape: ref: `agora-admission-receipt.v2.schema.json#/$defs/common/properties/outcome`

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

<a id="field-intake"></a>
## `intake`

- Required: `yes`
- Shape: object

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-time"></a>
## `$defs.time`

- Shape: string
