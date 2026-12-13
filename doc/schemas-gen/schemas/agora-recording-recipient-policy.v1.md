# Private Agora Recording Recipient Policy

Source schema: [`doc/schemas/agora-recording-recipient-policy.v1.schema.json`](../../schemas/agora-recording-recipient-policy.v1.schema.json)

Owner-signed complete roster for future recording wraps in one thread and private Vault partition.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recording-recipient-policy.v1` | Versioned family and P104 composite-signature domain. |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently enrolled provider signing descriptor identifier. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque owner partition in the enrolled provider. |
| [`owner/role`](#field-owner-role) | `yes` | enum: `participant`, `nym` | Role of the independently expected owner signing identity. |
| [`thread/id`](#field-thread-id) | `yes` | string | Exact thread identifier in the authenticated source envelope. |
| [`generation`](#field-generation) | `yes` | integer | One-based revision of the complete roster in this scope. |
| [`previous`](#field-previous) | `yes` | unspecified | Exact preceding signed body revision, or null at generation one. |
| [`not-before`](#field-not-before) | `yes` | integer | Inclusive Unix second at which the policy takes effect. |
| [`not-after`](#field-not-after) | `yes` | integer | Exclusive Unix second at which new preparations are withheld. |
| [`grants`](#field-grants) | `yes` | array | Complete ordered list of additional recipients for future wraps. |
| [`proof`](#field-proof) | `yes` | object | Composite signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recording-recipient-policy.v1`

Versioned family and P104 composite-signature domain.

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: string

Independently enrolled provider signing descriptor identifier.

<a id="field-vault-subject"></a>
## `vault/subject`

- Required: `yes`
- Shape: string

Opaque owner partition in the enrolled provider.

<a id="field-owner-role"></a>
## `owner/role`

- Required: `yes`
- Shape: enum: `participant`, `nym`

Role of the independently expected owner signing identity.

<a id="field-thread-id"></a>
## `thread/id`

- Required: `yes`
- Shape: string

Exact thread identifier in the authenticated source envelope.

<a id="field-generation"></a>
## `generation`

- Required: `yes`
- Shape: integer

One-based revision of the complete roster in this scope.

<a id="field-previous"></a>
## `previous`

- Required: `yes`
- Shape: unspecified

Exact preceding signed body revision, or null at generation one.

<a id="field-not-before"></a>
## `not-before`

- Required: `yes`
- Shape: integer

Inclusive Unix second at which the policy takes effect.

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: integer

Exclusive Unix second at which new preparations are withheld.

<a id="field-grants"></a>
## `grants`

- Required: `yes`
- Shape: array

Complete ordered list of additional recipients for future wraps.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

Composite signature over the canonical record with proof omitted.
