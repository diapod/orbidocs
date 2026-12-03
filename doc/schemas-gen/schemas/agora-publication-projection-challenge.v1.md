# Agora-publication-projection-challenge.v1

Source schema: [`doc/schemas/agora-publication-projection-challenge.v1.schema.json`](../../schemas/agora-publication-projection-challenge.v1.schema.json)

Bind a single-use proof to an exact submission, manifest, and destination.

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
| [`schema`](#field-schema) | `yes` | const: `agora-publication-projection-challenge.v1` |  |
| [`read/method`](#field-read-method) | `yes` | const: `POST` |  |
| [`destination/id`](#field-destination-id) | `yes` | ref: `agora-publication-submission.v1.schema.json#/properties/statement/properties/destination~1id` |  |
| [`submission/digest`](#field-submission-digest) | `yes` | ref: `agora-publication-read-challenge.v1.schema.json#/properties/submission~1digest` |  |
| [`manifest/digest`](#field-manifest-digest) | `yes` | ref: `agora-publication-read-challenge.v1.schema.json#/properties/submission~1digest` |  |
| [`challenge/nonce`](#field-challenge-nonce) | `yes` | ref: `agora-publication-read-challenge.v1.schema.json#/properties/challenge~1nonce` |  |
| [`challenge/not-after`](#field-challenge-not-after) | `yes` | ref: `agora-publication-read-challenge.v1.schema.json#/properties/challenge~1not-after` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-publication-projection-challenge.v1`

<a id="field-read-method"></a>
## `read/method`

- Required: `yes`
- Shape: const: `POST`

<a id="field-destination-id"></a>
## `destination/id`

- Required: `yes`
- Shape: ref: `agora-publication-submission.v1.schema.json#/properties/statement/properties/destination~1id`

<a id="field-submission-digest"></a>
## `submission/digest`

- Required: `yes`
- Shape: ref: `agora-publication-read-challenge.v1.schema.json#/properties/submission~1digest`

<a id="field-manifest-digest"></a>
## `manifest/digest`

- Required: `yes`
- Shape: ref: `agora-publication-read-challenge.v1.schema.json#/properties/submission~1digest`

<a id="field-challenge-nonce"></a>
## `challenge/nonce`

- Required: `yes`
- Shape: ref: `agora-publication-read-challenge.v1.schema.json#/properties/challenge~1nonce`

<a id="field-challenge-not-after"></a>
## `challenge/not-after`

- Required: `yes`
- Shape: ref: `agora-publication-read-challenge.v1.schema.json#/properties/challenge~1not-after`
