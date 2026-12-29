# Private Agora Recording Read Pointer

Source schema: [`doc/schemas/agora-recording-read-pointer.v1.schema.json`](../../schemas/agora-recording-read-pointer.v1.schema.json)

The Vault owner signs one accepted recording version and its recipient wrap information for an independently scoped grantee. The pointer travels inside a recipient-encrypted P059 capsule.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recording-read-pointer.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | ref: `#/$defs/key` | Independently pinned provider signing key. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque line of the Vault owner who issued the read grant. |
| [`vault/subject`](#field-vault-subject) | `yes` | ref: `#/$defs/partition` | Source partition of the granted artifact. |
| [`grantee/subject`](#field-grantee-subject) | `yes` | ref: `#/$defs/partition` | Reader access partition of the accepted grant. |
| [`artifact/id`](#field-artifact-id) | `yes` | string | Opaque artifact address in the source partition. |
| [`first/sha256`](#field-first-sha256) | `yes` | ref: `#/$defs/digest` | Exact accepted bytes of version 1. |
| [`content/sha256`](#field-content-sha256) | `yes` | ref: `#/$defs/digest` | Immutable encrypted content commitment. |
| [`grant/revision`](#field-grant-revision) | `yes` | ref: `#/$defs/version` | Revision of the exact accepted read grant. |
| [`grant/sha256`](#field-grant-sha256) | `yes` | ref: `#/$defs/digest` | Digest of the owner request covered by the provider acceptance. |
| [`version`](#field-version) | `yes` | ref: `#/$defs/version` | Version reached by the accepted grant and named by the wrap. |
| [`entry/sha256`](#field-entry-sha256) | `yes` | ref: `#/$defs/digest` | Exact bytes at the accepted grant ceiling. |
| [`recipient/role`](#field-recipient-role) | `yes` | enum: `participant`, `nym` | Role of the locally recoverable agreement key. |
| [`recipient/key/id`](#field-recipient-key-id) | `yes` | ref: `#/$defs/key` | Expected agreement key for this wrap. |
| [`recipient/key/index`](#field-recipient-key-index) | `yes` | integer | P059 derivation index for the agreement key. |
| [`recipient/hint`](#field-recipient-hint) | `yes` | string | Unpadded base64url encoding of the 16-byte wrap hint. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`key`](#def-key) | string | Canonical descriptor key identifier. |
| [`partition`](#def-partition) | string | Opaque provider-scoped partition. |
| [`digest`](#def-digest) | string | SHA-256 digest encoded as unpadded base64url. |
| [`version`](#def-version) | integer |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recording-read-pointer.v1`

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: ref: `#/$defs/key`

Independently pinned provider signing key.

<a id="field-line-id"></a>
## `line/id`

- Required: `yes`
- Shape: string

Opaque line of the Vault owner who issued the read grant.

<a id="field-vault-subject"></a>
## `vault/subject`

- Required: `yes`
- Shape: ref: `#/$defs/partition`

Source partition of the granted artifact.

<a id="field-grantee-subject"></a>
## `grantee/subject`

- Required: `yes`
- Shape: ref: `#/$defs/partition`

Reader access partition of the accepted grant.

<a id="field-artifact-id"></a>
## `artifact/id`

- Required: `yes`
- Shape: string

Opaque artifact address in the source partition.

<a id="field-first-sha256"></a>
## `first/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Exact accepted bytes of version 1.

<a id="field-content-sha256"></a>
## `content/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Immutable encrypted content commitment.

<a id="field-grant-revision"></a>
## `grant/revision`

- Required: `yes`
- Shape: ref: `#/$defs/version`

Revision of the exact accepted read grant.

<a id="field-grant-sha256"></a>
## `grant/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Digest of the owner request covered by the provider acceptance.

<a id="field-version"></a>
## `version`

- Required: `yes`
- Shape: ref: `#/$defs/version`

Version reached by the accepted grant and named by the wrap.

<a id="field-entry-sha256"></a>
## `entry/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Exact bytes at the accepted grant ceiling.

<a id="field-recipient-role"></a>
## `recipient/role`

- Required: `yes`
- Shape: enum: `participant`, `nym`

Role of the locally recoverable agreement key.

<a id="field-recipient-key-id"></a>
## `recipient/key/id`

- Required: `yes`
- Shape: ref: `#/$defs/key`

Expected agreement key for this wrap.

<a id="field-recipient-key-index"></a>
## `recipient/key/index`

- Required: `yes`
- Shape: integer

P059 derivation index for the agreement key.

<a id="field-recipient-hint"></a>
## `recipient/hint`

- Required: `yes`
- Shape: string

Unpadded base64url encoding of the 16-byte wrap hint.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

## Definition Semantics

<a id="def-key"></a>
## `$defs.key`

- Shape: string

Canonical descriptor key identifier.

<a id="def-partition"></a>
## `$defs.partition`

- Shape: string

Opaque provider-scoped partition.

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

SHA-256 digest encoded as unpadded base64url.

<a id="def-version"></a>
## `$defs.version`

- Shape: integer
