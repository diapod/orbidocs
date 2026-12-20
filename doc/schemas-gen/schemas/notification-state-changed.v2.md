# Notification State Changed v2

Source schema: [`doc/schemas/notification-state-changed.v2.schema.json`](../../schemas/notification-state-changed.v2.schema.json)

Count-free SSE invalidation for one generic notification audience. Refresh the authorized inbox. No notice ID, count, reason, content or action is disclosed.

## Governing Basis

- [`doc/project/40-proposals/057-user-and-operator-notifications.md`](../../project/40-proposals/057-user-and-operator-notifications.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `notification-state-changed.v2` |  |
| [`recipient/class`](#field-recipient-class) | `yes` | enum: `operator`, `user`, `pod-user`, `role` |  |
| [`recipient/id`](#field-recipient-id) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `notification-state-changed.v2`

<a id="field-recipient-class"></a>
## `recipient/class`

- Required: `yes`
- Shape: enum: `operator`, `user`, `pod-user`, `role`

<a id="field-recipient-id"></a>
## `recipient/id`

- Required: `yes`
- Shape: string
