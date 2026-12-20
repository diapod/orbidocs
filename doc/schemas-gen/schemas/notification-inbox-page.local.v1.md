# Notification Inbox Page v1

Source schema: [`doc/schemas/notification-inbox-page.local.v1.schema.json`](../../schemas/notification-inbox-page.local.v1.schema.json)

Bounded projection of one complete authorized generic inbox partition. Action references confer no authority.

## Governing Basis

- [`doc/project/40-proposals/057-user-and-operator-notifications.md`](../../project/40-proposals/057-user-and-operator-notifications.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `notification-inbox-page.local.v1` |  |
| [`observed/at`](#field-observed-at) | `yes` | string |  |
| [`rows`](#field-rows) | `yes` | array |  |
| [`unread`](#field-unread) | `yes` | unspecified |  |
| [`next/after`](#field-next-after) | `no` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `notification-inbox-page.local.v1`

<a id="field-observed-at"></a>
## `observed/at`

- Required: `yes`
- Shape: string

<a id="field-rows"></a>
## `rows`

- Required: `yes`
- Shape: array

<a id="field-unread"></a>
## `unread`

- Required: `yes`
- Shape: unspecified

<a id="field-next-after"></a>
## `next/after`

- Required: `no`
- Shape: string
