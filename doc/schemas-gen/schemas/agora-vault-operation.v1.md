# Private Agora Vault Operation Proof

Source schema: [`doc/schemas/agora-vault-operation.v1.schema.json`](../../schemas/agora-vault-operation.v1.schema.json)

The current Vault delegate signs the exact passport digest, TLS connection binding and operation selector. PUT additionally authenticates the attached entry bytes.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-operation.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`passport/sha256`](#field-passport-sha256) | `yes` | ref: `#/$defs/digest` | Digest of the exact signed passport bytes supplied with the operation. |
| [`channel/binding`](#field-channel-binding) | `yes` | string | Unpadded base64url encoding of the 32-byte private Vault TLS exporter for this connection. |
| [`action`](#field-action) | `yes` | unspecified | A single closed operation selector. Lists use a bounded page and a cursor scoped to the verified partition. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`version`](#def-version) | integer |  |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`cursor`](#def-cursor) | object |  |
| [`put`](#def-put) | object |  |
| [`list`](#def-list) | object |  |
| [`get`](#def-get) | object |  |
| [`delete`](#def-delete) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-operation.v1`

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

<a id="field-passport-sha256"></a>
## `passport/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Digest of the exact signed passport bytes supplied with the operation.

<a id="field-channel-binding"></a>
## `channel/binding`

- Required: `yes`
- Shape: string

Unpadded base64url encoding of the 32-byte private Vault TLS exporter for this connection.

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: unspecified

A single closed operation selector. Lists use a bounded page and a cursor scoped to the verified partition.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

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

<a id="def-cursor"></a>
## `$defs.cursor`

- Shape: object

<a id="def-put"></a>
## `$defs.put`

- Shape: object

<a id="def-list"></a>
## `$defs.list`

- Shape: object

<a id="def-get"></a>
## `$defs.get`

- Shape: object

<a id="def-delete"></a>
## `$defs.delete`

- Shape: object
