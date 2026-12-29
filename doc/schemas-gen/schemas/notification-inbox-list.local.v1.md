# Notification Inbox List v1

Source schema: [`doc/schemas/notification-inbox-list.local.v1.schema.json`](../../schemas/notification-inbox-list.local.v1.schema.json)

One generic inbox walk. The authenticated route selects the recipient and visibility policy.

## Governing Basis

- [`doc/project/40-proposals/057-user-and-operator-notifications.md`](../../project/40-proposals/057-user-and-operator-notifications.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `notification-inbox-list.local.v1` |  |
| [`filter`](#field-filter) | `yes` | enum: `attention`, `unread`, `handled`, `history` |  |
| [`limit`](#field-limit) | `no` | integer |  |
| [`after`](#field-after) | `no` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `notification-inbox-list.local.v1`

<a id="field-filter"></a>
## `filter`

- Required: `yes`
- Shape: enum: `attention`, `unread`, `handled`, `history`

<a id="field-limit"></a>
## `limit`

- Required: `no`
- Shape: integer

<a id="field-after"></a>
## `after`

- Required: `no`
- Shape: string
