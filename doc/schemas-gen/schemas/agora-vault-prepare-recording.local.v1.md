# Agora Vault Prepare Recording

Source schema: [`doc/schemas/agora-vault-prepare-recording.local.v1.schema.json`](../../schemas/agora-vault-prepare-recording.local.v1.schema.json)

Prepare an exact signed recording for the expected operator scope.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-vault-prepare-recording.local.v1` |  |
| [`owner/ref`](#field-owner-ref) | `yes` | string |  |
| [`direction`](#field-direction) | `yes` | enum: `inbound`, `outbound` |  |
| [`envelope`](#field-envelope) | `yes` | object | The checked message-envelope.v1 object with the signed Vault V2 profile. Both endpoints additionally validate the MessageEnvelope family. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-vault-prepare-recording.local.v1`

<a id="field-owner-ref"></a>
## `owner/ref`

- Required: `yes`
- Shape: string

<a id="field-direction"></a>
## `direction`

- Required: `yes`
- Shape: enum: `inbound`, `outbound`

<a id="field-envelope"></a>
## `envelope`

- Required: `yes`
- Shape: object

The checked message-envelope.v1 object with the signed Vault V2 profile. Both endpoints additionally validate the MessageEnvelope family.
