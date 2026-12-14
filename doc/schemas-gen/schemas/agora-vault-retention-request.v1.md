# Private Vault Owner Retention Request

Source schema: [`doc/schemas/agora-vault-retention-request.v1.schema.json`](../../schemas/agora-vault-retention-request.v1.schema.json)

The pinned offline Vault owner lists deletion markers or authorizes a transition on one exact current marker.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-retention-request.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`vault/subject`](#field-vault-subject) | `yes` | string | Opaque subject of a provider-admitted private partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh unpadded base64url challenge containing 32 bytes. |
| [`request/not-after`](#field-request-not-after) | `yes` | integer | Exclusive request and maximum passport expiry in UTC epoch seconds. |
| [`action`](#field-action) | `yes` | unspecified |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`version`](#def-version) | integer |  |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`target`](#def-target) | object |  |
| [`list`](#def-list) | object |  |
| [`restore`](#def-restore) | object |  |
| [`extend`](#def-extend) | object |  |
| [`finalize`](#def-finalize) | object |  |
| [`cursor`](#def-cursor) | object | Exclusive cursor ordered by decoded artifact bytes and increasing version. |
| [`history`](#def-history) | object | Owner-only review of stored version metadata, including hidden recordings. No payload or retrieval right. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-retention-request.v1`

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

<a id="field-action"></a>
## `action`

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

<a id="def-list"></a>
## `$defs.list`

- Shape: object

<a id="def-restore"></a>
## `$defs.restore`

- Shape: object

<a id="def-extend"></a>
## `$defs.extend`

- Shape: object

<a id="def-finalize"></a>
## `$defs.finalize`

- Shape: object

<a id="def-cursor"></a>
## `$defs.cursor`

- Shape: object

Exclusive cursor ordered by decoded artifact bytes and increasing version.

<a id="def-history"></a>
## `$defs.history`

- Shape: object

Owner-only review of stored version metadata, including hidden recordings. No payload or retrieval right.
