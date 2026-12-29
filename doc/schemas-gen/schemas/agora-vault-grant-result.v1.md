# Private Vault Grant Result

Source schema: [`doc/schemas/agora-vault-grant-result.v1.schema.json`](../../schemas/agora-vault-grant-result.v1.schema.json)

Provider-signed grant observation or exact applied result.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-grant-result.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`grantee/subject`](#field-grantee-subject) | `yes` | string | An independently admitted read-only partition of this provider. |
| [`artifact/id`](#field-artifact-id) | `yes` | ref: `#/$defs/artifact` |  |
| [`request/sha256`](#field-request-sha256) | `yes` | ref: `#/$defs/digest` |  |
| [`observed/at`](#field-observed-at) | `yes` | integer |  |
| [`fact`](#field-fact) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`stamp`](#def-stamp) | object |  |
| [`ceiling`](#def-ceiling) | object |  |
| [`fact`](#def-fact) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-grant-result.v1`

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

<a id="field-request-sha256"></a>
## `request/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: integer

<a id="field-fact"></a>
## `fact`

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

<a id="def-stamp"></a>
## `$defs.stamp`

- Shape: object

<a id="def-ceiling"></a>
## `$defs.ceiling`

- Shape: object

<a id="def-fact"></a>
## `$defs.fact`

- Shape: object
