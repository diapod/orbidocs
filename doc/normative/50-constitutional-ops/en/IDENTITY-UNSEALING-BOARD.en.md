# Federation of Sealed Chambers and Identity Unsealing in DIA

## Document Status

| Field | Value |
| :--- | :--- |
| `policy-id` | `DIA-SEAL-BOARD-001` |
| `type` | Implementing act (Level 3 of the normative hierarchy) |
| `version` | 0.1.0-draft |
| `basis` | Art. IV.7-10, Art. X.7-13, Art. XVI of the DIA Constitution; `ROOT-IDENTITY-AND-NYMS.en.md`; `ABUSE-DISCLOSURE-PROTOCOL.en.md`; `FIP-MEMBERSHIP-AND-QUORUM.en.md`; `UNSEAL-CASE-MODEL.en.md` |
| `mechanism status` | Proposed rules pending adoption. The split-knowledge technique remains deployment-specific. |
| `procedure review` | Proposed amendments of 2026-12-16 for protected cases, pending adoption. |

---

## 1. Purpose of the Document

This document defines:

- the Federation of Sealed Chambers as a distributed constitutional IRL organ,
- enforcement without disclosure and exceptional descent `nym -> node-id`,
- thresholds for unsealing `node-id -> root-identity`,
- rules of redundancy, quorum, jurisdictional diversification, and split knowledge,
- the minimum audit trace and appeals track.

Its purpose is to enable accountability without creating a single point of pressure,
retaliation, or capture.

---

## 2. Basic Rule

1. Not every abuse requires knowing `root-identity`.

2. Start with local protection at the `nym` level. If insufficient, seek
    a bounded effect without disclosing identity. Decide the sanction and
    any disclosure separately. Each must meet its own threshold.

3. `root-identity` may be discovered only when:

    - identification of `node-id` alone is insufficient to protect people, the
     community, or procedural integrity,

    - the grounds and evidence satisfy §4.4,

    - the decision passes through the Federation of Sealed Chambers.

4. No single chamber may be the sole holder of full unsealing capability.

### 2.1. Mandate and actual access

Assess legal and organizational independence separately from technical
access. Identify the controlling operators, jurisdictions and parties
able to combine records, including through administration and recovery.
A prohibition on joining records does not make the join impossible.
A technical ability to join them confers no authority.

The ability to enforce a measure alone MUST confer neither authority
nor technical means to identify the author of an act. Any necessary
internal access requires a separate mandate and a limited purpose.
Enumerate every exception in the trust notice before enrollment.
An audit MUST test actual access against these declared limits. Any
undeclared access blocks the affected operation.

The first proposed exception concerns private execution.
An expressly appointed private executor may need to recognize the
participant internally to check the original authorization and act on
the correct entitlement. It receives neither the nym nor information
identifying the public act. It may not disclose the participant or
open a separate identity deposit. Collusion or coordinated compulsion
involving the executor and the evidence custodians could still reveal
the link. Explain that risk and the actual separation of duties before
the person decides to proceed. This exception ends with the check.
Routine replenishment of sealed return addresses must never identify
the participant to the executor. Explain the three risks before
enrollment. Storage can link uses of a return pool within an epoch.
A seed copied during the isolated check could link epochs until the
enrollment revision changes and the seed rotates. With symmetric
authentication a copy could also authenticate a substitute address.
Eligibility briefly knows which locator belongs to which participant.
Combining this knowledge with the executor's dispatch records could
reveal who receives notices and when.
Rotation cannot undo past observations. None of these risks authorizes
retention or a lookup.

The second exception concerns the eligibility office. It knows the
participant and, while a measure applies, the affected operation,
scope and end time. It receives no case reference, grounds, nym,
finding, score, threshold result, procedural stage or review history.
The effect and its timing can still suggest a stage. In a sparse
topic the office may match active handles and the timing of the
measure to public status changes and infer a slot, nym and act.
Disclose this risk before enrollment. Batch instructions on the
same fixed schedule as status releases, within the withdrawal bound.
The office must have no access to notice contents or appeal activity.

