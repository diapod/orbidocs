# DIA Unsealing Case Model

## Document Status

| Field | Value |
| :--- | :--- |
| `policy-id` | `DIA-UNSEAL-CASE-001` |
| `type` | Implementing act / data model |
| `version` | 0.1.0-draft |
| `date` | 2026-03-12 |
| `procedure review` | Proposed amendments of 2026-12-16 for protected cases, pending adoption. |

---

## 1. Purpose

This document defines the minimal shared `unseal_case` model for `U1-U3`
procedures, so that the evidentiary, appeal, and audit tracks speak one common
language of data.

It does not replace the thresholds or competencies defined in
`IDENTITY-UNSEALING-BOARD.en.md`, `ABUSE-DISCLOSURE-PROTOCOL.en.md`, and
`PANEL-SELECTION-PROTOCOL.en.md`; it gives them a shared case structure.

---

## 2. Scope

The `unseal_case` model covers:

- requests to enforce a measure without disclosing an identity,

- exceptional requests to descend `nym -> node-id` for infrastructure abuse,

- requests to descend `node-id -> custodian_ref`,

- requests to descend `node-id -> root-identity`,

- appeals, reviews, and expiry of such decisions,

- minimal fields required for traceability, retention, and notifications.

---

## 3. Definitions

1. `unseal_case`

    A case concerning one act and the minimum disclosure, if any, required
    to carry out an authorized operation.

2. `requested_scope`

    The requested disclosure is `none`, `node_id`, `custodian_ref` or
    `root_identity`. `none` is the explicit default for `U1`.

3. `requestor_ref`

    The procedural identifier of the requesting party.

4. `affected_ref`

    The identifier of the affected party at the layer currently known to the
    system, such as `nym_id` or `node_id`.

5. `case_state`

    The lifecycle state of the case: `draft`, `submitted`, `screened`, `active`,
    `decided`, `appealed`, `stayed`, `expired`, `closed`.

6. `requested_effect`

    The exact operation and limits sought under a specific mandate. The
    executor may be able to act without revealing identity to the panel.

---

## 4. Rules

1. Every unsealing case MUST have a single stable `case_id`.

2. Every request MUST declare `requested_effect`, `requested_scope` and
    `current_known_scope`. Absence of any of them invalidates the request.

3. Every case MUST point to its constitutional and implementing basis.
    Bind each request to its mandate and its expiry.

4. Every case MUST distinguish between:

    - signals,

    - indications,

    - evidence,

    - decisions,

    - enforcement effects.

5. Each change of purpose, effect, recipient or scope, including
    `none` to `node_id`, requires a new request and decision in the same
    case. Preserve the earlier records. A separate mandate under §4.5
    of the unsealing rules may be referenced privately. No `U1-U3` scope
    grants disclosure of `participant-id`. The internal check in §2.1 of
    the unsealing rules must leave no identity in the case record.

6. Record the expiry of each authority and a private notice receipt. The
    appeal window runs from confirmed delivery. Before release, record
    clearance under §9 of the unsealing rules, including the outcome of
    any objection. An urgent exception must record grounds, approval,
    deadlines for notice and independent review, and their actual outcomes.
    A decision alone never authorizes release while a stay is in force.

7. The record is not a shared view. Give each recipient only the facts
    needed for their role and references usable for that case and audience.
    The person harmed receives a remedy receipt. A confirming panel receives
    the current grounds and the authorized threshold result. Keep the
    underlying series and conflict checks private. For appeals apply
    [§9 of the abuse protocol](ABUSE-DISCLOSURE-PROTOCOL.en.md).
    A view chosen after preview must expire with its purpose. Record
    the choice and scope without adding the series to the case file.

8. Record a compelled release in a separate restricted incident under
    §10.1 of that protocol. Keep the actual release distinct from the
    scope granted. Track any notice deferral, review and delivery there.
    Do not retroactively mark a refused request as approved.

### Completeness in protected cases {#case-views}

