# Messaging Archive Command

Source schema: [`doc/schemas/messaging-archive-command.local.v1.schema.json`](../../schemas/messaging-archive-command.local.v1.schema.json)

Explicit local operation on the archive of the active restore. The host supplies the authenticated participant and archive source.

## Governing Basis

- [`doc/project/60-solutions/027-messaging-middleware/027-messaging-middleware.md#restored-conversation-archive`](../../project/60-solutions/027-messaging-middleware/027-messaging-middleware.md#restored-conversation-archive)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `messaging-archive-command.local.v1` |  |
| [`passphrase`](#field-passphrase) | `yes` | string |  |
| [`operation`](#field-operation) | `yes` | unspecified |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-archive-command.local.v1`

<a id="field-passphrase"></a>
## `passphrase`

- Required: `yes`
- Shape: string

<a id="field-operation"></a>
## `operation`

- Required: `yes`
- Shape: unspecified
