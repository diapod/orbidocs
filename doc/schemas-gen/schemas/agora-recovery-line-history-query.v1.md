# Private Recovery Line History Query

Source schema: [`doc/schemas/agora-recovery-line-history-query.v1.schema.json`](../../schemas/agora-recovery-line-history-query.v1.schema.json)

A line-owner challenge bound to the current authority generation and exact head, selecting a catalog page or one snapshot.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-line-history-query.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Authority generation admitted for the read. |
| [`head`](#field-head) | `yes` | unspecified |  |
| [`nonce`](#field-nonce) | `yes` | string | Fresh unpadded base64url challenge containing 32 bytes. |
| [`query/not-after`](#field-query-not-after) | `yes` | integer | Exclusive expiry as UTC Unix seconds. |
| [`selector`](#field-selector) | `yes` | unspecified |  |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`head`](#def-head) | object | Exact identity of a version in this recovery line. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-line-history-query.v1`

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

Authority generation admitted for the read.

<a id="field-head"></a>
## `head`

- Required: `yes`
- Shape: unspecified

<a id="field-nonce"></a>
## `nonce`

- Required: `yes`
- Shape: string

Fresh unpadded base64url challenge containing 32 bytes.

<a id="field-query-not-after"></a>
## `query/not-after`

- Required: `yes`
- Shape: integer

Exclusive expiry as UTC Unix seconds.

<a id="field-selector"></a>
## `selector`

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
