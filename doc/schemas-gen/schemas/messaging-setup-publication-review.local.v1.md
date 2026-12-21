# Messaging-setup-publication-review.local.v1

Source schema: [`doc/schemas/messaging-setup-publication-review.local.v1.schema.json`](../../schemas/messaging-setup-publication-review.local.v1.schema.json)

Show only the private publication decision. The handle is normalized and the review does not permit delivery.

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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-publication-review.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `review-publication` |  |
| [`operation/ref`](#field-operation-ref) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/operation~1ref` |  |
| [`review/digest`](#field-review-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
| [`participant/id`](#field-participant-id) | `yes` | string |  |
| [`contact/kind`](#field-contact-kind) | `yes` | enum: `email`, `phone` |  |
| [`contact/value`](#field-contact-value) | `yes` | string |  |
| [`issued/at`](#field-issued-at) | `yes` | string |  |
| [`expires/at`](#field-expires-at) | `yes` | string |  |
| [`routing-subject/id`](#field-routing-subject-id) | `yes` | string |  |
| [`destination`](#field-destination) | `yes` | const: `local-contact-catalog` |  |
| [`disclosure/mode`](#field-disclosure-mode) | `yes` | const: `invite-only` |  |
| [`purposes`](#field-purposes) | `yes` | const: `['messaging']` |  |
| [`sequence/no`](#field-sequence-no) | `yes` | const: `1` |  |
| [`attestor/node`](#field-attestor-node) | `yes` | string |  |
| [`publication/digest`](#field-publication-digest) | `yes` | ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-publication-review.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `review-publication`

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

<a id="field-contact-kind"></a>
## `contact/kind`

- Required: `yes`
- Shape: enum: `email`, `phone`

<a id="field-contact-value"></a>
## `contact/value`

- Required: `yes`
- Shape: string

<a id="field-issued-at"></a>
## `issued/at`

- Required: `yes`
- Shape: string

<a id="field-expires-at"></a>
## `expires/at`

- Required: `yes`
- Shape: string

<a id="field-routing-subject-id"></a>
## `routing-subject/id`

- Required: `yes`
- Shape: string

<a id="field-destination"></a>
## `destination`

- Required: `yes`
- Shape: const: `local-contact-catalog`

<a id="field-disclosure-mode"></a>
## `disclosure/mode`

- Required: `yes`
- Shape: const: `invite-only`

<a id="field-purposes"></a>
## `purposes`

- Required: `yes`
- Shape: const: `['messaging']`

<a id="field-sequence-no"></a>
## `sequence/no`

- Required: `yes`
- Shape: const: `1`

<a id="field-attestor-node"></a>
## `attestor/node`

- Required: `yes`
- Shape: string

<a id="field-publication-digest"></a>
## `publication/digest`

- Required: `yes`
- Shape: ref: `messaging-setup-history.local.v1.schema.json#/properties/operations/items/properties/review~1digest`
