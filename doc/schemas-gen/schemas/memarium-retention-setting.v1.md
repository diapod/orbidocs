# Memarium-retention-setting.v1

Source schema: [`doc/schemas/memarium-retention-setting.v1.schema.json`](../../schemas/memarium-retention-setting.v1.schema.json)

One complete P091 class map. P036 resolves both maps together and checks class order, uniqueness, applicable settings and change authority.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)
- [`doc/project/40-proposals/091-file-backed-configuration-and-explainable-composition.md`](../../project/40-proposals/091-file-backed-configuration-and-explainable-composition.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-retention-setting.v1` |  |
| [`setting`](#field-setting) | `yes` | enum: `default`, `ceiling` |  |
| [`classes`](#field-classes) | `yes` | array |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "setting": {
      "const": "default"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "classes": {
      "items": {
        "properties": {
          "value": {
            "anyOf": [
              {
                "type": "integer",
                "minimum": 1,
                "maximum": 9007199254740991
              },
              {
                "const": "until-forget"
              }
            ]
          }
        }
      }
    }
  }
}
```

### Rule 2

When:

```json
{
  "properties": {
    "setting": {
      "const": "ceiling"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "classes": {
      "items": {
        "properties": {
          "value": {
            "anyOf": [
              {
                "type": "integer",
                "minimum": 1,
                "maximum": 9007199254740991
              },
              {
                "const": "unbounded"
              }
            ]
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
- Shape: const: `memarium-retention-setting.v1`

<a id="field-setting"></a>
## `setting`

- Required: `yes`
- Shape: enum: `default`, `ceiling`

<a id="field-classes"></a>
## `classes`

- Required: `yes`
- Shape: array
