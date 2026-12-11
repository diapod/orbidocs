# Agora-destination-coverage-inspection.local.v1

Source schema: [`doc/schemas/agora-destination-coverage-inspection.local.v1.schema.json`](../../schemas/agora-destination-coverage-inspection.local.v1.schema.json)

Local observation of a stopped SQLite relay. Inspection grants no recovery authority.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-destination-coverage-inspection.local.v1` |  |
| [`inspector/executable-sha256`](#field-inspector-executable-sha256) | `yes` | string | SHA-256 of the inspecting executable, in lowercase hexadecimal as printed by sha256sum. |
| [`scope`](#field-scope) | `yes` | ref: `#/$defs/digest` |  |
| [`observation`](#field-observation) | `yes` | enum: `committed-matched`, `pending-matched`, `ambiguous-pending`, `coverage-unavailable` |  |
| [`sql`](#field-sql) | `yes` | ref: `#/$defs/nullableHead` |  |
| [`fence`](#field-fence) | `yes` | object |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`digest`](#def-digest) | string |  |
| [`nullableHead`](#def-nullablehead) | unspecified |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "observation": {
      "const": "pending-matched"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "sql": {
      "type": "object"
    },
    "fence": {
      "properties": {
        "pending": {
          "type": "object"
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
    "observation": {
      "const": "ambiguous-pending"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "fence": {
      "properties": {
        "pending": {
          "type": "object"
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
    "observation": {
      "const": "committed-matched"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "sql": {
      "type": "object"
    },
    "fence": {
      "properties": {
        "pending": {
          "type": "null"
        },
        "committed": {
          "type": "object"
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
    "observation": {
      "const": "coverage-unavailable"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "fence": {
      "properties": {
        "pending": {
          "type": "null"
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
- Shape: const: `agora-destination-coverage-inspection.local.v1`

<a id="field-inspector-executable-sha256"></a>
## `inspector/executable-sha256`

- Required: `yes`
- Shape: string

SHA-256 of the inspecting executable, in lowercase hexadecimal as printed by sha256sum.

<a id="field-scope"></a>
## `scope`

- Required: `yes`
- Shape: ref: `#/$defs/digest`

<a id="field-observation"></a>
## `observation`

- Required: `yes`
- Shape: enum: `committed-matched`, `pending-matched`, `ambiguous-pending`, `coverage-unavailable`

<a id="field-sql"></a>
## `sql`

- Required: `yes`
- Shape: ref: `#/$defs/nullableHead`

<a id="field-fence"></a>
## `fence`

- Required: `yes`
- Shape: object

## Definition Semantics

<a id="def-digest"></a>
## `$defs.digest`

- Shape: string

<a id="def-nullablehead"></a>
## `$defs.nullableHead`

- Shape: unspecified
