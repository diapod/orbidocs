# Private Recovery Authority Observation

Source schema: [`doc/schemas/agora-recovery-authority-observation.v1.schema.json`](../../schemas/agora-recovery-authority-observation.v1.schema.json)

Provider-signed view of the authority and delegate pair admitted for this line.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-authority-observation.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`vault/operations`](#field-vault-operations) | `no` | array | Owner-approved Vault operations for the generation, in put, list, get, delete order. Empty grants no Vault operations. Omission represents a historical or initial generation without an owner-approved operation set. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh 32-byte nonce in canonical unpadded base64url. |
| [`query/not-after`](#field-query-not-after) | `yes` | integer | Exclusive provider-clock deadline signed by both owners. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Current authority generation at observation. |
| [`observed/at`](#field-observed-at) | `yes` | integer | Provider time of the authority read transaction. |
| [`delegates`](#field-delegates) | `yes` | unspecified | Registered delegate pair including expired pairs. Null while the cut has no installed successor. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-authority-observation.v1`

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: string

Independently pinned provider audience.

<a id="field-vault-operations"></a>
## `vault/operations`

- Required: `no`
- Shape: array

Owner-approved Vault operations for the generation, in put, list, get, delete order. Empty grants no Vault operations. Omission represents a historical or initial generation without an owner-approved operation set.

<a id="field-line-id"></a>
## `line/id`

- Required: `yes`
- Shape: string

Opaque provider-specific line id.

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh 32-byte nonce in canonical unpadded base64url.

<a id="field-query-not-after"></a>
## `query/not-after`

- Required: `yes`
- Shape: integer

Exclusive provider-clock deadline signed by both owners.

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

Current authority generation at observation.

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: integer

Provider time of the authority read transaction.

<a id="field-delegates"></a>
## `delegates`

- Required: `yes`
- Shape: unspecified

Registered delegate pair including expired pairs. Null while the cut has no installed successor.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.
