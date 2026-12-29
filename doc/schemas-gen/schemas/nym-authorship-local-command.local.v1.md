# Nym-authorship-local-command.local.v1

Source schema: [`doc/schemas/nym-authorship-local-command.local.v1.schema.json`](../../schemas/nym-authorship-local-command.local.v1.schema.json)

Private P024 command for one retained P015 operation and one local SQLite authority. The host resolves the exact signed bytes.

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
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-local-command.local.v1` |  |
| [`work/ref`](#field-work-ref) | `yes` | string |  |
| [`work/revision`](#field-work-revision) | `yes` | string |  |
| [`destination/id`](#field-destination-id) | `yes` | string |  |
| [`author/bytes-digest`](#field-author-bytes-digest) | `yes` | string |  |
| [`action`](#field-action) | `yes` | string |  |
| [`consent/until`](#field-consent-until) | `no` | string |  |
| [`memory/choice`](#field-memory-choice) | `no` | enum: `remember`, `decline` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-local-command.local.v1`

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

<a id="field-author-bytes-digest"></a>
## `author/bytes-digest`

- Required: `yes`
- Shape: string

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: string

<a id="field-consent-until"></a>
## `consent/until`

- Required: `no`
- Shape: string

<a id="field-memory-choice"></a>
## `memory/choice`

- Required: `no`
- Shape: enum: `remember`, `decline`
