# Nym-authorship-preview.local.v4

Source schema: [`doc/schemas/nym-authorship-preview.local.v4.schema.json`](../../schemas/nym-authorship-preview.local.v4.schema.json)

Local author preview. An optional exact sorted target set selects host-owned context resolution for the signed draft.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/profile~1digest` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/operation~1id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/certification~1id` |  |
| [`proposal/operation-id`](#field-proposal-operation-id) | `no` | string | Local operation holding the exact authorized proposal for one selected public target. |
| [`work/label`](#field-work-label) | `no` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/local-passphrase` |  |
| [`content`](#field-content) | `yes` | ref: `#/$defs/content` |  |
| [`case`](#field-case) | `no` | object |  |
| [`target/ids`](#field-target-ids) | `no` | array |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`content`](#def-content) | object |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "required": [
    "target/ids"
  ]
}
```

Then:

```json
{
  "not": {
    "required": [
      "case"
    ]
  },
  "properties": {
    "content": {
      "not": {
        "anyOf": [
          {
            "required": [
              "topic/class"
            ]
          },
          {
            "required": [
              "signal/similarity-key"
            ]
          }
        ]
      }
    }
  }
}
```

## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/profile~1digest`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/operation~1id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/certification~1id`

<a id="field-proposal-operation-id"></a>
## `proposal/operation-id`

- Required: `no`
- Shape: string

Local operation holding the exact authorized proposal for one selected public target.

<a id="field-work-label"></a>
## `work/label`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/local-passphrase`

<a id="field-content"></a>
## `content`

- Required: `yes`
- Shape: ref: `#/$defs/content`

<a id="field-case"></a>
## `case`

- Required: `no`
- Shape: object

<a id="field-target-ids"></a>
## `target/ids`

- Required: `no`
- Shape: array

## Definition Semantics

<a id="def-content"></a>
## `$defs.content`

- Shape: object
