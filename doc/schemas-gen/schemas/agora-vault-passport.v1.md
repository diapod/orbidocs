# Private Agora Vault Passport

Source schema: [`doc/schemas/agora-vault-passport.v1.schema.json`](../../schemas/agora-vault-passport.v1.schema.json)

A provider-signed, holder-bound capability for one private partition and authority generation.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-passport.v1` |  |
| [`capability/profile`](#field-capability-profile) | `yes` | const: `agora-vault@v1` | Private Agora Vault capability profile. |
| [`passport/id`](#field-passport-id) | `yes` | string | Digest reference to the canonical claims before adding passport/id and proof. |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Generation of the admitted Vault delegate. |
| [`holder/key/id`](#field-holder-key-id) | `yes` | string | Composite Vault delegate key pinned for this generation. |
| [`request/sha256`](#field-request-sha256) | `yes` | string | Digest of the exact holder-signed passport request. |
| [`valid/from`](#field-valid-from) | `yes` | integer | Provider authorization instant inclusive in UTC epoch seconds. |
| [`valid/until`](#field-valid-until) | `yes` | integer | Exclusive expiry bounded by the request and delegation. |
| [`operations`](#field-operations) | `yes` | array | Only operations admitted for the private partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-passport.v1`

<a id="field-capability-profile"></a>
## `capability/profile`

- Required: `yes`
- Shape: const: `agora-vault@v1`

Private Agora Vault capability profile.

<a id="field-passport-id"></a>
## `passport/id`

- Required: `yes`
- Shape: string

Digest reference to the canonical claims before adding passport/id and proof.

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

<a id="field-request-sha256"></a>
## `request/sha256`

- Required: `yes`
- Shape: string

Digest of the exact holder-signed passport request.

<a id="field-valid-from"></a>
## `valid/from`

- Required: `yes`
- Shape: integer

Provider authorization instant inclusive in UTC epoch seconds.

<a id="field-valid-until"></a>
## `valid/until`

- Required: `yes`
- Shape: integer

Exclusive expiry bounded by the request and delegation.

<a id="field-operations"></a>
## `operations`

- Required: `yes`
- Shape: array

Only operations admitted for the private partition.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.
