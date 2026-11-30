# Key Agreement Binding

Source schema: [`doc/schemas/key-agreement-binding.v1.schema.json`](../../schemas/key-agreement-binding.v1.schema.json)

Authorizes one agreement key for a scoped subject, purpose and interval.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `key-agreement-binding.v1` | Versioned record family. |
| [`subject`](#field-subject) | `yes` | string | Role-prefixed composite signing subject. |
| [`purpose`](#field-purpose) | `yes` | string | Single agreement purpose within the subject scope. |
| [`generation`](#field-generation) | `yes` | integer | Ordinal of the binding in the scoped stream. |
| [`key/id`](#field-key-id) | `yes` | string | Content identifier of the agreement descriptor. |
| [`key/descriptor`](#field-key-descriptor) | `yes` | ref: `key-descriptor.v1.schema.json` | Complete public agreement descriptor. |
| [`not-before`](#field-not-before) | `yes` | string | Inclusive beginning of validity. |
| [`not-after`](#field-not-after) | `yes` | string | Exclusive end of validity. |
| [`supersedes`](#field-supersedes) | `no` | string | Agreement key identifier in the preceding generation. |
| [`proof`](#field-proof) | `yes` | object | Composite signature over the canonical record with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `key-agreement-binding.v1`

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

Ordinal of the binding in the scoped stream.

<a id="field-key-id"></a>
## `key/id`

- Required: `yes`
- Shape: string

Content identifier of the agreement descriptor.

<a id="field-key-descriptor"></a>
## `key/descriptor`

- Required: `yes`
- Shape: ref: `key-descriptor.v1.schema.json`

Complete public agreement descriptor.

<a id="field-not-before"></a>
## `not-before`

- Required: `yes`
- Shape: string

Inclusive beginning of validity.

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: string

Exclusive end of validity.

<a id="field-supersedes"></a>
## `supersedes`

- Required: `no`
- Shape: string

Agreement key identifier in the preceding generation.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object

Composite signature over the canonical record with proof omitted.
