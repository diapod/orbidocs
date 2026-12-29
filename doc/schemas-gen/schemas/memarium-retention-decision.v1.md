# Memarium-retention-decision.v1

Source schema: [`doc/schemas/memarium-retention-decision.v1.schema.json`](../../schemas/memarium-retention-decision.v1.schema.json)

P036 decision in owner custody. Validate the original anchor, exact class, resolution identities, revision and horizon against current owner inputs.

## Governing Basis

- [`doc/project/40-proposals/036-memarium.md`](../../project/40-proposals/036-memarium.md)
- [`doc/project/40-proposals/091-file-backed-configuration-and-explainable-composition.md`](../../project/40-proposals/091-file-backed-configuration-and-explainable-composition.md)

## Project Lineage

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `memarium-retention-decision.v1` |  |
| [`space`](#field-space) | `yes` | enum: `personal`, `public` |  |
| [`record/kind`](#field-record-kind) | `yes` | string |  |
| [`target/kind`](#field-target-kind) | `yes` | enum: `entry`, `fact`, `removable-link` |  |
| [`target/ref`](#field-target-ref) | `yes` | string |  |
| [`recorded/at`](#field-recorded-at) | `yes` | string |  |
| [`decision/ref`](#field-decision-ref) | `yes` | string |  |
| [`decision/revision`](#field-decision-revision) | `yes` | integer |  |
| [`decided/at`](#field-decided-at) | `yes` | string |  |
| [`actor/ref`](#field-actor-ref) | `yes` | string |  |
| [`reason`](#field-reason) | `yes` | enum: `default`, `explicit`, `extension`, `ceiling-reduction` |  |
| [`requested`](#field-requested) | `yes` | unspecified |  |
| [`effective`](#field-effective) | `yes` | unspecified |  |
| [`clamped`](#field-clamped) | `yes` | boolean |  |
| [`ceiling`](#field-ceiling) | `yes` | unspecified |  |
| [`resolution/id`](#field-resolution-id) | `yes` | string |  |

## Conditional Rules

### Rule 1

When:

```json
{
  "properties": {
    "record/kind": {
      "const": "whisper-authored-reference"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "space": {
      "const": "personal"
    },
    "target/kind": {
      "const": "removable-link"
    },
    "requested": {
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    },
    "effective": {
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    },
    "ceiling": {
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    }
  }
}
```

### Rule 2

When:

```json
{
  "properties": {
    "target/kind": {
      "const": "removable-link"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "record/kind": {
      "const": "whisper-authored-reference"
    }
  }
}
```

### Rule 3

When:

```json
{
  "properties": {
    "requested": {
      "const": "until-forget"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "effective": {
      "const": "until-forget"
    },
    "ceiling": {
      "const": "unbounded"
    }
  }
}
```

### Rule 4

When:

```json
{
  "properties": {
    "requested": {
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    }
  }
}
```

Then:

```json
{
  "properties": {
    "effective": {
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    }
  }
}
```

### Rule 5

When:

```json
{
  "properties": {
    "ceiling": {
      "const": "unbounded"
    }
  }
}
```

Then:

```json
{
  "properties": {
    "clamped": {
      "const": false
    }
  }
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `memarium-retention-decision.v1`

<a id="field-space"></a>
## `space`

- Required: `yes`
- Shape: enum: `personal`, `public`

<a id="field-record-kind"></a>
## `record/kind`

- Required: `yes`
- Shape: string

<a id="field-target-kind"></a>
## `target/kind`

- Required: `yes`
- Shape: enum: `entry`, `fact`, `removable-link`

<a id="field-target-ref"></a>
## `target/ref`

- Required: `yes`
- Shape: string

<a id="field-recorded-at"></a>
## `recorded/at`

- Required: `yes`
- Shape: string

<a id="field-decision-ref"></a>
## `decision/ref`

- Required: `yes`
- Shape: string

<a id="field-decision-revision"></a>
## `decision/revision`

- Required: `yes`
- Shape: integer

<a id="field-decided-at"></a>
## `decided/at`

- Required: `yes`
- Shape: string

<a id="field-actor-ref"></a>
## `actor/ref`

- Required: `yes`
- Shape: string

<a id="field-reason"></a>
## `reason`

- Required: `yes`
- Shape: enum: `default`, `explicit`, `extension`, `ceiling-reduction`

<a id="field-requested"></a>
## `requested`

- Required: `yes`
- Shape: unspecified

<a id="field-effective"></a>
## `effective`

- Required: `yes`
- Shape: unspecified

<a id="field-clamped"></a>
## `clamped`

- Required: `yes`
- Shape: boolean

<a id="field-ceiling"></a>
## `ceiling`

- Required: `yes`
- Shape: unspecified

<a id="field-resolution-id"></a>
## `resolution/id`

- Required: `yes`
- Shape: string
