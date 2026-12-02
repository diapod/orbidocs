# Nym-authorship-room-publication.local.v1

Source schema: [`doc/schemas/nym-authorship-room-publication.local.v1.schema.json`](../../schemas/nym-authorship-room-publication.local.v1.schema.json)

Operator actions on a retained Whisper publication to one adopted Matrix room.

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
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `#/$defs/digest` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `#/$defs/operator-id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `#/$defs/operator-id` |  |
| [`room/binding`](#field-room-binding) | `yes` | ref: `#/$defs/digest` |  |
| [`action`](#field-action) | `yes` | enum: `handoff`, `read-transport`, `read-admission`, `withdraw` |  |
| [`destination/id`](#field-destination-id) | `no` | ref: `#/$defs/destination` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | string |  |
| [`consent`](#field-consent) | `no` | object |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`operator-id`](#def-operator-id) | string |  |
| [`destination`](#def-destination) | string |  |
## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `#/$defs/operator-id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `#/$defs/operator-id`

<a id="field-room-binding"></a>
## `room/binding`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: enum: `handoff`, `read-transport`, `read-admission`, `withdraw`

<a id="field-destination-id"></a>
## `destination/id`

- Required: `no`
- Shape: ref: `#/$defs/destination`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: string

<a id="field-consent"></a>
## `consent`

- Required: `no`
- Shape: object

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-operator-id"></a>
## `$defs.operator-id`

- Shape: string

<a id="def-destination"></a>
## `$defs.destination`

- Shape: string
