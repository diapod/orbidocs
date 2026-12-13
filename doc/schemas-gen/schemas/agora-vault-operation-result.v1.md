# Authenticated Private Vault Operation Result

Source schema: [`doc/schemas/agora-vault-operation-result.v1.schema.json`](../../schemas/agora-vault-operation-result.v1.schema.json)

A result sent over the same pinned connection that carried the exact operation proof. Only a successful GET includes an entry attachment.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`artifact`](#def-artifact) | string | Opaque v2 artifact identifier with a canonical 32-byte base64url value. |
| [`version`](#def-version) | integer |  |
| [`digest`](#def-digest) | string | SHA-256 and an unpadded canonical base64url digest. |
| [`cursor`](#def-cursor) | object |  |
| [`entry`](#def-entry) | object |  |
| [`selected`](#def-selected) | object |  |
| [`list`](#def-list) | object |  |
| [`delete`](#def-delete) | object |  |
| [`failure`](#def-failure) | object |  |
| [`put`](#def-put) | object |  |
| [`accepted`](#def-accepted) | object |  |
## Field Semantics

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

<a id="def-entry"></a>
## `$defs.entry`

- Shape: object

<a id="def-selected"></a>
## `$defs.selected`

- Shape: object

<a id="def-list"></a>
## `$defs.list`

- Shape: object

<a id="def-delete"></a>
## `$defs.delete`

- Shape: object

<a id="def-failure"></a>
## `$defs.failure`

- Shape: object

<a id="def-put"></a>
## `$defs.put`

- Shape: object

<a id="def-accepted"></a>
## `$defs.accepted`

- Shape: object