For protected U1 the minimum model describes one logical case.
Keep `case_id` and the stable history with the responsible owner.
Use local references and the [request checks](IDENTITY-UNSEALING-BOARD.en.md#request-views)
for each audience, including during audit and replay. Verify all
required fields across views. Never export the full record, a common
key or a reusable digest to prove completeness.

---

## 5. Minimal Data Model

```yaml
unseal_case:
  case_id: "[stable case identifier]"
  policy_id: "DIA-UNSEAL-CASE-001"
  constitution_basis:
    - "Art. III"
    - "Art. X"
  source_documents:
    - "IDENTITY-UNSEALING-BOARD.en.md"
    - "ABUSE-DISCLOSURE-PROTOCOL.en.md"
  request_id: "[request under review]"
  mandate_ref: "[specific authority]"
  act_ref: "[act]"
  requested_effect: "[operation and limits]"
  requested_scope: "[none | node_id | custodian_ref | root_identity]"
  purpose: "[specific purpose]"
  recipient_ref: "[authorized recipient]"
  current_known_scope: "[nym | node_id | custodian_ref]"
  case_state: "[draft | submitted | screened | active | decided | appealed | stayed | expired | closed]"
  requestor_ref: "[requestor procedural identifier]"
  affected_ref:
    kind: "[nym | node_id]"
    value: "[identifier]"
  federation_ref: "[federation identifier or null]"
  jurisdiction_refs:
    - "[jurisdiction identifier]"
  stake_level: "S2"
  evidence_level: "E2"
  current_signal:
    summary: "[brief summary of present signal]"
    observed_at: "[ISO 8601]"
    continuity_claim: false
  evidence_bundle_refs:
    - "[evidence bundle reference]"
  decision_refs:
    - "[decision reference]"
  sanction_refs:
    - "[sanction reference]"
  legal_notice_refs:
    - "[reference or []]"
  coi_check_ref: "[COI check reference]"
  panel_ref: "[panel or FSC quorum reference]"
  created_at: "[ISO 8601]"
  updated_at: "[ISO 8601]"
  appeal_window:
    opens_at: "[ISO 8601 | null]"
    closes_at: "[ISO 8601 | null]"
  expiry: "[ISO 8601]"
  retention_profile: "[short | medium | long | legal_hold]"
```

---

## 6. Decisions Within the Case

Each decision MUST have its own record. For approved blind enforcement
both scopes remain `none`. For example, an executor can confirm a rate
limit without identifying its subject. `scope_granted` cannot exceed the
request. Record actual execution and disclosure separately from approval.
A pending notice leaves appeal dates unset. Missing dates do not close
the window.

```yaml
decision_record:
  decision_id: "[decision identifier]"
  case_ref: "[case_id]"
  request_id: "[request with effect, scope and recipient]"
  fip_snapshot_id: "[required for U2 and U3 | null]"
  threshold_applied: "[U1 | U2 | U3]"
  outcome: "[approved | denied | partial | stayed | remand]"
  scope_granted: "[none | node_id | custodian_ref | root_identity]"
  rationale: "[brief rationale]"
  signer_refs:
    - "[role or body]"
  decided_at: "[ISO 8601]"
  expiry: "[ISO 8601]"
  appealable_until: "[ISO 8601 | null]"
  review_refs: []  # notice, objection, stay, urgent exception, review
  disclosure_refs: []  # actual releases only
  side_effect_refs:
    - "[sanction / notification / block]"
```

---

## 7. Retention Rules

1. An `unseal_case` MUST have a retention profile adequate to its stakes and
    effects.

2. Cases closed with denial and no further effects SHOULD have shorter retention
    than cases closed at `U2` or `U3`.

3. A `U3` decision record MUST be covered by at least `legal_hold` retention or an
    equivalent secured archive mode.

4. Retaining a decision never extends the authority or preserves a reusable
    link by default. Keep the receipt and protected references separate from
    sealed evidence. Apply opening and erasure deadlines to recovery copies
    as well. A hold must have its own explicit basis, scope and review date.

---

## 8. Relations to Other Documents

- `IDENTITY-UNSEALING-BOARD.en.md` defines thresholds `U1-U3` and competent bodies.

- `ABUSE-DISCLOSURE-PROTOCOL.en.md` defines the conditions for entering a case and
  the range of permitted disclosures.

- `PANEL-SELECTION-PROTOCOL.en.md` defines how a panel is formed if the case does
  not go directly to the `FSC`.

- `TRACE-MINIMUM.pl.md`, once created, should unify the minimal trace for
  `unseal_case` and `decision_record`.
