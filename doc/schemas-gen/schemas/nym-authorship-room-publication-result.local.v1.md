# Nym-authorship-room-publication-result.local.v1

Source schema: [`doc/schemas/nym-authorship-room-publication-result.local.v1.schema.json`](../../schemas/nym-authorship-room-publication-result.local.v1.schema.json)

The local Matrix handoff, withdrawal, transport result or authenticated admission observations for its relays.

## Governing Basis

- [`doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`](../../project/40-proposals/035-agora-topic-addressed-record-relay.md)

## Project Lineage

### Requirements

- [`doc/project/50-requirements/requirements-006-node-networking-mvp.md`](../../project/50-requirements/requirements-006-node-networking-mvp.md)
- [`doc/project/50-requirements/requirements-010-middleware-executor.md`](../../project/50-requirements/requirements-010-middleware-executor.md)
- [`doc/project/50-requirements/requirements-011-dator-arca-contracts.md`](../../project/50-requirements/requirements-011-dator-arca-contracts.md)

### Stories

- [`doc/project/30-stories/story-001-swarm-node-onboarding.md`](../../project/30-stories/story-001-swarm-node-onboarding.md)
- [`doc/project/30-stories/story-004-pod-client-onboarding.md`](../../project/30-stories/story-004-pod-client-onboarding.md)
- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)
- [`doc/project/30-stories/story-006-buyer-node-components.md`](../../project/30-stories/story-006-buyer-node-components.md)
- [`doc/project/30-stories/story-006-voluntary-swarm-exchange.md`](../../project/30-stories/story-006-voluntary-swarm-exchange.md)
- [`doc/project/30-stories/story-007-settlement-capable-node.md`](../../project/30-stories/story-007-settlement-capable-node.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-room-publication-result.local.v1` |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`record/id`](#field-record-id) | `yes` | string |  |
| [`room/binding`](#field-room-binding) | `yes` | string |  |
| [`state`](#field-state) | `yes` | enum: `handed-off`, `transport`, `admission`, `withdrawn`, `not-started`, `window-closed`, `refused`, `reconciliation-required`, `unavailable` |  |
| [`delivery/id`](#field-delivery-id) | `no` | string |  |
| [`delivery/status`](#field-delivery-status) | `no` | enum: `accepted`, `running`, `succeeded`, `partial`, `failed-retryable`, `failed-permanent`, `expired` |  |
| [`matrix/event-id`](#field-matrix-event-id) | `no` | string |  |
| [`destinations`](#field-destinations) | `no` | array |  |
| [`admission/any-confirmed`](#field-admission-any-confirmed) | `no` | boolean |  |
| [`observe/destination`](#field-observe-destination) | `no` | unspecified |  |
| [`observe/state`](#field-observe-state) | `no` | enum: `not-requested`, `recorded`, `unresolved`, `unavailable` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`destination`](#def-destination) | string |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "state": {
      "const": "admission"
    }
  }
}
```

Then:

```json
{
  "required": [
    "destinations",
    "admission/any-confirmed",
    "observe/destination",
    "observe/state"
  ]
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-room-publication-result.local.v1`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: string

<a id="field-room-binding"></a>
## `room/binding`

- Required: `yes`
- Shape: string

<a id="field-state"></a>
## `state`

- Required: `yes`
- Shape: enum: `handed-off`, `transport`, `admission`, `withdrawn`, `not-started`, `window-closed`, `refused`, `reconciliation-required`, `unavailable`

<a id="field-delivery-id"></a>
## `delivery/id`

- Required: `no`
- Shape: string

<a id="field-delivery-status"></a>
## `delivery/status`

- Required: `no`
- Shape: enum: `accepted`, `running`, `succeeded`, `partial`, `failed-retryable`, `failed-permanent`, `expired`

<a id="field-matrix-event-id"></a>
## `matrix/event-id`

- Required: `no`
- Shape: string

<a id="field-destinations"></a>
## `destinations`

- Required: `no`
- Shape: array

<a id="field-admission-any-confirmed"></a>
## `admission/any-confirmed`

- Required: `no`
- Shape: boolean

<a id="field-observe-destination"></a>
## `observe/destination`

- Required: `no`
- Shape: unspecified

<a id="field-observe-state"></a>
## `observe/state`

- Required: `no`
- Shape: enum: `not-requested`, `recorded`, `unresolved`, `unavailable`

## Definition Semantics

<a id="def-destination"></a>
## `$defs.destination`

- Shape: string
