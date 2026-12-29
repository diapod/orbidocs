# Nym-authorship-work-list.local.v1

Source schema: [`doc/schemas/nym-authorship-work-list.local.v1.schema.json`](../../schemas/nym-authorship-work-list.local.v1.schema.json)

Operator-local live page of retained Whisper work. Limited view needs no Vault access. The cursor is exclusive and bound to the owner, access generation and selected view.

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md)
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
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-work-list.local.v1` |  |
| [`view`](#field-view) | `yes` | enum: `limited`, `full` |  |
| [`limit`](#field-limit) | `no` | integer |  |
| [`after`](#field-after) | `no` | string |  |
| [`group`](#field-group) | `no` | enum: `in-preparation`, `needs-attention`, `saved-result`, `expired` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-work-list.local.v1`

<a id="field-view"></a>
## `view`

- Required: `yes`
- Shape: enum: `limited`, `full`

<a id="field-limit"></a>
## `limit`

- Required: `no`
- Shape: integer

<a id="field-after"></a>
## `after`

- Required: `no`
- Shape: string

<a id="field-group"></a>
## `group`

- Required: `no`
- Shape: enum: `in-preparation`, `needs-attention`, `saved-result`, `expired`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: string
