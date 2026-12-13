# Private Agora Vault Passport Request

Source schema: [`doc/schemas/agora-vault-passport-request.v1.schema.json`](../../schemas/agora-vault-passport-request.v1.schema.json)

A fresh proof of the current Vault delegate for one admitted provider line and private partition.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-passport-request.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Generation of the admitted Vault delegate. |
| [`holder/key/id`](#field-holder-key-id) | `yes` | string | Composite Vault delegate key pinned for this generation. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh unpadded base64url challenge containing 32 bytes. |
| [`request/not-after`](#field-request-not-after) | `yes` | integer | Exclusive request and maximum passport expiry in UTC epoch seconds. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-passport-request.v1`

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: string

Independently pinned provider audience.

<a id="field-line-id"></a>
## `line/id`

- Required: `yes`
- Shape: string

Opaque provider-specific line id.

<a id="field-vault-subject"></a>
## `vault/subject`

- Required: `yes`
- Shape: string

Opaque subject of a provider-admitted private partition.

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

Generation of the admitted Vault delegate.

<a id="field-holder-key-id"></a>
## `holder/key/id`

- Required: `yes`
- Shape: string

Composite Vault delegate key pinned for this generation.

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh unpadded base64url challenge containing 32 bytes.

<a id="field-request-not-after"></a>
## `request/not-after`

- Required: `yes`
- Shape: integer

Exclusive request and maximum passport expiry in UTC epoch seconds.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.
