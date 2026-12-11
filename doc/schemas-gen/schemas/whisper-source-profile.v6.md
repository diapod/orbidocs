# Whisper-source-profile.v6

Source schema: [`doc/schemas/whisper-source-profile.v6.schema.json`](../../schemas/whisper-source-profile.v6.schema.json)

Contextual source profile with signal operations and a distinct SQLite policy for durable two-clock admission.

## Governing Basis

- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline.md)
- [`doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md`](../../project/40-proposals/015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-001-swarm-node-onboarding.md`](../../project/30-stories/story-001-swarm-node-onboarding.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-source-profile.v6` |  |
| [`profile/kind`](#field-profile-kind) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/profile~1kind` |  |
| [`federation/id`](#field-federation-id) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/federation~1id` |  |
| [`issuer/id`](#field-issuer-id) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/issuer~1id` |  |
| [`epoch/anchor`](#field-epoch-anchor) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1anchor` |  |
| [`source/derivation`](#field-source-derivation) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/source~1derivation` |  |
| [`renewal/default`](#field-renewal-default) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/renewal~1default` |  |
| [`key/active-limit`](#field-key-active-limit) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/key~1active-limit` |  |
| [`renewal/consent-limit`](#field-renewal-consent-limit) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/renewal~1consent-limit` |  |
| [`clock/skew-seconds`](#field-clock-skew-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/clock~1skew-seconds` |  |
| [`epoch/seconds`](#field-epoch-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1seconds` |  |
| [`certificate/ttl-seconds`](#field-certificate-ttl-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/certificate~1ttl-seconds` |  |
| [`request/ttl-seconds`](#field-request-ttl-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/request~1ttl-seconds` |  |
| [`status/collection-max-age-seconds`](#field-status-collection-max-age-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/status~1collection-max-age-seconds` |  |
| [`status/emission-max-age-seconds`](#field-status-emission-max-age-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/status~1emission-max-age-seconds` |  |
| [`retention/identifying-seconds`](#field-retention-identifying-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/retention~1identifying-seconds` |  |
| [`retention/reset-buffer-seconds`](#field-retention-reset-buffer-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/retention~1reset-buffer-seconds` |  |
| [`retention/tombstone-seconds`](#field-retention-tombstone-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/retention~1tombstone-seconds` |  |
| [`epoch/certificate-limit`](#field-epoch-certificate-limit) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1certificate-limit` |  |
| [`publication/matrix-time-policy`](#field-publication-matrix-time-policy) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/publication~1matrix-time-policy` |  |
| [`publication/sqlite-time-policy`](#field-publication-sqlite-time-policy) | `yes` | const: `witnessed-deferred-admission-receipt-v1` |  |
| [`source/activation-policy`](#field-source-activation-policy) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/source~1activation-policy` |  |
| [`receipt/key-window-seconds`](#field-receipt-key-window-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/receipt~1key-window-seconds` |  |
| [`receipt/commit-budget-seconds`](#field-receipt-commit-budget-seconds) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/receipt~1commit-budget-seconds` |  |
| [`scope/authorized-uses`](#field-scope-authorized-uses) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/scope~1authorized-uses` |  |
| [`publication/window-start`](#field-publication-window-start) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/publication~1window-start` |  |
| [`publication/window-end`](#field-publication-window-end) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/publication~1window-end` |  |
| [`scope/use-selection`](#field-scope-use-selection) | `yes` | ref: `whisper-source-profile.v5.schema.json#/properties/scope~1use-selection` |  |
| [`request/uniform-uses`](#field-request-uniform-uses) | `no` | ref: `whisper-source-profile.v5.schema.json#/properties/request~1uniform-uses` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`signalForProfile`](#def-signalforprofile) | unspecified |  |

## Conditional Rules

### Rule 1

Constraint:

```json
{
  "$ref": "whisper-source-profile.v5.schema.json#/allOf/0"
}
```

### Rule 2

Constraint:

```json
{
  "$ref": "whisper-source-profile.v5.schema.json#/allOf/1"
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-source-profile.v6`

<a id="field-profile-kind"></a>
## `profile/kind`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/profile~1kind`

<a id="field-federation-id"></a>
## `federation/id`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/federation~1id`

<a id="field-issuer-id"></a>
## `issuer/id`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/issuer~1id`

<a id="field-epoch-anchor"></a>
## `epoch/anchor`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1anchor`

<a id="field-source-derivation"></a>
## `source/derivation`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/source~1derivation`

<a id="field-renewal-default"></a>
## `renewal/default`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/renewal~1default`

<a id="field-key-active-limit"></a>
## `key/active-limit`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/key~1active-limit`

<a id="field-renewal-consent-limit"></a>
## `renewal/consent-limit`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/renewal~1consent-limit`

<a id="field-clock-skew-seconds"></a>
## `clock/skew-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/clock~1skew-seconds`

<a id="field-epoch-seconds"></a>
## `epoch/seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1seconds`

<a id="field-certificate-ttl-seconds"></a>
## `certificate/ttl-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/certificate~1ttl-seconds`

<a id="field-request-ttl-seconds"></a>
## `request/ttl-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/request~1ttl-seconds`

<a id="field-status-collection-max-age-seconds"></a>
## `status/collection-max-age-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/status~1collection-max-age-seconds`

<a id="field-status-emission-max-age-seconds"></a>
## `status/emission-max-age-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/status~1emission-max-age-seconds`

<a id="field-retention-identifying-seconds"></a>
## `retention/identifying-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/retention~1identifying-seconds`

<a id="field-retention-reset-buffer-seconds"></a>
## `retention/reset-buffer-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/retention~1reset-buffer-seconds`

<a id="field-retention-tombstone-seconds"></a>
## `retention/tombstone-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/retention~1tombstone-seconds`

<a id="field-epoch-certificate-limit"></a>
## `epoch/certificate-limit`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/epoch~1certificate-limit`

<a id="field-publication-matrix-time-policy"></a>
## `publication/matrix-time-policy`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/publication~1matrix-time-policy`

<a id="field-publication-sqlite-time-policy"></a>
## `publication/sqlite-time-policy`

- Required: `yes`
- Shape: const: `witnessed-deferred-admission-receipt-v1`

<a id="field-source-activation-policy"></a>
## `source/activation-policy`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/source~1activation-policy`

<a id="field-receipt-key-window-seconds"></a>
## `receipt/key-window-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/receipt~1key-window-seconds`

<a id="field-receipt-commit-budget-seconds"></a>
## `receipt/commit-budget-seconds`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/receipt~1commit-budget-seconds`

<a id="field-scope-authorized-uses"></a>
## `scope/authorized-uses`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/scope~1authorized-uses`

<a id="field-publication-window-start"></a>
## `publication/window-start`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/publication~1window-start`

<a id="field-publication-window-end"></a>
## `publication/window-end`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/publication~1window-end`

<a id="field-scope-use-selection"></a>
## `scope/use-selection`

- Required: `yes`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/scope~1use-selection`

<a id="field-request-uniform-uses"></a>
## `request/uniform-uses`

- Required: `no`
- Shape: ref: `whisper-source-profile.v5.schema.json#/properties/request~1uniform-uses`

## Definition Semantics

<a id="def-signalforprofile"></a>
## `$defs.signalForProfile`

- Shape: unspecified
