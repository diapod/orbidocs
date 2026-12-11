# Recovery Line CAS Request

Source schema: [`doc/schemas/agora-recovery-line-cas.v1.schema.json`](../../schemas/agora-recovery-line-cas.v1.schema.json)

Authorizes one exact snapshot and compares its predecessor at the effect boundary.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recovery-line-cas.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string | Independently pinned provider audience. |
| [`line/id`](#field-line-id) | `yes` | string | Opaque provider-specific line id. |
| [`authority/generation`](#field-authority-generation) | `yes` | integer | Generation of the writer or owner repair authority. |
| [`operation/id`](#field-operation-id) | `yes` | string | Random private operation id, stable across exact retries. |
| [`previous`](#field-previous) | `yes` | unspecified | Exact predecessor of the signed write or acceptance, or null at genesis. |
| [`ciphertext/sha256`](#field-ciphertext-sha256) | `yes` | string | Digest of the submitted bytes. |
| [`snapshot/bytes`](#field-snapshot-bytes) | `yes` | integer | Number of exact ciphertext octets, subject to the provider admission limit. |
| [`lane`](#field-lane) | `yes` | enum: `delegated`, `owner-repair` | Admission lane for this write. |
| [`proof`](#field-proof) | `yes` | object | P104 section 7.2 signature over the canonical record with proof omitted. |
| [`repair/validity`](#field-repair-validity) | `no` | object | Signed interval required for a first owner repair effect. Historical controls may omit it for authenticated readback. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`head`](#def-head) | object | Exact identity of a version in this recovery line. |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "lane": {
      "const": "delegated"
    }
  }
}
```

Then:

```json
{
  "not": {
    "required": [
      "repair/validity"
    ]
  }
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recovery-line-cas.v1`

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

Generation of the writer or owner repair authority.

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

Random private operation id, stable across exact retries.

<a id="field-previous"></a>
## `previous`

- Required: `yes`
- Shape: unspecified

Exact predecessor of the signed write or acceptance, or null at genesis.

<a id="field-ciphertext-sha256"></a>
## `ciphertext/sha256`

- Required: `yes`
- Shape: string

Digest of the submitted bytes.

<a id="field-snapshot-bytes"></a>
## `snapshot/bytes`

- Required: `yes`
- Shape: integer

Number of exact ciphertext octets, subject to the provider admission limit.

<a id="field-lane"></a>
## `lane`

- Required: `yes`
- Shape: enum: `delegated`, `owner-repair`

Admission lane for this write.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

P104 section 7.2 signature over the canonical record with proof omitted.

<a id="field-repair-validity"></a>
## `repair/validity`

- Required: `no`
- Shape: object

Signed interval required for a first owner repair effect. Historical controls may omit it for authenticated readback.

## Definition Semantics

<a id="def-head"></a>
## `$defs.head`

- Shape: object

Exact identity of a version in this recovery line.
