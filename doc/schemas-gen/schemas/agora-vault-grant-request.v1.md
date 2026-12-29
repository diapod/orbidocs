# Private Vault Grant Request

Source schema: [`doc/schemas/agora-vault-grant-request.v1.schema.json`](../../schemas/agora-vault-grant-request.v1.schema.json)

Signed recording-owner decision about a bounded immutable prefix of one artifact.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-grant-request.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`grantee/subject`](#field-grantee-subject) | `yes` | string | An independently admitted read-only partition of this provider. |
| [`artifact/id`](#field-artifact-id) | `yes` | ref: `#/$defs/artifact` |  |
| [`nonce`](#field-nonce) | `yes` | string | Fresh unpadded base64url challenge containing 32 bytes. |
| [`request/not-after`](#field-request-not-after) | `yes` | integer |  |
| [`action`](#field-action) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`version`](#def-version) | integer |  |
| [`stamp`](#def-stamp) | object |  |
| [`ceiling`](#def-ceiling) | object |  |
| [`inspect`](#def-inspect) | object |  |
| [`grant`](#def-grant) | object |  |
| [`revoke`](#def-revoke) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-grant-request.v1`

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

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

<a id="field-grantee-subject"></a>
## `grantee/subject`

- Required: `yes`
- Shape: string

An independently admitted read-only partition of this provider.

<a id="field-artifact-id"></a>
## `artifact/id`

- Required: `yes`
- Shape: ref: `#/$defs/artifact`

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh unpadded base64url challenge containing 32 bytes.

<a id="field-request-not-after"></a>
## `request/not-after`

- Required: `yes`
- Shape: integer

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-artifact"></a>
## `$defs.artifact`

- Shape: string

Opaque v2 artifact identifier with a canonical 32-byte base64url value.

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

SHA-256 and an unpadded canonical base64url digest.

<a id="def-version"></a>
## `$defs.version`

- Shape: integer

<a id="def-stamp"></a>
## `$defs.stamp`

- Shape: object

<a id="def-ceiling"></a>
## `$defs.ceiling`

- Shape: object

<a id="def-inspect"></a>
## `$defs.inspect`

- Shape: object

<a id="def-grant"></a>
## `$defs.grant`

- Shape: object

<a id="def-revoke"></a>
## `$defs.revoke`

- Shape: object
