# Private Vault Provider Retention Readback

Source schema: [`doc/schemas/agora-vault-retention-result.v1.schema.json`](../../schemas/agora-vault-retention-result.v1.schema.json)

Provider-signed result bound to an exact authenticated owner request and provider time.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-retention-result.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`request/sha256`](#field-request-sha256) | `yes` | ref: `#/$defs/digest` |  |
| [`observed/at`](#field-observed-at) | `yes` | integer |  |
| [`result`](#field-result) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`version`](#def-version) | integer |  |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`target`](#def-target) | object |  |
| [`marker`](#def-marker) | object |  |
| [`page`](#def-page) | object |  |
| [`applied`](#def-applied) | object |  |
| [`cursor`](#def-cursor) | object | Exclusive cursor ordered by decoded artifact bytes and increasing version. |
| [`acceptance`](#def-acceptance) | object | Immutable acceptance and original Vault delegate for one stored version. |
| [`history`](#def-history) | object | Owner-only review of stored version metadata, including hidden recordings. No payload or retrieval right. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-retention-result.v1`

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

<a id="field-request-sha256"></a>
## `request/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: integer

<a id="field-result"></a>
## `result`

- Required: `yes`
- Shape: unspecified

## Definition Semantics

<a id="def-artifact"></a>
## `$defs.artifact`

- Shape: string

Opaque v2 artifact identifier with a canonical 32-byte base64url value.

<a id="def-version"></a>
## `$defs.version`

- Shape: integer

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

SHA-256 and an unpadded canonical base64url digest.

<a id="def-target"></a>
## `$defs.target`

- Shape: object

<a id="def-marker"></a>
## `$defs.marker`

- Shape: object

<a id="def-page"></a>
## `$defs.page`

- Shape: object

<a id="def-applied"></a>
## `$defs.applied`

- Shape: object

<a id="def-cursor"></a>
## `$defs.cursor`

- Shape: object

Exclusive cursor ordered by decoded artifact bytes and increasing version.

<a id="def-acceptance"></a>
## `$defs.acceptance`

- Shape: object

Immutable acceptance and original Vault delegate for one stored version.

<a id="def-history"></a>
## `$defs.history`

- Shape: object

Owner-only review of stored version metadata, including hidden recordings. No payload or retrieval right.
