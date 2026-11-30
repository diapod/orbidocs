# Whisper-case-command.v3

Source schema: [`doc/schemas/whisper-case-command.v3.schema.json`](../../schemas/whisper-case-command.v3.schema.json)

Private case registration with a grouped original. Uses the existing occurrence-counted source evidence limits.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-case-command.v3` |  |
| [`family`](#field-family) | `yes` | const: `case-registration` |  |
| [`case/anchor`](#field-case-anchor) | `yes` | ref: `whisper-case-command.v2.schema.json#/properties/case~1anchor` |  |
| [`exchange`](#field-exchange) | `yes` | ref: `whisper-case-command.v2.schema.json#/properties/exchange` |  |
| [`response/public-key`](#field-response-public-key) | `yes` | ref: `whisper-case-command.v2.schema.json#/properties/response~1public-key` |  |
| [`control`](#field-control) | `yes` | ref: `whisper-case-command.v2.schema.json#/properties/control` |  |
| [`evidence`](#field-evidence) | `yes` | ref: `whisper-case-command.v2.schema.json#/properties/evidence` |  |
| [`adc/consent`](#field-adc-consent) | `yes` | object |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "family": {
      "const": "case-status-request"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "evidence": {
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
    "family": {
      "const": "case-registration"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "evidence": {
      "items": {
        "properties": {
          "role": {
            "enum": [
              "anchor-record",
              "anchor-manifest",
              "anchor-receipt",
              "anchor-certificate",
              "profile",
              "anchor-status",
              "anchor-closure",
              "anchor-source"
            ]
          }
        }
      }
    }
  }
}
```

### Rule 3

When:

```json
{
  "properties": {
    "family": {
      "const": "case-request"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "evidence": {
      "items": {
        "properties": {
          "role": {
            "enum": [
              "profile",
              "successor-certificate",
              "successor-acceptance-status"
            ]
          }
        }
      }
    }
  }
}
```

### Rule 4

When:

```json
{
  "properties": {
    "family": {
      "const": "case-registration"
    }
  },
  "required": [
    "family"
  ]
}
```

Then:

```json
{
  "properties": {
    "evidence": {
      "contains": {
        "type": "object",
        "required": [
          "role"
        ],
        "properties": {
          "role": {
            "const": "anchor-source"
          }
        }
      }
    }
  }
}
```

### Rule 5

When:

```json
{
  "required": [
    "adc/consent"
  ]
}
```

Then:

```json
{
  "properties": {
    "family": {
      "const": "case-registration"
    }
  }
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-case-command.v3`

<a id="field-family"></a>
## `family`

- Required: `yes`
- Shape: const: `case-registration`

<a id="field-case-anchor"></a>
## `case/anchor`

- Required: `yes`
- Shape: ref: `whisper-case-command.v2.schema.json#/properties/case~1anchor`

<a id="field-exchange"></a>
## `exchange`

- Required: `yes`
- Shape: ref: `whisper-case-command.v2.schema.json#/properties/exchange`

<a id="field-response-public-key"></a>
## `response/public-key`

- Required: `yes`
- Shape: ref: `whisper-case-command.v2.schema.json#/properties/response~1public-key`

<a id="field-control"></a>
## `control`

- Required: `yes`
- Shape: ref: `whisper-case-command.v2.schema.json#/properties/control`

<a id="field-evidence"></a>
## `evidence`

- Required: `yes`
- Shape: ref: `whisper-case-command.v2.schema.json#/properties/evidence`

<a id="field-adc-consent"></a>
## `adc/consent`

- Required: `yes`
- Shape: object
