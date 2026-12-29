# Federation Guardian Enrollment

Source schema: [`doc/schemas/federation-guardian-enrollment.v1.schema.json`](../../schemas/federation-guardian-enrollment.v1.schema.json)

Structural ingress. The identity reader checks the invitation, embedded descriptor CID and both proof components. Enrollment proves control of the key.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `federation-guardian-enrollment.v1` |  |
| [`federation-id`](#field-federation-id) | `yes` | string |  |
| [`genesis-ceremony-id`](#field-genesis-ceremony-id) | `yes` | string |  |
| [`invitation-digest`](#field-invitation-digest) | `yes` | string |  |
| [`key/id`](#field-key-id) | `yes` | string |  |
| [`key/descriptor`](#field-key-descriptor) | `yes` | ref: `key-descriptor.v1.schema.json` |  |
| [`key/backend`](#field-key-backend) | `yes` | object |  |
| [`participant-id`](#field-participant-id) | `yes` | string |  |
| [`display-name`](#field-display-name) | `yes` | string |  |
| [`created-at`](#field-created-at) | `yes` | string |  |
| [`proof`](#field-proof) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `federation-guardian-enrollment.v1`

<a id="field-federation-id"></a>
## `federation-id`

- Required: `yes`
- Shape: string

<a id="field-genesis-ceremony-id"></a>
## `genesis-ceremony-id`

- Required: `yes`
- Shape: string

<a id="field-invitation-digest"></a>
## `invitation-digest`

- Required: `yes`
- Shape: string

<a id="field-key-id"></a>
## `key/id`

- Required: `yes`
- Shape: string

<a id="field-key-descriptor"></a>
## `key/descriptor`

- Required: `yes`
- Shape: ref: `key-descriptor.v1.schema.json`

<a id="field-key-backend"></a>
## `key/backend`

- Required: `yes`
- Shape: object

<a id="field-participant-id"></a>
## `participant-id`

- Required: `yes`
- Shape: string

<a id="field-display-name"></a>
## `display-name`

- Required: `yes`
- Shape: string

<a id="field-created-at"></a>
## `created-at`

- Required: `yes`
- Shape: string

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: object
