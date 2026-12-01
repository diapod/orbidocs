# Agora Room-bound Matrix Carrier v2

Source schema: [`doc/schemas/agora-matrix-carrier.v2.schema.json`](../../schemas/agora-matrix-carrier.v2.schema.json)

P035 content for org.orbiplex.agora.record.v3. The intent proof covers a physical room, Matrix account, exact author buffer and a bounded send and read window. Verification also requires independent Matrix room and sender coordinates.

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
| [`schema`](#field-schema) | `yes` | const: `agora-matrix-carrier.v2` |  |
| [`envelope/encoding`](#field-envelope-encoding) | `yes` | const: `base64url` |  |
| [`envelope/bytes`](#field-envelope-bytes) | `yes` | string |  |
| [`submission`](#field-submission) | `yes` | object |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`time`](#def-time) | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-matrix-carrier.v2`

<a id="field-envelope-encoding"></a>
## `envelope/encoding`

- Required: `yes`
- Shape: const: `base64url`

<a id="field-envelope-bytes"></a>
## `envelope/bytes`

- Required: `yes`
- Shape: string

<a id="field-submission"></a>
## `submission`

- Required: `yes`
- Shape: object

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-time"></a>
## `$defs.time`

- Shape: string
