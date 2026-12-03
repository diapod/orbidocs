# Dator-named-publication.local.v1

Source schema: [`doc/schemas/dator-named-publication.local.v1.schema.json`](../../schemas/dator-named-publication.local.v1.schema.json)

Authenticated local reconciliation of one exact Dator offer with host-adopted named Agora destinations.

## Governing Basis

- [`doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`](../../project/40-proposals/035-agora-topic-addressed-record-relay.md)
- [`doc/project/40-proposals/067-shared-offer-catalog-over-agora.md`](../../project/40-proposals/067-shared-offer-catalog-over-agora.md)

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
| [`schema`](#field-schema) | `yes` | const: `dator-named-publication.local.v1` |  |
| [`source`](#field-source) | `yes` | enum: `standing`, `task-pack` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `agora-opinion-publication.local.v1.schema.json#/properties/operation~1id` |  |
| [`author/bytes`](#field-author-bytes) | `yes` | ref: `agora-publication-record-request.v1.schema.json#/properties/author~1bytes` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `dator-named-publication.local.v1`

<a id="field-source"></a>
## `source`

- Required: `yes`
- Shape: enum: `standing`, `task-pack`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `agora-opinion-publication.local.v1.schema.json#/properties/operation~1id`

<a id="field-author-bytes"></a>
## `author/bytes`

- Required: `yes`
- Shape: ref: `agora-publication-record-request.v1.schema.json#/properties/author~1bytes`