Disclose the separate risk of Whisper reservations before enrollment,
on material change and before consent to batch issuance or refill. The
eligibility office sees the participant, context, epoch and reservation
time. The issuer sees the nym, context, epoch and timing. A known
descriptor can reveal the matter through the public certificate.
Even without a case, eligibility may infer authorship when only one
person reserved that context in the epoch. A batch reveals intended
matters together in advance, including those never published. A
reservation alone proves no publication. This risk confers no right
to identify authors, search for links or extend retention.

---

## 3. Constitutional Model

### 3.1. Federation of Sealed Chambers

The Federation of Sealed Chambers (`FSC`) is a federation of independent IRL
chambers that:

- operate under a shared minimum constitutional standard,
- are distributed across jurisdictions,
- are subject to audit and conflict-of-interest rules,
- participate in unsealing root identity only through multi-chamber quorum.

### 3.2. Scope of Chamber Competence

A chamber may:

- receive and register unsealing requests,
- verify formal completeness and entry thresholds,
- co-decide on descent `node-id -> root-identity`,
- hold a share in split-knowledge material,
- maintain an audit trace of its decisions.

A chamber may not:

- independently conduct ordinary reputation disputes,
- replace ad-hoc panels or federation governance,
- unseal `root-identity` by itself,
- use identity material beyond the scope of a concrete procedure.

### 3.3. Redundancy

1. `FSC` SHOULD consist of many chambers globally.

2. Unsealing `root-identity` MUST require a small ad-hoc quorum composed of
    several chambers, not action by the entire federation at once.

3. The concrete minima for membership, statuses, and quorum are defined by
    `FIP-MEMBERSHIP-AND-QUORUM.en.md`.

4. A federation MAY tighten these minima, but may not loosen them.

---

## 4. Disclosure Thresholds

### 4.1. `U0` - no descent

The case remains at the `nym` level. Only local measures are allowed:

- rate limiting,
- contextual isolation,
- local mute,
- blocking of a single action,
- monitoring.

### 4.2. `U1` – enforcement without disclosure

Require at least `S2`, `E2`, a conflict check and co-signatures from two
independent case roles. Bind the authority to one case, one verified act,
a purpose, an authorized executor and an expiry. A complaint or a dispute
over the truth of a report alone cannot justify opening.

By default, `requested_scope` and `scope_granted` are `none`. The executor
receives only the authority needed for the approved effect. Return a
case-specific receipt. Each role is bound by its own limits in §2.1.
Execution MUST NOT open the separate identifying deposit.
Neither the panel nor the complainant receives a reusable subject handle.
No search for or listing of other nyms or stations is permitted. The
sanction limits of the
[abuse protocol](ABUSE-DISCLOSURE-PROTOCOL.en.md) still apply.

Only an infrastructure incident can justify a separate request for
`node_id`. Record why blind enforcement cannot suffice. Disclosure of the
link requires compliance with Art. X.7, at least `S3` and `E3`, independent
multi-role review and §9 safeguards. Hosting a participant alone does
not make the operator responsible for that participant's conduct.

### 4.3. `U2` - descent `node-id -> custodian_ref`

`U2` is the intermediate threshold for cases where identifying the procedurally
responsible subject is necessary, but primary identity is not yet required.

Here, `custodian_ref` means a durable procedural handle to the custodian of a
`node-id`, such as a `persistent_nym` or a federation-level `procedural_ref`.
It does not automatically mean `anchor-identity` or `root-identity`.

Minimum threshold:

- `stake-level >= S3`,

- `evidence-level >= E3`,

- COI control,

- multi-role co-signature,

- justification that `node-id` alone is insufficient.

Permitted effects:

- disclosure of `custodian_ref` to authorized parties,
- blocking of roles or permissions at the custodian level,
- preparation of an application to `FSC`.

### 4.4. `U3` - full unsealing `node-id -> root-identity`

`U3` is the highest threshold.

Minimum threshold:

