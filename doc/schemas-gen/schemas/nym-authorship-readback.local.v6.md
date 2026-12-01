# Nym-authorship-readback.local.v6

Source schema: [`doc/schemas/nym-authorship-readback.local.v6.schema.json`](../../schemas/nym-authorship-readback.local.v6.schema.json)

Exact local preview and signed result for an explicit Whisper operation. The aggregation effect is conditional on relay admission in the stated epoch.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`operation/id`](#field-operation-id) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/operation~1id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/certification~1id` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/profile~1digest` |  |
| [`availability/state`](#field-availability-state) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/availability~1state` |  |
| [`buffer/until`](#field-buffer-until) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/buffer~1until` |  |
| [`tombstone/until`](#field-tombstone-until) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/tombstone~1until` |  |
| [`preview/expires-at`](#field-preview-expires-at) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/preview~1expires-at` |  |
| [`preview/digest`](#field-preview-digest) | `yes` | ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/preview~1digest` |  |
| [`schema`](#field-schema) | `yes` | const: `nym-authorship-readback.local.v6` |  |
| [`state`](#field-state) | `yes` | enum: `review-required`, `preview-expired`, `signed` |  |
| [`storage/mode`](#field-storage-mode) | `yes` | enum: `buffer-only`, `handoff-available`, `handed-off` |  |
| [`reference/until`](#field-reference-until) | `yes` | unspecified |  |
| [`aggregation/effect`](#field-aggregation-effect) | `yes` | enum: `statement`, `retract-source` |  |
| [`document`](#field-document) | `yes` | ref: `#/$defs/document` |  |
| [`record`](#field-record) | `yes` | unspecified |  |
| [`source/detached-manifest`](#field-source-detached-manifest) | `no` | ref: `whisper-embargo-manifest.v1.schema.json` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`envelope`](#def-envelope) | object |  |
| [`document`](#def-document) | ref: `#/$defs/envelope` |  |
| [`record`](#def-record) | ref: `#/$defs/envelope` |  |
| [`proof`](#def-proof) | object |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "state": {
      "const": "signed"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "record": {
      "type": "object"
    }
  }
}
```

### Rule 2

When:

```json
{
  "properties": {
    "storage/mode": {
      "const": "handed-off"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "state": {
      "const": "signed"
    },
    "reference/until": {
      "type": "string"
    }
  },
  "not": {
    "required": [
      "source/detached-manifest"
    ]
  }
}
```

### Rule 3

When:

```json
{
  "properties": {
    "document": {
      "properties": {
        "content": {
          "properties": {
            "signal/op": {
              "const": "retract"
            }
          }
        }
      }
    }
  }
}
```

Then:

```json
{
  "properties": {
    "aggregation/effect": {
      "const": "retract-source"
    }
  },
  "not": {
    "required": [
      "source/detached-manifest"
    ]
  }
}
```

## Field Semantics

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/operation~1id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/certification~1id`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/profile~1digest`

<a id="field-availability-state"></a>
## `availability/state`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/availability~1state`

<a id="field-buffer-until"></a>
## `buffer/until`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/buffer~1until`

<a id="field-tombstone-until"></a>
## `tombstone/until`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/tombstone~1until`

<a id="field-preview-expires-at"></a>
## `preview/expires-at`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/preview~1expires-at`

<a id="field-preview-digest"></a>
## `preview/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-readback.local.v5.schema.json#/oneOf/0/properties/preview~1digest`

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `nym-authorship-readback.local.v6`

<a id="field-state"></a>
## `state`

- Required: `yes`
- Shape: enum: `review-required`, `preview-expired`, `signed`

<a id="field-storage-mode"></a>
## `storage/mode`

- Required: `yes`
- Shape: enum: `buffer-only`, `handoff-available`, `handed-off`

<a id="field-reference-until"></a>
## `reference/until`

- Required: `yes`
- Shape: unspecified

<a id="field-aggregation-effect"></a>
## `aggregation/effect`

- Required: `yes`
- Shape: enum: `statement`, `retract-source`

<a id="field-document"></a>
## `document`

- Required: `yes`
- Shape: ref: `#/$defs/document`

<a id="field-record"></a>
## `record`

- Required: `yes`
- Shape: unspecified

<a id="field-source-detached-manifest"></a>
## `source/detached-manifest`

- Required: `no`
- Shape: ref: `whisper-embargo-manifest.v1.schema.json`

## Definition Semantics

<a id="def-envelope"></a>
## `$defs.envelope`

- Shape: object

<a id="def-document"></a>
## `$defs.document`

- Shape: ref: `#/$defs/envelope`

<a id="def-record"></a>
## `$defs.record`

- Shape: ref: `#/$defs/envelope`

<a id="def-proof"></a>
## `$defs.proof`

- Shape: object
