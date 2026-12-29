# Messaging-setup-disposition-result.local.v1

Source schema: [`doc/schemas/messaging-setup-disposition-result.local.v1.schema.json`](../../schemas/messaging-setup-disposition-result.local.v1.schema.json)

Current onboarding disposition and its private comparison version. No readiness or setup authority.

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
| [`schema`](#field-schema) | `yes` | const: `messaging-setup-disposition-result.local.v1` |  |
| [`action`](#field-action) | `yes` | const: `disposition` |  |
| [`choice`](#field-choice) | `yes` | enum: `observe`, `defer`, `resume` |  |
| [`version`](#field-version) | `yes` | string |  |
| [`deferred`](#field-deferred) | `yes` | boolean |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "choice": {
      "const": "defer"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "deferred": {
      "const": true
    }
  }
}
```

### Rule 2

When:

```json
{
  "properties": {
    "choice": {
      "const": "resume"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "deferred": {
      "const": false
    }
  }
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `messaging-setup-disposition-result.local.v1`

<a id="field-action"></a>
## `action`

- Required: `yes`
- Shape: const: `disposition`

<a id="field-choice"></a>
## `choice`

- Required: `yes`
- Shape: enum: `observe`, `defer`, `resume`

<a id="field-version"></a>
## `version`

- Required: `yes`
- Shape: string

<a id="field-deferred"></a>
## `deferred`

- Required: `yes`
- Shape: boolean
