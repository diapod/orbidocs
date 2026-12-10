# Private Provider Device Renewal

Source schema: [`doc/schemas/agora-recovery-device-renewal.v1.schema.json`](../../schemas/agora-recovery-device-renewal.v1.schema.json)

Both ceremonial owners approve a new validity interval for the exact existing pair, generation and accepted head.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-device-renewal.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`vault/operations`](#field-vault-operations) | `no` | array | Owner-approved Vault operations for the generation, in put, list, get, delete order. Empty grants no Vault operations. Omission represents a historical or initial generation without an owner-approved operation set. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`operation/id`](#field-operation-id) | `yes` | string | Stable operation id for exact renewal and receipt readback. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Expected currently registered authority generation. |
| [`device/writer/key/id`](#field-device-writer-key-id) | `yes` | string | Exact existing delegated line writer. |
| [`device/vault/key/id`](#field-device-vault-key-id) | `yes` | string | Exact existing delegated Vault access key. |
| [`head`](#field-head) | `yes` | unspecified | Exact accepted head named by both ceremonial owners, or null for an empty line. |
| [`previous/valid-from`](#field-previous-valid-from) | `yes` | integer | Inclusive start of the existing delegation. |
| [`previous/valid-until`](#field-previous-valid-until) | `yes` | integer | Exclusive end of the existing delegation. |
| [`valid/from`](#field-valid-from) | `yes` | integer | Inclusive start of the proposed pair validity. |
| [`valid/until`](#field-valid-until) | `yes` | integer | Exclusive end of the proposed pair validity. |
| [`intent/not-after`](#field-intent-not-after) | `yes` | integer | Exclusive provider-clock deadline for a new renewal effect. |
| [`proofs`](#field-proofs) | `yes` | object | Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`owner-proof`](#def-owner-proof) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-device-renewal.v1`

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: string

Independently pinned provider audience.

<a id="field-vault-operations"></a>
## `vault/operations`

- Required: `no`
- Shape: array

Owner-approved Vault operations for the generation, in put, list, get, delete order. Empty grants no Vault operations. Omission represents a historical or initial generation without an owner-approved operation set.

<a id="field-line-id"></a>
## `line/id`

- Required: `yes`
- Shape: string

Opaque provider-specific line id.

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

Stable operation id for exact renewal and receipt readback.

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

Expected currently registered authority generation.

<a id="field-device-writer-key-id"></a>
## `device/writer/key/id`

- Required: `yes`
- Shape: string

Exact existing delegated line writer.

<a id="field-device-vault-key-id"></a>
## `device/vault/key/id`

- Required: `yes`
- Shape: string

Exact existing delegated Vault access key.

<a id="field-head"></a>
## `head`

- Required: `yes`
- Shape: unspecified

Exact accepted head named by both ceremonial owners, or null for an empty line.

<a id="field-previous-valid-from"></a>
## `previous/valid-from`

- Required: `yes`
- Shape: integer

Inclusive start of the existing delegation.

<a id="field-previous-valid-until"></a>
## `previous/valid-until`

- Required: `yes`
- Shape: integer

Exclusive end of the existing delegation.

<a id="field-valid-from"></a>
## `valid/from`

- Required: `yes`
- Shape: integer

Inclusive start of the proposed pair validity.

<a id="field-valid-until"></a>
## `valid/until`

- Required: `yes`
- Shape: integer

Exclusive end of the proposed pair validity.

<a id="field-intent-not-after"></a>
## `intent/not-after`

- Required: `yes`
- Shape: integer

Exclusive provider-clock deadline for a new renewal effect.

<a id="field-proofs"></a>
## `proofs`

- Required: `yes`
- Shape: object

Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs.

## Definition Semantics

<a id="def-owner-proof"></a>
## `$defs.owner-proof`

- Shape: object
