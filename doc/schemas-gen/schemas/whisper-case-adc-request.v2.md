# Whisper-case-adc-request.v2

Source schema: [`doc/schemas/whisper-case-adc-request.v2.schema.json`](../../schemas/whisper-case-adc-request.v2.schema.json)

Private release commit for the exact public v2 release intent with its protected execution descriptor.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-case-adc-request.v2` |  |
| [`case/anchor`](#field-case-anchor) | `yes` | string |  |
| [`request/id`](#field-request-id) | `yes` | string |  |
| [`condition/original`](#field-condition-original) | `yes` | string |  |
| [`command`](#field-command) | `yes` | object |  |
| [`signer`](#field-signer) | `yes` | string |  |
| [`issued-at`](#field-issued-at) | `yes` | string |  |
| [`not-after`](#field-not-after) | `yes` | string |  |
| [`signature`](#field-signature) | `yes` | string |  |
| [`publication`](#field-publication) | `yes` | object | Exact private executor-signed publication inputs. Required only for release-commit; the execution opening is never part of the Room release. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`intent`](#def-intent) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-case-adc-request.v2`

<a id="field-case-anchor"></a>
## `case/anchor`

- Required: `yes`
- Shape: string

<a id="field-request-id"></a>
## `request/id`

- Required: `yes`
- Shape: string

<a id="field-condition-original"></a>
## `condition/original`

- Required: `yes`
- Shape: string

<a id="field-command"></a>
## `command`

- Required: `yes`
- Shape: object

<a id="field-signer"></a>
## `signer`

- Required: `yes`
- Shape: string

<a id="field-issued-at"></a>
## `issued-at`

- Required: `yes`
- Shape: string

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: string

<a id="field-signature"></a>
## `signature`

- Required: `yes`
- Shape: string

<a id="field-publication"></a>
## `publication`

- Required: `yes`
- Shape: object

Exact private executor-signed publication inputs. Required only for release-commit; the execution opening is never part of the Room release.

## Definition Semantics

<a id="def-intent"></a>
## `$defs.intent`

- Shape: object
