# Private Recovery Line History Readback

Source schema: [`doc/schemas/agora-recovery-line-history-readback.v1.schema.json`](../../schemas/agora-recovery-line-history-readback.v1.schema.json)

Provider proof binding the exact owner query to a catalog page or a snapshot commitment. Available snapshot octets follow separately.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-line-history-readback.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`query/sha256`](#field-query-sha256) | `yes` | string | SHA-256 of the exact signed query bytes, including its proof and fresh nonce. |
| [`observed/at`](#field-observed-at) | `yes` | integer | Provider UTC Unix seconds at the read boundary. |
| [`result`](#field-result) | `yes` | unspecified |  |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`head`](#def-head) | object | Exact identity of a version in this recovery line. |
| [`accepted`](#def-accepted) | object | Immutable acceptance fact. Its time and bytes remain stable across exact retry. |
| [`entry`](#def-entry) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-line-history-readback.v1`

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

<a id="field-query-sha256"></a>
## `query/sha256`

- Required: `yes`
- Shape: string

SHA-256 of the exact signed query bytes, including its proof and fresh nonce.

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: integer

Provider UTC Unix seconds at the read boundary.

<a id="field-result"></a>
## `result`

- Required: `yes`
- Shape: unspecified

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

<a id="def-entry"></a>
## `$defs.entry`

- Shape: object
