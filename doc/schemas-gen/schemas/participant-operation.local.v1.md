# Participant-operation.local.v1

Source schema: [`doc/schemas/participant-operation.local.v1.schema.json`](../../schemas/participant-operation.local.v1.schema.json)

Host-resolved P024 operation. Digests bind the exact receiver admission, request and contract. This value confers no authority.

## Governing Basis

- [`doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`](../../project/40-proposals/024-capability-passports-and-network-ledger-delegation.md)

## Project Lineage

### Requirements

- [`doc/project/50-requirements/requirements-010-middleware-executor.md`](../../project/50-requirements/requirements-010-middleware-executor.md)
- [`doc/project/50-requirements/requirements-011-dator-arca-contracts.md`](../../project/50-requirements/requirements-011-dator-arca-contracts.md)

### Stories

- [`doc/project/30-stories/story-001-swarm-node-onboarding.md`](../../project/30-stories/story-001-swarm-node-onboarding.md)
- [`doc/project/30-stories/story-004-pod-client-onboarding.md`](../../project/30-stories/story-004-pod-client-onboarding.md)
- [`doc/project/30-stories/story-006-buyer-node-components.md`](../../project/30-stories/story-006-buyer-node-components.md)
- [`doc/project/30-stories/story-006-voluntary-swarm-exchange.md`](../../project/30-stories/story-006-voluntary-swarm-exchange.md)
- [`doc/project/30-stories/story-007-settlement-capable-node.md`](../../project/30-stories/story-007-settlement-capable-node.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `participant-operation.local.v1` |  |
| [`receiver/kind`](#field-receiver-kind) | `yes` | enum: `host`, `module` |  |
| [`receiver/id`](#field-receiver-id) | `yes` | string |  |
| [`receiver/incarnation`](#field-receiver-incarnation) | `yes` | string |  |
| [`admission/digest`](#field-admission-digest) | `yes` | string |  |
| [`contract/digest`](#field-contract-digest) | `yes` | string |  |
| [`operation/id`](#field-operation-id) | `yes` | string |  |
| [`purpose`](#field-purpose) | `yes` | string |  |
| [`request/digest`](#field-request-digest) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `participant-operation.local.v1`

<a id="field-receiver-kind"></a>
## `receiver/kind`

- Required: `yes`
- Shape: enum: `host`, `module`

<a id="field-receiver-id"></a>
## `receiver/id`

- Required: `yes`
- Shape: string

<a id="field-receiver-incarnation"></a>
## `receiver/incarnation`

- Required: `yes`
- Shape: string

<a id="field-admission-digest"></a>
## `admission/digest`

- Required: `yes`
- Shape: string

<a id="field-contract-digest"></a>
## `contract/digest`

- Required: `yes`
- Shape: string

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: string

<a id="field-purpose"></a>
## `purpose`

- Required: `yes`
- Shape: string

<a id="field-request-digest"></a>
## `request/digest`

- Required: `yes`
- Shape: string
