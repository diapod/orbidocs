# Mailbox Retirement Refusal

Source schema: [`doc/schemas/artifact-mailbox-retirement-refusal.v1.schema.json`](../../schemas/artifact-mailbox-retirement-refusal.v1.schema.json)

Recipient-signed refusal for an exact challenge with positive evidence of no INAC attempt.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `artifact-mailbox-retirement-refusal.v1` | Closed mailbox control family. |
| [`request`](#field-request) | `yes` | ref: `urn:orbiplex:schema:artifact-mailbox-retirement-query:v1` | Complete original query echoed without projection. |
| [`outcome`](#field-outcome) | `yes` | const: `recipient-key-retired` | The original epoch is durably retired. |
| [`admission`](#field-admission) | `yes` | const: `not-attempted` | Continuous local coverage proves no INAC call began. |
| [`successor`](#field-successor) | `yes` | ref: `urn:orbiplex:schema:artifact-mailbox-retirement-query:v1#/$defs/epoch-reference` | Current replacement epoch, subject to independent resolution. |
| [`proof`](#field-proof) | `yes` | ref: `#/$defs/proof` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`key-id`](#def-key-id) | string | Canonical P108 agreement or signing key identifier, according to its enclosing field. |
| [`proof`](#def-proof) | object | Composite proof over the closed refusal with proof omitted. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `artifact-mailbox-retirement-refusal.v1`

Closed mailbox control family.

<a id="field-request"></a>
## `request`

- Required: `yes`
- Shape: ref: `urn:orbiplex:schema:artifact-mailbox-retirement-query:v1`

Complete original query echoed without projection.

<a id="field-outcome"></a>
## `outcome`

- Required: `yes`
- Shape: const: `recipient-key-retired`

The original epoch is durably retired.

<a id="field-admission"></a>
## `admission`

- Required: `yes`
- Shape: const: `not-attempted`

Continuous local coverage proves no INAC call began.

<a id="field-successor"></a>
## `successor`

- Required: `yes`
- Shape: ref: `urn:orbiplex:schema:artifact-mailbox-retirement-query:v1#/$defs/epoch-reference`

Current replacement epoch, subject to independent resolution.

<a id="field-proof"></a>
## `proof`

- Required: `yes`
- Shape: ref: `#/$defs/proof`

## Definition Semantics

<a id="def-key-id"></a>
## `$defs.key-id`

- Shape: string

Canonical P108 agreement or signing key identifier, according to its enclosing field.

<a id="def-proof"></a>
## `$defs.proof`

- Shape: object

Composite proof over the closed refusal with proof omitted.
