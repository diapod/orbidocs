# Nym-authorship-work-detail.local.v1

Source schema: [`doc/schemas/nym-authorship-work-detail.local.v1.schema.json`](../../schemas/nym-authorship-work-detail.local.v1.schema.json)

Private local composition. A null publication is not proof of absence. Actions describe a current choice only and require independent authorization on use.

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md)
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
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-work-detail.local.v1` |  |
| [`work/ref`](#field-work-ref) | `yes` | string |  |
| [`work/revision`](#field-work-revision) | `yes` | string |  |
| [`stopped`](#field-stopped) | `yes` | boolean |  |
| [`authorship`](#field-authorship) | `yes` | unspecified |  |
| [`publication/state`](#field-publication-state) | `yes` | enum: `none`, `available`, `unavailable` |  |
| [`publication`](#field-publication) | `yes` | unspecified |  |
| [`rooms`](#field-rooms) | `yes` | array |  |
| [`places`](#field-places) | `yes` | array |  |
| [`actions`](#field-actions) | `yes` | array |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "publication/state": {
      "enum": [
        "none",
        "unavailable"
      ]
    }
  }
}
```

Then:

```json
{
  "properties": {
    "publication": {
      "type": "null"
    },
    "places": {
      "maxItems": 0
    },
    "rooms": {
      "maxItems": 0
    }
  }
}
```

### Rule 2

When:

```json
{
  "properties": {
    "stopped": {
      "const": true
    }
  }
}
```

Then:

```json
{
  "properties": {
    "actions": {
      "items": {
        "not": {
          "properties": {
            "action": {
              "const": "stop-all"
            }
          }
        }
      }
    }
  }
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-work-detail.local.v1`

<a id="field-work-ref"></a>
## `work/ref`

- Required: `yes`
- Shape: string

<a id="field-work-revision"></a>
## `work/revision`

- Required: `yes`
- Shape: string

<a id="field-stopped"></a>
## `stopped`

- Required: `yes`
- Shape: boolean

<a id="field-authorship"></a>
## `authorship`

- Required: `yes`
- Shape: unspecified

<a id="field-publication-state"></a>
## `publication/state`

- Required: `yes`
- Shape: enum: `none`, `available`, `unavailable`

<a id="field-publication"></a>
## `publication`

- Required: `yes`
- Shape: unspecified

<a id="field-rooms"></a>
## `rooms`

- Required: `yes`
- Shape: array

<a id="field-places"></a>
## `places`

- Required: `yes`
- Shape: array

<a id="field-actions"></a>
## `actions`

- Required: `yes`
- Shape: array
