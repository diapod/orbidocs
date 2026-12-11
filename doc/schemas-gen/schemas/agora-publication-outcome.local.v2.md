# Agora-publication-outcome.local.v2

Source schema: [`doc/schemas/agora-publication-outcome.local.v2.schema.json`](../../schemas/agora-publication-outcome.local.v2.schema.json)

Author-side per-place transport, unsigned relay refusal observations and authenticated historical admission observations. An attempt reason never proves absence of admission.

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
| [`schema`](#field-schema) | `yes` | const: `agora-publication-outcome.local.v2` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `agora-publication-outcome.local.v1.schema.json#/properties/operation~1id` |  |
| [`record/id`](#field-record-id) | `yes` | ref: `agora-publication-outcome.local.v1.schema.json#/properties/record~1id` |  |
| [`destinations`](#field-destinations) | `yes` | array |  |
| [`admission/any-confirmed`](#field-admission-any-confirmed) | `yes` | ref: `agora-publication-outcome.local.v1.schema.json#/properties/admission~1any-confirmed` |  |
| [`observe/destination`](#field-observe-destination) | `yes` | ref: `agora-publication-outcome.local.v1.schema.json#/properties/observe~1destination` |  |
| [`observe/state`](#field-observe-state) | `yes` | unspecified |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-publication-outcome.local.v2`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `agora-publication-outcome.local.v1.schema.json#/properties/operation~1id`

<a id="field-record-id"></a>
## `record/id`

- Required: `yes`
- Shape: ref: `agora-publication-outcome.local.v1.schema.json#/properties/record~1id`

<a id="field-destinations"></a>
## `destinations`

- Required: `yes`
- Shape: array

<a id="field-admission-any-confirmed"></a>
## `admission/any-confirmed`

- Required: `yes`
- Shape: ref: `agora-publication-outcome.local.v1.schema.json#/properties/admission~1any-confirmed`

<a id="field-observe-destination"></a>
## `observe/destination`

- Required: `yes`
- Shape: ref: `agora-publication-outcome.local.v1.schema.json#/properties/observe~1destination`

<a id="field-observe-state"></a>
## `observe/state`

- Required: `yes`
- Shape: unspecified
