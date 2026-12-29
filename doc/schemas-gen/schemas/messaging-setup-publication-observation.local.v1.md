# Messaging-setup-publication-observation.local.v1

Source schema: [`doc/schemas/messaging-setup-publication-observation.local.v1.schema.json`](../../schemas/messaging-setup-publication-observation.local.v1.schema.json)

Return only the retained operation. Absence of the exact signed claim never closes the attempt.

## Governing Basis

- [`doc/project/40-proposals/097-fresh-identity-onboarding-and-messaging-readiness.md`](../../project/40-proposals/097-fresh-identity-onboarding-and-messaging-readiness.md)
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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-publication-observation.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `observe-publication` |  |
| [`operation`](#field-operation) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-publication-observation.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `observe-publication`

<a id="field-operation"></a>
## `operation`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items`
