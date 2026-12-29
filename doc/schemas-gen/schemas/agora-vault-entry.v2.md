# Versioned Encrypted Agora Vault Artifact

Source schema: [`doc/schemas/agora-vault-entry.v2.schema.json`](../../schemas/agora-vault-entry.v2.schema.json)

Exact encrypted artifact version with an anchored content block and replaceable per-recipient wraps.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-entry.v2` |  |
| [`artifact/id`](#field-artifact-id) | `yes` | ref: `#/$defs/artifact` |  |
| [`artifact/kind`](#field-artifact-kind) | `yes` | string |  |
| [`version`](#field-version) | `yes` | integer |  |
| [`previous/sha256`](#field-previous-sha256) | `yes` | unspecified | Null at version one, otherwise the digest of the exact preceding stored entry. |
| [`content/sha256`](#field-content-sha256) | `yes` | ref: `#/$defs/digest` | Digest of the JCS object holding the derived AAD and immutable content block. |
| [`content`](#field-content) | `yes` | object |  |
| [`wraps`](#field-wraps) | `yes` | array |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`wrap`](#def-wrap) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-entry.v2`

<a id="field-artifact-id"></a>
## `artifact/id`

- Required: `yes`
- Shape: ref: `#/$defs/artifact`

<a id="field-artifact-kind"></a>
## `artifact/kind`

- Required: `yes`
- Shape: string

<a id="field-version"></a>
## `version`

- Required: `yes`
- Shape: integer

<a id="field-previous-sha256"></a>
## `previous/sha256`

- Required: `yes`
- Shape: unspecified

Null at version one, otherwise the digest of the exact preceding stored entry.

<a id="field-content-sha256"></a>
## `content/sha256`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

Digest of the JCS object holding the derived AAD and immutable content block.

<a id="field-content"></a>
## `content`

- Required: `yes`
- Shape: object

<a id="field-wraps"></a>
## `wraps`

- Required: `yes`
- Shape: array

## Definition Semantics

<a id="def-artifact"></a>
## `$defs.artifact`

- Shape: string

Opaque v2 artifact identifier with a canonical 32-byte base64url value.

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

SHA-256 and an unpadded canonical base64url digest.

<a id="def-wrap"></a>
## `$defs.wrap`

- Shape: object
