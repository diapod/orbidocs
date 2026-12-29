# Messaging-setup-publication-approve.local.v1

Source schema: [`doc/schemas/messaging-setup-publication-approve.local.v1.schema.json`](../../schemas/messaging-setup-publication-approve.local.v1.schema.json)

Sign and hand off only the reviewed entry to the local catalog. No automatic retry.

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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-publication-approve.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `publish-handle` |  |
| [`operation/ref`](#field-operation-ref) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref` |  |
| [`review/digest`](#field-review-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`publication/digest`](#field-publication-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-publication-approve.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `publish-handle`

<a id="field-operation-ref"></a>
## `operation/ref`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref`

<a id="field-review-digest"></a>
## `review/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`

<a id="field-publication-digest"></a>
## `publication/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`
