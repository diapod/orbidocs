# Private Provider Device Renewal Receipt

Source schema: [`doc/schemas/agora-recovery-device-renewal-receipt.v1.schema.json`](../../schemas/agora-recovery-device-renewal-receipt.v1.schema.json)

Provider-signed historical acceptance for the committed operation and the exact canonical owner intent.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-device-renewal-receipt.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`operation/id`](#field-operation-id) | `yes` | string | Stable operation id for exact renewal and receipt readback. |
| [`intent/sha256`](#field-intent-sha256) | `yes` | string | SHA-256 of the JCS owner intent with proofs omitted. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | The newly installed generation, exactly one above the expected generation. |
| [`accepted/at`](#field-accepted-at) | `yes` | integer | Provider-clock time of the durable renewal. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-device-renewal-receipt.v1`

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

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

Stable operation id for exact renewal and receipt readback.

<a id="field-intent-sha256"></a>
## `intent/sha256`

- Required: `yes`
- Shape: string

SHA-256 of the JCS owner intent with proofs omitted.

<a id="field-authority-generation"></a>
## `authority/generation`

- Required: `yes`
- Shape: integer

The newly installed generation, exactly one above the expected generation.

<a id="field-accepted-at"></a>
## `accepted/at`

- Required: `yes`
- Shape: integer

Provider-clock time of the durable renewal.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.
