# Local Operator Recording Deletion Request

Source schema: [`doc/schemas/agora-recording-delete.local.v1.schema.json`](../../schemas/agora-recording-delete.local.v1.schema.json)

Hide the exact current recording in a scoped private Vault. The provider checks the device delegation and visibility revision at commit.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-recording-delete.local.v1` |  |
| [`provider/key/id`](#field-provider-key-id) | `yes` | string |  |
| [`vault/subject`](#field-vault-subject) | `yes` | string |  |
| [`artifact/id`](#field-artifact-id) | `yes` | string |  |
| [`version`](#field-version) | `yes` | integer |  |
| [`head/sha256`](#field-head-sha256) | `yes` | string |  |
| [`live/revision`](#field-live-revision) | `yes` | integer |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-recording-delete.local.v1`

<a id="field-provider-key-id"></a>
## `provider/key/id`

- Required: `yes`
- Shape: string

<a id="field-vault-subject"></a>
## `vault/subject`

- Required: `yes`
- Shape: string

<a id="field-artifact-id"></a>
## `artifact/id`

- Required: `yes`
- Shape: string

<a id="field-version"></a>
## `version`

- Required: `yes`
- Shape: integer

<a id="field-head-sha256"></a>
## `head/sha256`

- Required: `yes`
- Shape: string

<a id="field-live-revision"></a>
## `live/revision`

- Required: `yes`
- Shape: integer
