# Artifact Delivery Admission Response v1

Source schema: [`doc/schemas/artifact-delivery-admission-response.v1.schema.json`](../../schemas/artifact-delivery-admission-response.v1.schema.json)

Response returned by an Artifact Delivery acceptor after admission or fail-closed rejection of an artifact.

## Governing Basis

- [`doc/project/40-proposals/068-api-surface-projection.md`](../../project/40-proposals/068-api-surface-projection.md)

## Project Lineage

### Requirements

- [`doc/project/50-requirements/requirements-006-node-networking-mvp.md`](../../project/50-requirements/requirements-006-node-networking-mvp.md)
- [`doc/project/50-requirements/requirements-010-middleware-executor.md`](../../project/50-requirements/requirements-010-middleware-executor.md)
- [`doc/project/50-requirements/requirements-011-dator-arca-contracts.md`](../../project/50-requirements/requirements-011-dator-arca-contracts.md)
- [`doc/project/50-requirements/requirements-014-resource-opinions.md`](../../project/50-requirements/requirements-014-resource-opinions.md)

### Stories

- [`doc/project/30-stories/story-001-swarm-node-onboarding.md`](../../project/30-stories/story-001-swarm-node-onboarding.md)
- [`doc/project/30-stories/story-004-pod-client-onboarding.md`](../../project/30-stories/story-004-pod-client-onboarding.md)
- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)
- [`doc/project/30-stories/story-006-buyer-node-components.md`](../../project/30-stories/story-006-buyer-node-components.md)
- [`doc/project/30-stories/story-006-voluntary-swarm-exchange.md`](../../project/30-stories/story-006-voluntary-swarm-exchange.md)
- [`doc/project/30-stories/story-007-settlement-capable-node.md`](../../project/30-stories/story-007-settlement-capable-node.md)
- [`doc/project/30-stories/story-008-cool-site-comment.md`](../../project/30-stories/story-008-cool-site-comment.md)
- [`doc/project/30-stories/story-009-bielik-blog-arca.md`](../../project/30-stories/story-009-bielik-blog-arca.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`status`](#field-status) | `yes` | enum: `accepted`, `already-present`, `rejected`, `retryable` |  |
| [`acceptor/id`](#field-acceptor-id) | `yes` | string |  |
| [`idempotency/key`](#field-idempotency-key) | `no` | string \| null |  |
| [`artifact/ref`](#field-artifact-ref) | `no` | string |  |
| [`reason`](#field-reason) | `no` | string |  |
| [`messaging/evidence`](#field-messaging-evidence) | `no` | unspecified |  |
| [`diagnostic`](#field-diagnostic) | `no` | object |  |
## Field Semantics

<a id="field-status"></a>
## `status`

- Required: `yes`
- Shape: enum: `accepted`, `already-present`, `rejected`, `retryable`

<a id="field-acceptor-id"></a>
## `acceptor/id`

- Required: `yes`
- Shape: string

<a id="field-idempotency-key"></a>
## `idempotency/key`

- Required: `no`
- Shape: string | null

<a id="field-artifact-ref"></a>
## `artifact/ref`

- Required: `no`
- Shape: string

<a id="field-reason"></a>
## `reason`

- Required: `no`
- Shape: string

<a id="field-messaging-evidence"></a>
## `messaging/evidence`

- Required: `no`
- Shape: unspecified

<a id="field-diagnostic"></a>
## `diagnostic`

- Required: `no`
- Shape: object
