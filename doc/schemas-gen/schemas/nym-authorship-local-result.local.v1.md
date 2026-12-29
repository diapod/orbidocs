# Nym-authorship-local-result.local.v1

Source schema: [`doc/schemas/nym-authorship-local-result.local.v1.schema.json`](../../schemas/nym-authorship-local-result.local.v1.schema.json)

Private owner result of one local publication command. A snapshot of absence grants no retry.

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
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-local-result.local.v1` |  |
| [`work/ref`](#field-work-ref) | `yes` | string |  |
| [`work/revision`](#field-work-revision) | `yes` | string |  |
| [`destination/id`](#field-destination-id) | `yes` | string |  |
| [`admission`](#field-admission) | `yes` | string |  |
| [`observed/at`](#field-observed-at) | `no` | string |  |
| [`accepted/at`](#field-accepted-at) | `no` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-local-result.local.v1`

<a id="field-work-ref"></a>
## `work/ref`

- Required: `yes`
- Shape: string

<a id="field-work-revision"></a>
## `work/revision`

- Required: `yes`
- Shape: string

<a id="field-destination-id"></a>
## `destination/id`

- Required: `yes`
- Shape: string

<a id="field-admission"></a>
## `admission`

- Required: `yes`
- Shape: string

<a id="field-observed-at"></a>
## `observed/at`

- Required: `no`
- Shape: string

<a id="field-accepted-at"></a>
## `accepted/at`

- Required: `no`
- Shape: string
