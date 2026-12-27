# Agora-topic-slice-manifest.v1

Source schema: [`doc/schemas/agora-topic-slice-manifest.v1.schema.json`](../../schemas/agora-topic-slice-manifest.v1.schema.json)

Portable P035 commitment. Resolve the expected node descriptor and grant locally. A schema-valid example carries placeholder signatures and confers no authority.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-topic-slice-manifest.v1` |  |
| [`core`](#field-core) | `yes` | ref: `agora-topic-slice-core.v1.schema.json` |  |
| [`declaration`](#field-declaration) | `yes` | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-topic-slice-manifest.v1`

<a id="field-core"></a>
## `core`

- Required: `yes`
- Shape: ref: `agora-topic-slice-core.v1.schema.json`

<a id="field-declaration"></a>
## `declaration`

- Required: `yes`
- Shape: object