- `stake-level >= S3` and `evidence-level >= E3` where a legal duty exists or a
  lasting harm cannot be stopped by infrastructure sanctions alone,

or

- `stake-level >= S4` and `evidence-level >= E3` in other cases.

Additionally required are:

- absence of a less invasive path to the goal,

- decision by `FSC` quorum,

- narrowly bounded disclosure scope,

- a demonstrably available independent appeal quorum.

### 4.5. Attribution to a participant

No `U1-U3` decision authorizes disclosure of `participant-id`. The check
in §2.1 must not reveal who performed the public act. Attribution
of one act to that identifier requires a separate, explicitly adopted
mandate, at least `S3` and `E3`, independent multi-role review, conflict
checks, proof of necessity and the safeguards of §9. Limit the result to
the named recipient, purpose and term. If the result would also identify
the custodian or reveal root identity, the corresponding protections of
`U2` or `U3` apply in addition.

---

## 5. Quorum and Diversification

### 5.1. Minimum Quorum

The default quorum for `U2` and `U3`, as well as chamber statuses and emergency
mode, are defined by `FIP-MEMBERSHIP-AND-QUORUM.en.md`. This document retains
only the rule that full unsealing cannot be performed by a single chamber or by
a quorum lacking jurisdictional and organizational diversity.

### 5.2. Recusals

A chamber must be recused when it:

- has a conflict of interest,
- is in a dependency relationship with the applicant or a party,
- belongs to the same tightly controlled group as another chamber in quorum,
- is subject to a credible signal of compromise.

### 5.3. Emergency Mode

If a chamber is unavailable, intimidated, or under retaliation:

- the case moves to a replacement quorum,
- the event is logged as `seal-body-disruption`,
- the federation activates operational and legal protection.

---

## 6. Split Knowledge

1. No chamber acting alone may recover `node-id -> root-identity`. Verify
    control over shares, backup copies and recovery paths under §5 of
    [the quorum rules](FIP-MEMBERSHIP-AND-QUORUM.en.md).

2. The system SHOULD use a split-knowledge model, such as:

    - threshold encryption,

    - secret sharing,

    - multi-party escrow.

3. Compromise of a single chamber must not by itself enable disclosure of
    `root-identity`.

4. The technical implementation of split knowledge is replaceable, but MUST
    provide:

    - no single point of read access,

    - ability to rotate shares,

    - trace of share use,

    - ability to remove a chamber from the system.

---

## 7. Procedure Flow

### 7.1. Request

A `U1-U3` request MUST contain:

- `case_id`,
- threshold `U`,
- necessity rationale,
- `stake-level` and `evidence-level`,
- COI check result,
- requested effect, act reference, purpose, recipient, expiry and scope,
- indication of less invasive means already used or rejected.

#### Protected U1 requests {#request-views}

Check completeness across authenticated views of one request. Bind
the act, authority, requested effect, purpose, recipient, expiry
and decision to the same evidence with audience-specific proofs.
Keep the case identifier local. Origin and reviewers check the grounds,
custody checks the authorized act and the executor checks the scoped
instruction without seeing that act. Each co-signer verifies the
mandate applicable to their view. Reject missing or mixed approvals.
No common identifier, shared digest or complete plaintext file may
link the views.

Before a ruling, service of a party challenge requires its own finding
of necessity, S2/E2 or higher, conflict checks and two independent
approvals. It grants no authority to record misconduct or apply a
measure. Repeat the checks for each new purpose. A duty to notify
alone never permits opening.

Bind a procedural U1 approval to one roster revision and dispatch.
A new attempt or a changed roster needs fresh approval even before
expiry. An exact retry under the same authorization cannot count as
another attempt. No substitution extends an opening right.

### 7.2. Formal Review

The competent panel or intake chamber verifies:

- completeness,
- admissibility of the threshold,
- whether local or non-disclosing measures suffice,
- whether an obvious conflict of interest or lack of basis exists.

### 7.3. Decision

1. `U1` may be decided within the federation without `FSC`.

2. `U2` requires its own `FSC` quorum. A supervising chamber cannot
    substitute for the quorum.

