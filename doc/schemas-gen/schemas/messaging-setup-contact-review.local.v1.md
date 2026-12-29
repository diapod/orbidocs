# Messaging-setup-contact-review.local.v1

Source schema: [`doc/schemas/messaging-setup-contact-review.local.v1.schema.json`](../../schemas/messaging-setup-contact-review.local.v1.schema.json)

Private target and signed role selection for one contact attempt. A started attempt can only be observed.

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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-contact-review.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `review-contact` |  |
| [`operation/ref`](#field-operation-ref) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref` |  |
| [`review/digest`](#field-review-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`participant/id`](#field-participant-id) | `yes` | string |  |
| [`attestation/digest`](#field-attestation-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`provider`](#field-provider) | `yes` | object |  |
| [`contact/kind`](#field-contact-kind) | `yes` | enum: `email`, `phone` |  |
| [`contact/value`](#field-contact-value) | `yes` | string |  |
| [`delivery/target`](#field-delivery-target) | `yes` | string |  |
| [`requested/purposes`](#field-requested-purposes) | `yes` | const: `['contact', 'messaging']` |  |
| [`issued/at`](#field-issued-at) | `yes` | string |  |
| [`expires/at`](#field-expires-at) | `yes` | string |  |
| [`started`](#field-started) | `yes` | boolean |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-contact-review.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `review-contact`

<a id="field-operation-ref"></a>
## `operation/ref`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref`

<a id="field-review-digest"></a>
## `review/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`

<a id="field-participant-id"></a>
## `participant/id`

- Required: `yes`
- Shape: string

<a id="field-attestation-digest"></a>
## `attestation/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`

<a id="field-provider"></a>
## `provider`

- Required: `yes`
- Shape: object

<a id="field-contact-kind"></a>
## `contact/kind`

- Required: `yes`
- Shape: enum: `email`, `phone`

<a id="field-contact-value"></a>
## `contact/value`

- Required: `yes`
- Shape: string

<a id="field-delivery-target"></a>
## `delivery/target`

- Required: `yes`
- Shape: string

<a id="field-requested-purposes"></a>
## `requested/purposes`

- Required: `yes`
- Shape: const: `['contact', 'messaging']`

<a id="field-issued-at"></a>
## `issued/at`

- Required: `yes`
- Shape: string

<a id="field-expires-at"></a>
## `expires/at`

- Required: `yes`
- Shape: string

<a id="field-started"></a>
## `started`

- Required: `yes`
- Shape: boolean
