# Private Provider Device Successor Response

Source schema: [`doc/schemas/agora-recovery-device-successor-response.v1.schema.json`](../../schemas/agora-recovery-device-successor-response.v1.schema.json)

Provider proof of a pending challenge or committed successor.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-device-successor-response.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`vault/operations`](#field-vault-operations) | `no` | array | Owner-approved Vault operations for the generation, in put, list, get, delete order. Empty grants no Vault operations. Omission represents a historical or initial generation without an owner-approved operation set. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Cut generation from which the successor can be installed. |
| [`operation/id`](#field-operation-id) | `yes` | string | Stable operation id for both signing phases and exact retries. |
| [`device/writer/key/id`](#field-device-writer-key-id) | `yes` | string | New line writer key. |
| [`device/vault/key/id`](#field-device-vault-key-id) | `yes` | string | New Vault access key. |
| [`challenge`](#field-challenge) | `yes` | string | Exact provider-issued successor nonce. |
| [`intent/not-after`](#field-intent-not-after) | `yes` | integer | Exclusive provider-clock deadline signed by both owners for this preparation and application. |
| [`result`](#field-result) | `yes` | unspecified | An issued challenge or immutable successor acceptance. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`head`](#field-head) | `yes` | unspecified | Exact head in the cut generation, or null for an empty line. |
| [`valid/from`](#field-valid-from) | `yes` | integer | Provider-clock validity bound of the installed pair. |
| [`valid/until`](#field-valid-until) | `yes` | integer | Provider-clock validity bound of the installed pair. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`challenge`](#def-challenge) | object |  |
| [`installed`](#def-installed) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-device-successor-response.v1`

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

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

Cut generation from which the successor can be installed.

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

Stable operation id for both signing phases and exact retries.

<a id="field-device-writer-key-id"></a>
## `device/writer/key/id`

- Required: `yes`
- Shape: string

New line writer key.

<a id="field-device-vault-key-id"></a>
## `device/vault/key/id`

- Required: `yes`
- Shape: string

New Vault access key.

<a id="field-challenge"></a>
## `challenge`

- Required: `yes`
- Shape: string

Exact provider-issued successor nonce.

<a id="field-intent-not-after"></a>
## `intent/not-after`

- Required: `yes`
- Shape: integer

Exclusive provider-clock deadline signed by both owners for this preparation and application.

<a id="field-result"></a>
## `result`

- Required: `yes`
- Shape: unspecified

An issued challenge or immutable successor acceptance.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

<a id="field-head"></a>
## `head`

- Required: `yes`
- Shape: unspecified

Exact head in the cut generation, or null for an empty line.

<a id="field-valid-from"></a>
## `valid/from`

- Required: `yes`
- Shape: integer

Provider-clock validity bound of the installed pair.

<a id="field-valid-until"></a>
## `valid/until`

- Required: `yes`
- Shape: integer

Provider-clock validity bound of the installed pair.

## Definition Semantics

<a id="def-challenge"></a>
## `$defs.challenge`

- Shape: object

<a id="def-installed"></a>
## `$defs.installed`

- Shape: object
