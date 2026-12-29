# P059 Credential Expiry

Source schema: [`doc/schemas/p059-credential-expiry.local.v1.schema.json`](../../schemas/p059-credential-expiry.local.v1.schema.json)

Operator-local diagnostic over installed intervals and verified local facts.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `p059-credential-expiry.local.v1` |  |
| [`participant/binding`](#field-participant-binding) | `yes` | ref: `#/$defs/observation` |  |
| [`provider/delegation`](#field-provider-delegation) | `yes` | ref: `#/$defs/observation` |  |
| [`recording/owner-binding`](#field-recording-owner-binding) | `yes` | ref: `#/$defs/observation` |  |
| [`vault/passport`](#field-vault-passport) | `yes` | object | A short-lived passport is acquired by its owning operation. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`observation`](#def-observation) | object |  |
| [`interval`](#def-interval) | object | The start is inclusive. The end is exclusive. The renewal window opens at two thirds of the interval, rounded up to the credential's clock precision. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `p059-credential-expiry.local.v1`

<a id="field-participant-binding"></a>
## `participant/binding`

- Required: `yes`
- Shape: ref: `#/$defs/observation`

<a id="field-provider-delegation"></a>
## `provider/delegation`

- Required: `yes`
- Shape: ref: `#/$defs/observation`

<a id="field-recording-owner-binding"></a>
## `recording/owner-binding`

- Required: `yes`
- Shape: ref: `#/$defs/observation`

<a id="field-vault-passport"></a>
## `vault/passport`

- Required: `yes`
- Shape: object

A short-lived passport is acquired by its owning operation.

## Definition Semantics

<a id="def-observation"></a>
## `$defs.observation`

- Shape: object

<a id="def-interval"></a>
## `$defs.interval`

- Shape: object

The start is inclusive. The end is exclusive. The renewal window opens at two thirds of the interval, rounded up to the credential's clock precision.
