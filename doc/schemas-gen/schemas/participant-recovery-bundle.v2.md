# Participant Recovery Bundle v2

Source schema: [`doc/schemas/participant-recovery-bundle.v2.schema.json`](../../schemas/participant-recovery-bundle.v2.schema.json)

Local P059 copy sealed to the participant's public recovery recipient. Import takes the expected capsule digest from the operator's independent recovery record.

## Governing Basis

- [`doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`](../../project/40-proposals/059-participant-and-nym-key-role-derivation.md)

## Project Lineage

### Requirements

- [`doc/project/50-requirements/requirements-006-node-networking-mvp.md`](../../project/50-requirements/requirements-006-node-networking-mvp.md)
- [`doc/project/50-requirements/requirements-010-middleware-executor.md`](../../project/50-requirements/requirements-010-middleware-executor.md)
- [`doc/project/50-requirements/requirements-011-dator-arca-contracts.md`](../../project/50-requirements/requirements-011-dator-arca-contracts.md)

### Stories

- [`doc/project/30-stories/story-001-swarm-node-onboarding.md`](../../project/30-stories/story-001-swarm-node-onboarding.md)
- [`doc/project/30-stories/story-004-pod-client-onboarding.md`](../../project/30-stories/story-004-pod-client-onboarding.md)
- [`doc/project/30-stories/story-005-whisper-rumor-intake.md`](../../project/30-stories/story-005-whisper-rumor-intake.md)
- [`doc/project/30-stories/story-006-buyer-node-components.md`](../../project/30-stories/story-006-buyer-node-components.md)
- [`doc/project/30-stories/story-006-voluntary-swarm-exchange.md`](../../project/30-stories/story-006-voluntary-swarm-exchange.md)
- [`doc/project/30-stories/story-007-settlement-capable-node.md`](../../project/30-stories/story-007-settlement-capable-node.md)

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `participant-recovery-bundle.v2` |  |
| [`capsule`](#field-capsule) | `yes` | string | Unpadded base64url encoding of the exact OBXVRE01 capsule bytes. |
| [`capsule/sha256`](#field-capsule-sha256) | `yes` | string | Fingerprint for the operator to record separately at export. |
| [`case-keys/results`](#field-case-keys-results) | `yes` | array | Diagnostic result for the optional case projection from the latest cumulative vault. |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `participant-recovery-bundle.v2`

<a id="field-capsule"></a>
## `capsule`

- Required: `yes`
- Shape: string

Unpadded base64url encoding of the exact OBXVRE01 capsule bytes.

<a id="field-capsule-sha256"></a>
## `capsule/sha256`

- Required: `yes`
- Shape: string

Fingerprint for the operator to record separately at export.

<a id="field-case-keys-results"></a>
## `case-keys/results`

- Required: `yes`
- Shape: array

Diagnostic result for the optional case projection from the latest cumulative vault.
