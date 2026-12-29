# Key Agreement Revocation

Source schema: [`doc/schemas/key-agreement-revocation.v1.schema.json`](../../schemas/key-agreement-revocation.v1.schema.json)

Terminally revokes one agreement key in the signed subject and purpose scope.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `key-agreement-revocation.v1` | Versioned record family. |
| [`subject`](#field-subject) | `yes` | string | Role-prefixed composite signing subject. |
| [`purpose`](#field-purpose) | `yes` | string | Single agreement purpose within the subject scope. |
| [`generation`](#field-generation) | `yes` | integer | Signed provenance: generation of the authenticated binding used to revoke. Revocation covers all renewals of this key. |
| [`key/id`](#field-key-id) | `yes` | string | Content identifier of the agreement descriptor. |
| [`suite`](#field-suite) | `yes` | string | Agreement suite of the revoked key. |
| [`effective-at`](#field-effective-at) | `yes` | string | Inclusive instant when the key becomes revoked. |
| [`proof`](#field-proof) | `yes` | object | Composite signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `key-agreement-revocation.v1`

Versioned record family.

<a id="field-subject"></a>
## `subject`

- Required: `yes`
- Shape: string

Role-prefixed composite signing subject.

<a id="field-purpose"></a>
## `purpose`

- Required: `yes`
- Shape: string

Single agreement purpose within the subject scope.

<a id="field-generation"></a>
## `generation`

- Required: `yes`
- Shape: integer

Signed provenance: generation of the authenticated binding used to revoke. Revocation covers all renewals of this key.

<a id="field-key-id"></a>
## `key/id`

- Required: `yes`
- Shape: string

Content identifier of the agreement descriptor.

<a id="field-suite"></a>
## `suite`

- Required: `yes`
- Shape: string

Agreement suite of the revoked key.

<a id="field-effective-at"></a>
## `effective-at`

- Required: `yes`
- Shape: string

Inclusive instant when the key becomes revoked.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

Composite signature over the canonical record with proof omitted.
