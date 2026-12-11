# Agora-publication-admission-request.v1

Source schema: [`doc/schemas/agora-publication-admission-request.v1.schema.json`](../../schemas/agora-publication-admission-request.v1.schema.json)

A full witnessed SQLite admission request with a signed destination binding. Its author bytes remain inside the existing admission material.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `agora-publication-admission-request.v1` |  |
| [`submission`](#field-submission) | `yes` | ref: `agora-publication-submission.v1.schema.json` |  |
| [`admission`](#field-admission) | `yes` | ref: `agora-admission-request.v1.schema.json` |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `agora-publication-admission-request.v1`

<a id="field-submission"></a>
## `submission`

- Required: `yes`
- Shape: ref: `agora-publication-submission.v1.schema.json`

<a id="field-admission"></a>
## `admission`

- Required: `yes`
- Shape: ref: `agora-admission-request.v1.schema.json`
