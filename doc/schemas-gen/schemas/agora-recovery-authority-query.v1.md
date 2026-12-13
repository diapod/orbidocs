# Private Recovery Authority Query

Source schema: [`doc/schemas/agora-recovery-authority-query.v1.schema.json`](../../schemas/agora-recovery-authority-query.v1.schema.json)

Owner-authenticated lookup without a previous generation, passport or device key.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-authority-query.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh 32-byte nonce in canonical unpadded base64url. |
| [`query/not-after`](#field-query-not-after) | `yes` | integer | Exclusive provider-clock deadline signed by both owners. |
| [`proofs`](#field-proofs) | `yes` | object | Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`owner-proof`](#def-owner-proof) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-authority-query.v1`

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

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh 32-byte nonce in canonical unpadded base64url.

<a id="field-query-not-after"></a>
## `query/not-after`

- Required: `yes`
- Shape: integer

Exclusive provider-clock deadline signed by both owners.

<a id="field-proofs"></a>
## `proofs`

- Required: `yes`
- Shape: object

Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs.

## Definition Semantics

<a id="def-owner-proof"></a>
## `$defs.owner-proof`

- Shape: object
