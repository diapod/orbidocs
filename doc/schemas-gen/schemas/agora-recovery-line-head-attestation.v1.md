# Recovery Line Head Attestation

Source schema: [`doc/schemas/agora-recovery-line-head-attestation.v1.schema.json`](../../schemas/agora-recovery-line-head-attestation.v1.schema.json)

Provider response binding the client's fresh challenge to the exact observed current head.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-line-head-attestation.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Current provider authority at the observed head. |
| [`nonce`](#field-nonce) | `yes` | string | Fresh unpadded base64url challenge containing 32 bytes. |
| [`observed/at`](#field-observed-at) | `yes` | integer | Provider UTC Unix seconds at the read boundary. |
| [`accepted`](#field-accepted) | `yes` | unspecified | Current acceptance fact, null exactly when the line is empty. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`head`](#def-head) | object | Exact identity of a version in this recovery line. |
| [`accepted`](#def-accepted) | object | Immutable acceptance fact. Its time and bytes remain stable across exact retry. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-line-head-attestation.v1`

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

Current provider authority at the observed head.

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh unpadded base64url challenge containing 32 bytes.

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: integer

Provider UTC Unix seconds at the read boundary.

<a id="field-accepted"></a>
## `accepted`

- Required: `yes`
- Shape: unspecified

Current acceptance fact, null exactly when the line is empty.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

## Definition Semantics

<a id="def-head"></a>
## `$defs.head`

- Shape: object

Exact identity of a version in this recovery line.

<a id="def-accepted"></a>
## `$defs.accepted`

- Shape: object

Immutable acceptance fact. Its time and bytes remain stable across exact retry.
