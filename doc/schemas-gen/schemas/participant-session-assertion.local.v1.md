# Participant-session-assertion.local.v1

Source schema: [`doc/schemas/participant-session-assertion.local.v1.schema.json`](../../schemas/participant-session-assertion.local.v1.schema.json)

Single-use P024 assertion on the authenticated session-owner port. Times are UTC Unix milliseconds. The subject is resolved from the host session binding.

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
| [`schema`](#field-schema) | `yes` | const: `participant-session-assertion.local.v1` |  |
| [`source`](#field-source) | `yes` | const: `node-ui` |  |
| [`source/incarnation`](#field-source-incarnation) | `yes` | string |  |
| [`host/incarnation`](#field-host-incarnation) | `yes` | string |  |
| [`session/ref`](#field-session-ref) | `yes` | string |  |
| [`session/generation`](#field-session-generation) | `yes` | string |  |
| [`challenge`](#field-challenge) | `yes` | string |  |
| [`operation/digest`](#field-operation-digest) | `yes` | string |  |
| [`issued/at-ms`](#field-issued-at-ms) | `yes` | integer |  |
| [`valid/until-ms`](#field-valid-until-ms) | `yes` | integer |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `participant-session-assertion.local.v1`

<a id="field-source"></a>
## `source`

- Required: `yes`
- Shape: const: `node-ui`

<a id="field-source-incarnation"></a>
## `source/incarnation`

- Required: `yes`
- Shape: string

<a id="field-host-incarnation"></a>
## `host/incarnation`

- Required: `yes`
- Shape: string

<a id="field-session-ref"></a>
## `session/ref`

- Required: `yes`
- Shape: string

<a id="field-session-generation"></a>
## `session/generation`

- Required: `yes`
- Shape: string

<a id="field-challenge"></a>
## `challenge`

- Required: `yes`
- Shape: string

<a id="field-operation-digest"></a>
## `operation/digest`

- Required: `yes`
- Shape: string

<a id="field-issued-at-ms"></a>
## `issued/at-ms`

- Required: `yes`
- Shape: integer

<a id="field-valid-until-ms"></a>
## `valid/until-ms`

- Required: `yes`
- Shape: integer
