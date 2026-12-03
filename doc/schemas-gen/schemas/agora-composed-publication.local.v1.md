# Agora-composed-publication.local.v1

Source schema: [`doc/schemas/agora-composed-publication.local.v1.schema.json`](../../schemas/agora-composed-publication.local.v1.schema.json)

Operator approval of a composed P026 opinion or plain comment for exact handoff to named SQLite destinations.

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
| [`schema`](#field-schema) | `yes` | const: `agora-composed-publication.local.v1` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `agora-opinion-publication.local.v1.schema.json#/properties/operation~1id` |  |
| [`author/bytes`](#field-author-bytes) | `yes` | ref: `agora-opinion-publication.local.v1.schema.json#/properties/author~1bytes` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | ref: `agora-opinion-publication.local.v1.schema.json#/properties/local-passphrase` |  |
| [`consent`](#field-consent) | `yes` | ref: `agora-opinion-publication.local.v1.schema.json#/properties/consent` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-composed-publication.local.v1`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `agora-opinion-publication.local.v1.schema.json#/properties/operation~1id`

<a id="field-author-bytes"></a>
## `author/bytes`

- Required: `yes`
- Shape: ref: `agora-opinion-publication.local.v1.schema.json#/properties/author~1bytes`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: ref: `agora-opinion-publication.local.v1.schema.json#/properties/local-passphrase`

<a id="field-consent"></a>
## `consent`

- Required: `yes`
- Shape: ref: `agora-opinion-publication.local.v1.schema.json#/properties/consent`
