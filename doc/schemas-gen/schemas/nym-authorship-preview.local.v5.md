# Nym-authorship-preview.local.v5

Source schema: [`doc/schemas/nym-authorship-preview.local.v5.schema.json`](../../schemas/nym-authorship-preview.local.v5.schema.json)

Operator input for freezing a publish, correction or retraction under an adopted profile. The host supplies signed scope, case material and admitted relations.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/profile~1digest` |  |
| [`operation/id`](#field-operation-id) | `yes` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/operation~1id` |  |
| [`certification/id`](#field-certification-id) | `yes` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/certification~1id` |  |
| [`proposal/operation-id`](#field-proposal-operation-id) | `no` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/proposal~1operation-id` |  |
| [`work/label`](#field-work-label) | `no` | ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label` |  |
| [`local-passphrase`](#field-local-passphrase) | `no` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/local-passphrase` |  |
| [`case`](#field-case) | `no` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/case` |  |
| [`target/ids`](#field-target-ids) | `no` | ref: `nym-authorship-preview.local.v4.schema.json#/properties/target~1ids` |  |
| [`content`](#field-content) | `yes` | object |  |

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
      "properties": {
        "signal/op": {
          "enum": [
            "publish",
            "correct"
          ]
        }
      },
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

### Rule 2

When:

```json
{
  "required": [
    "case"
  ]
}
```

Then:

```json
{
  "properties": {
    "content": {
      "properties": {
        "signal/op": {
          "const": "publish"
        }
      }
    }
  }
}
```

## Field Semantics

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/profile~1digest`

<a id="field-operation-id"></a>
## `operation/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/operation~1id`

<a id="field-certification-id"></a>
## `certification/id`

- Required: `yes`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/certification~1id`

<a id="field-proposal-operation-id"></a>
## `proposal/operation-id`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/proposal~1operation-id`

<a id="field-work-label"></a>
## `work/label`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v1.schema.json#/properties/work~1label`

<a id="field-local-passphrase"></a>
## `local-passphrase`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/local-passphrase`

<a id="field-case"></a>
## `case`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/case`

<a id="field-target-ids"></a>
## `target/ids`

- Required: `no`
- Shape: ref: `nym-authorship-preview.local.v4.schema.json#/properties/target~1ids`

<a id="field-content"></a>
## `content`

- Required: `yes`
- Shape: object
