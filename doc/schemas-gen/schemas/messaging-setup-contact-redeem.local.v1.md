# Messaging-setup-contact-redeem.local.v1

Source schema: [`doc/schemas/messaging-setup-contact-redeem.local.v1.schema.json`](../../schemas/messaging-setup-contact-redeem.local.v1.schema.json)

Present a delivered eight-digit code to the original reviewed provider. The private command is single-use.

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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-contact-redeem.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `redeem-contact` |  |
| [`operation/ref`](#field-operation-ref) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref` |  |
| [`review/digest`](#field-review-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`provider/node`](#field-provider-node) | `yes` | string |  |
| [`attestation/digest`](#field-attestation-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`otp/code`](#field-otp-code) | `yes` | string |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-contact-redeem.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `redeem-contact`

<a id="field-operation-ref"></a>
## `operation/ref`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref`

<a id="field-review-digest"></a>
## `review/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`

<a id="field-provider-node"></a>
## `provider/node`

- Required: `yes`
- Shape: string

<a id="field-attestation-digest"></a>
## `attestation/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`

<a id="field-otp-code"></a>
## `otp/code`

- Required: `yes`
- Shape: string
