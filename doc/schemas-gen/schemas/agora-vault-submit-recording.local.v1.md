# Agora Vault Submit Recording

Source schema: [`doc/schemas/agora-vault-submit-recording.local.v1.schema.json`](../../schemas/agora-vault-submit-recording.local.v1.schema.json)

Submit previously prepared bytes or first reconcile the exact version when an earlier effect is possible.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-submit-recording.local.v1` |  |
| [`attempt`](#field-attempt) | `yes` | enum: `first-disclosure`, `reconcile` |  |
| [`prepared`](#field-prepared) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-submit-recording.local.v1`

<a id="field-attempt"></a>
## `attempt`

- Required: `yes`
- Shape: enum: `first-disclosure`, `reconcile`

<a id="field-prepared"></a>
## `prepared`

- Required: `yes`
- Shape: object
