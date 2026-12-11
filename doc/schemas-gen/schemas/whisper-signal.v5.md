# Whisper-signal.v5

Source schema: [`doc/schemas/whisper-signal.v5.schema.json`](../../schemas/whisper-signal.v5.schema.json)

Contextual publication, correction or retraction. A retraction excludes only its signing source in this scope.

## Governing Basis

- [`doc/project/40-proposals/013-whisper-social-signal-exchange.md`](../../project/40-proposals/013-whisper-social-signal-exchange.md)
- [`doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`](../../project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)

## Project Lineage

### Stories

- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `whisper-signal.v5` |  |
| [`signal/op`](#field-signal-op) | `yes` | enum: `publish`, `correct`, `retract` | The signed operation. Its effect is scoped to the verified source, profile, context and epoch. |
| [`signal/target`](#field-signal-target) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1related-to/items/properties/record~1id` | The predecessor of a correction or the reader anchor of a retraction. |
| [`signal/polarity`](#field-signal-polarity) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1polarity` |  |
| [`epistemic/class`](#field-epistemic-class) | `no` | ref: `whisper-signal.v4.schema.json#/properties/epistemic~1class` |  |
| [`signal/text`](#field-signal-text) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1text` |  |
| [`signal/text-native`](#field-signal-text-native) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1text-native` |  |
| [`signal/text-native-lang`](#field-signal-text-native-lang) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1text-native-lang` |  |
| [`topic/class`](#field-topic-class) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/topic~1class` |  |
| [`signal/similarity-key`](#field-signal-similarity-key) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/signal~1similarity-key` |  |
| [`context/facets`](#field-context-facets) | `no` | ref: `whisper-signal.v4.schema.json#/properties/context~1facets` |  |
| [`confidence`](#field-confidence) | `no` | ref: `whisper-signal.v4.schema.json#/properties/confidence` |  |
| [`disclosure/scope`](#field-disclosure-scope) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/disclosure~1scope` |  |
| [`source/class`](#field-source-class) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/source~1class` |  |
| [`source/signal-kinds`](#field-source-signal-kinds) | `no` | ref: `whisper-signal.v4.schema.json#/properties/source~1signal-kinds` |  |
| [`signal/grade`](#field-signal-grade) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1grade` |  |
| [`routing/profile`](#field-routing-profile) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/routing~1profile` |  |
| [`routing/failure-mode`](#field-routing-failure-mode) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/routing~1failure-mode` |  |
| [`relay/acceptable-classes`](#field-relay-acceptable-classes) | `no` | ref: `whisper-signal.v4.schema.json#/properties/relay~1acceptable-classes` |  |
| [`forwarding/max-hops`](#field-forwarding-max-hops) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/forwarding~1max-hops` |  |
| [`forwarding/budget`](#field-forwarding-budget) | `no` | ref: `whisper-signal.v4.schema.json#/properties/forwarding~1budget` |  |
| [`profile/digest`](#field-profile-digest) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/profile~1digest` |  |
| [`context/digest`](#field-context-digest) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/context~1digest` |  |
| [`epoch`](#field-epoch) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/epoch` |  |
| [`epoch/end`](#field-epoch-end) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/epoch~1end` |  |
| [`source/ref`](#field-source-ref) | `yes` | ref: `whisper-signal.v4.schema.json#/properties/source~1ref` |  |
| [`embargo/manifest-digest`](#field-embargo-manifest-digest) | `no` | ref: `whisper-signal.v4.schema.json#/properties/embargo~1manifest-digest` |  |
| [`case/continuity-key-digest`](#field-case-continuity-key-digest) | `no` | ref: `whisper-signal.v4.schema.json#/properties/case~1continuity-key-digest` |  |
| [`case/status-authority`](#field-case-status-authority) | `no` | ref: `whisper-signal.v4.schema.json#/properties/case~1status-authority` |  |
| [`case/not-after`](#field-case-not-after) | `no` | ref: `whisper-signal.v4.schema.json#/properties/case~1not-after` |  |
| [`origin/source-kinds`](#field-origin-source-kinds) | `no` | ref: `whisper-signal.v4.schema.json#/properties/origin~1source-kinds` |  |
| [`origin/collection-method`](#field-origin-collection-method) | `no` | ref: `whisper-signal.v4.schema.json#/properties/origin~1collection-method` |  |
| [`origin/processing`](#field-origin-processing) | `no` | ref: `whisper-signal.v4.schema.json#/properties/origin~1processing` |  |
| [`origin/coverage`](#field-origin-coverage) | `no` | ref: `whisper-signal.v4.schema.json#/properties/origin~1coverage` |  |
| [`disclosure/original`](#field-disclosure-original) | `no` | ref: `whisper-signal.v4.schema.json#/properties/disclosure~1original` |  |
| [`signal/related-to`](#field-signal-related-to) | `no` | ref: `whisper-signal.v4.schema.json#/properties/signal~1related-to` |  |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`statement`](#def-statement) | unspecified |  |

## Conditional Rules

### Rule 1

Constraint:

```json
{
  "$ref": "whisper-signal.v4.schema.json#/allOf/0"
}
```

### Rule 2

Constraint:

```json
{
  "$ref": "whisper-signal.v4.schema.json#/allOf/1"
}
```

## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `whisper-signal.v5`

<a id="field-signal-op"></a>
## `signal/op`

- Required: `yes`
- Shape: enum: `publish`, `correct`, `retract`

The signed operation. Its effect is scoped to the verified source, profile, context and epoch.

<a id="field-signal-target"></a>
## `signal/target`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1related-to/items/properties/record~1id`

The predecessor of a correction or the reader anchor of a retraction.

<a id="field-signal-polarity"></a>
## `signal/polarity`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1polarity`

<a id="field-epistemic-class"></a>
## `epistemic/class`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/epistemic~1class`

<a id="field-signal-text"></a>
## `signal/text`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1text`

<a id="field-signal-text-native"></a>
## `signal/text-native`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1text-native`

<a id="field-signal-text-native-lang"></a>
## `signal/text-native-lang`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1text-native-lang`

<a id="field-topic-class"></a>
## `topic/class`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/topic~1class`

<a id="field-signal-similarity-key"></a>
## `signal/similarity-key`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1similarity-key`

<a id="field-context-facets"></a>
## `context/facets`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/context~1facets`

<a id="field-confidence"></a>
## `confidence`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/confidence`

<a id="field-disclosure-scope"></a>
## `disclosure/scope`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/disclosure~1scope`

<a id="field-source-class"></a>
## `source/class`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/source~1class`

<a id="field-source-signal-kinds"></a>
## `source/signal-kinds`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/source~1signal-kinds`

<a id="field-signal-grade"></a>
## `signal/grade`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1grade`

<a id="field-routing-profile"></a>
## `routing/profile`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/routing~1profile`

<a id="field-routing-failure-mode"></a>
## `routing/failure-mode`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/routing~1failure-mode`

<a id="field-relay-acceptable-classes"></a>
## `relay/acceptable-classes`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/relay~1acceptable-classes`

<a id="field-forwarding-max-hops"></a>
## `forwarding/max-hops`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/forwarding~1max-hops`

<a id="field-forwarding-budget"></a>
## `forwarding/budget`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/forwarding~1budget`

<a id="field-profile-digest"></a>
## `profile/digest`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/profile~1digest`

<a id="field-context-digest"></a>
## `context/digest`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/context~1digest`

<a id="field-epoch"></a>
## `epoch`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/epoch`

<a id="field-epoch-end"></a>
## `epoch/end`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/epoch~1end`

<a id="field-source-ref"></a>
## `source/ref`

- Required: `yes`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/source~1ref`

<a id="field-embargo-manifest-digest"></a>
## `embargo/manifest-digest`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/embargo~1manifest-digest`

<a id="field-case-continuity-key-digest"></a>
## `case/continuity-key-digest`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/case~1continuity-key-digest`

<a id="field-case-status-authority"></a>
## `case/status-authority`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/case~1status-authority`

<a id="field-case-not-after"></a>
## `case/not-after`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/case~1not-after`

<a id="field-origin-source-kinds"></a>
## `origin/source-kinds`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/origin~1source-kinds`

<a id="field-origin-collection-method"></a>
## `origin/collection-method`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/origin~1collection-method`

<a id="field-origin-processing"></a>
## `origin/processing`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/origin~1processing`

<a id="field-origin-coverage"></a>
## `origin/coverage`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/origin~1coverage`

<a id="field-disclosure-original"></a>
## `disclosure/original`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/disclosure~1original`

<a id="field-signal-related-to"></a>
## `signal/related-to`

- Required: `no`
- Shape: ref: `whisper-signal.v4.schema.json#/properties/signal~1related-to`

## Definition Semantics

<a id="def-statement"></a>
## `$defs.statement`

- Shape: unspecified
