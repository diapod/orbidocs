# Private Provider Device Cut

Source schema: [`doc/schemas/agora-recovery-device-cut.v1.schema.json`](../../schemas/agora-recovery-device-cut.v1.schema.json)

Prepares or applies an authorized cut of the exact admitted line and vault delegations.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-device-cut.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Preceding authority generation to be cut. |
| [`operation/id`](#field-operation-id) | `yes` | string | Stable operation id for both signing phases and exact retries. |
| [`device/writer/key/id`](#field-device-writer-key-id) | `yes` | string | Exact admitted line writer delegation key to cut. |
| [`device/vault/key/id`](#field-device-vault-key-id) | `yes` | string | Exact admitted vault delegation key to cut. |
| [`challenge`](#field-challenge) | `yes` | unspecified | Null prepares the operation. The provider nonce authorizes its apply phase. |
| [`proofs`](#field-proofs) | `yes` | object | Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs. |
| [`intent/not-after`](#field-intent-not-after) | `yes` | integer | Exclusive provider-clock deadline signed by both owners for this preparation and application. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`owner-proof`](#def-owner-proof) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-device-cut.v1`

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

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

Preceding authority generation to be cut.

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

Stable operation id for both signing phases and exact retries.

<a id="field-device-writer-key-id"></a>
## `device/writer/key/id`

- Required: `yes`
- Shape: string

Exact admitted line writer delegation key to cut.

<a id="field-device-vault-key-id"></a>
## `device/vault/key/id`

- Required: `yes`
- Shape: string

Exact admitted vault delegation key to cut.

<a id="field-challenge"></a>
## `challenge`

- Required: `yes`
- Shape: unspecified

Null prepares the operation. The provider nonce authorizes its apply phase.

<a id="field-proofs"></a>
## `proofs`

- Required: `yes`
- Shape: object

Separate P104 section 7.2 proofs in their fixed owner role domains, over the same JCS body without proofs.

<a id="field-intent-not-after"></a>
## `intent/not-after`

- Required: `yes`
- Shape: integer

Exclusive provider-clock deadline signed by both owners for this preparation and application.

## Definition Semantics

<a id="def-owner-proof"></a>
## `$defs.owner-proof`

- Shape: object
