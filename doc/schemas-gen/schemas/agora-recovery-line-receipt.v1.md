# Recovery Line Receipt

Source schema: [`doc/schemas/agora-recovery-line-receipt.v1.schema.json`](../../schemas/agora-recovery-line-receipt.v1.schema.json)

Provider signature for an exact acceptance fact durably committed with the snapshot.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-line-receipt.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`accepted`](#field-accepted) | `yes` | ref: `#/$defs/accepted` |  |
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
- Shape: const: `agora-recovery-line-receipt.v1`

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

<a id="field-accepted"></a>
## `accepted`

- Required: `yes`
- Shape: ref: `#/$defs/accepted`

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