3. `U3` requires `FSC` quorum.

### 7.4. Scope of Disclosure

Any authorized disclosure remains subject to §9 and MUST be:

- addressed to a specific recipient,
- limited to the minimum necessary,
- bounded by `expiry`,
- subject to trace of downstream use.

---

## 8. Data Model

### 8.1. Chamber Registry

```yaml
seal_chamber_record:
  chamber_id: "[identifier]"
  jurisdiction: "[jurisdiction]"
  federation_affiliation: "[federation or entity]"
  # candidate | active | restricted | suspended | retired
  status: "active"
  public_key: "[public key]"
  trust_class: "constitutional"
  valid_from: "[ISO 8601]"
  valid_until: null
```

### 8.2. Descent Request

```yaml
identity_unsealing_request:
  request_id: "[identifier]"
  case_id: "[case]"
  threshold: "U3"              # U1 | U2 | U3
  target_nym: "[nym_id | null]"
  target_node_id: "[node_id | null]"
  mandate_ref: "[specific authority]"
  act_ref: "[act]"
  requested_effect: "[operation and limits]"
  requested_scope: "[none | node_id | custodian_ref | root_identity]"
  current_known_scope: "[nym | node_id | custodian_ref]"
  purpose: "[specific purpose]"
  recipient_ref: "[authorized recipient]"
  expiry: "[ISO 8601]"
  stake_level: "S4"
  evidence_level: "E3"
  less_invasive_means_checked: true
  coi_check: "pass"
  submitted_by: []
  submitted_at: "[ISO 8601]"
```

### 8.3. Quorum Decision

```yaml
seal_quorum_decision:
  decision_id: "[identifier]"
  request_id: "[reference]"
  chambers: []
  jurisdictions: []
  outcome: "approved"          # approved | denied | partial | stayed | remand
  # none | node_id | custodian_ref | root_identity
  scope_granted: "root_identity"
  fip_snapshot_id: "[required for U2 and U3 | null]"
  expiry: "[ISO 8601]"
  rationale_ref: "[reference]"
  signatures: []
```

---

## 9. Appeal

1. Every affected person must have a private route to object and appeal,
    including after losing a key or permission. Before any irreversible
    disclosure, deliver the proposed scope, grounds, safe evidence summary
    and appeal route under §9 of the abuse protocol. Allow at least 14 days
    from confirmed delivery and withhold disclosure throughout that window.
    A timely objection stays disclosure until independent review. Failed
    delivery, silence of the decision body or an unavailable review panel
    cannot lift the stay. Urgent reversible isolation may proceed under
    its own authority.

2. A fresh panel hears the appeal. For `U2` and `U3`, form a new quorum
    excluding all chambers involved in the original decision. Recheck
    authority, necessity, scope and expiry immediately before release.

3. Only an independently confirmed, imminent risk of serious harm that
    reversible protection cannot avert permits release before notice or
    review. Document necessity and the minimum scope. All evidence, mandate,
    independence and quorum requirements still apply. Policy MUST set hard
    limits in advance for deferred notice and independent review. Require
    both by their deadlines, preserve the full appeal window after delivery,
    and record a missed deadline as a separate incident. Without those
    limits and an available reviewer, refuse early release.

4. The appeal may be based on:

    - counter-evidence,

    - procedural error,

    - conflict of interest,

    - disproportionate disclosure scope,

    - violation of quorum diversification rules.

---

## 10. Relation to Other Documents

- **`ROOT-IDENTITY-AND-NYMS.en.md`**: this document defines the layers `nym -> node-id -> root-identity`; this act defines who may descend between them and at what threshold.
- **`ABUSE-DISCLOSURE-PROTOCOL.en.md`**: `stake-level`, `evidence-level`, infrastructure sanctions, and legal notifications are the shared basis.
- **`IDENTITY-ATTESTATION-AND-RECOVERY.en.md`**: split knowledge and unsealing must remain consistent with prior-attestation memory and the integrity of `anchor-identity`.
