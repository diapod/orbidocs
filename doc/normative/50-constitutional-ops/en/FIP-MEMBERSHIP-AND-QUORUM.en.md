# Federation of Sealed Chambers - Membership and Quorum

## Document Status

| Field | Value |
| :--- | :--- |
| `policy-id` | `DIA-FIP-QUORUM-001` |
| `type` | Implementing act / membership and quorum |
| `version` | 0.1.0-draft |
| `date` | 2026-03-12 |

---

## 1. Purpose

This document defines the minimal rules of membership, activity, and quorum in
the Federation of Sealed Chambers (`FSC`), so that the unsealing track does not
rely on a single body or an accidental group of jurisdictionally adjacent chambers.

---

## 2. Relation to the General Federation

The `FSC` is a special-purpose federation. It does not replace the general
federation rules from `FEDERATION-MEMBERSHIP-AND-QUORUM.en.md`, but adds extra
requirements for bodies that want to participate in `U2-U3` unsealing.

If a conflict arises, the stricter requirements prevail for the `FSC`.

---

## 3. Chamber Statuses

A chamber may have the status:

- `candidate`,

- `active`,

- `restricted`,

- `suspended`,

- `retired`.

### 3.1. `candidate`

The chamber is undergoing screening, does not participate in `U3` quorum, and may
participate only in observational or test capacity.

### 3.2. `active`

The chamber meets activity, jurisdictional diversity, and security requirements.
It may participate in `U2-U3` quorum.

### 3.3. `restricted`

The chamber remains operational but has temporarily narrowed competencies, for
example only for `U2` or without the right to serve as lead chamber.

### 3.4. `suspended`

The chamber is temporarily excluded from quorum due to conflict of interest,
retaliation, suspected capture, or loss of operational capacity.

### 3.5. `retired`

The chamber has been withdrawn from the federation; it does not participate in new
cases, but may remain part of audits of earlier cases.

---

## 4. Minimal Conditions for `active` Status

1. at least `min_members = 3` qualified chamber members,

2. each of them has `IAL4`,

3. the chamber has IRL jurisdictional standing or a comparable legal contract,

4. the chamber maintains a secure intake channel and custody of secret shares,

5. the chamber passes periodic procedural audit,

6. the chamber is not under the dominant control of a single entity that also
    controls other chambers in the given quorum.

---

## 5. Quorum

### 5.1. For `U2`

The default quorum is `2 of 3` `active` or `restricted` chambers authorized
for `U2`. The approving set must include both of the following.

- At least one chamber is outside the requestor's federation.

- At least one chamber is outside the affected party's jurisdiction.

### 5.2. For `U3`

The default quorum is `3 of 5` `active` chambers. The approving chambers
MUST represent at least three jurisdictions and at least two federations.
No organization may control more than one approving chamber.

### 5.3. Emergency Mode

If `3 of 5` quorum cannot be formed, an emergency `3 of 4` mode is allowed, but
only if:

- one or more chambers are `suspended` due to retaliation, outage, or force majeure,

- all jurisdiction, federation and control requirements of §5.2 still hold,

- the decision is automatically flagged for ex post review.

### 5.4. Effective control of shares

Check the decision quorum and the actual ability to open the evidence
separately. Before activation, after a custody change and before release,
verify who controls shares, administrative access, backups and recovery.
Every set capable of reconstructing the protected link MUST satisfy the
applicable independence and diversity requirements, including in emergency
mode. No single operator or state may control a sufficient set. Unknown
control or a weaker recovery path blocks opening.

Record which constraints the mechanism enforces and which rely on verified
organizational arrangements. Different keys, registered offices or signing
jurisdictions alone cannot establish independence or guarantee resistance
to coercion. Assess whether one authority could compel several offices,
including operators outside the chambers. Record that exposure separately
from the ability to reconstruct a secret from shares. This review gives
chambers no access to other offices' records and no new powers to open
or disclose evidence. Refer any compelled release to independent review
under [the abuse protocol](ABUSE-DISCLOSURE-PROTOCOL.en.md).

### 5.5. Independent appeal

Before the initial approval, verify that another eligible quorum can hear
an appeal under the same safeguards without any chamber involved in the
original decision or its controlling organization. Include replacements
outside the initial pool. With only five chambers in total, a decision by
three leaves too few for an independent three-chamber review. If the
reserve fails, withhold disclosure and keep reversible protection available.

---

## 6. Snapshot of Composition and Conflicts

1. Every `U2-U3` case MUST have an `fip_snapshot_id`.

2. The composition snapshot MUST freeze the list of eligible chambers at the time
    quorum is built.

3. A chamber with conflict of interest is excluded from the case, but does not
    thereby automatically lose global `active` status.

4. Record restricted references to the control assessment and the appeal
    reserve. Recheck both before use. A replacement or appeal creates a new
    snapshot linked to the prior one. Never include secret shares.

---

## 7. Minimal Data Model

```yaml
fip_chamber_record:
  chamber_id: "[chamber identifier]"
  status: "[candidate | active | restricted | suspended | retired]"
  federation_ref: "[federation identifier]"
  jurisdiction_ref: "[jurisdiction identifier]"
  qualified_member_refs:
    - "[IAL4 member identifier]"
  capabilities:
    can_lead_u2: true
    can_lead_u3: true
    can_hold_secret_share: true
  last_audit_at: "[ISO 8601]"
  suspension_reason: null
```

```yaml
fip_snapshot:
  fip_snapshot_id: "[snapshot identifier]"
  case_ref: "[case_id]"
  prior_snapshot_id: "[fip_snapshot_id | null]"
  custody_assessment_ref: "[restricted assessment]"
  appeal_reserve_ref: "[independent quorum plan]"
  eligible_chambers:
    - "[chamber_id]"
  excluded_chambers:
    - chamber_id: "[identifier]"
      reason: "[COI | suspended | unreachable]"
  created_at: "[ISO 8601]"
```

---

## 8. Relations to Other Documents

- `IDENTITY-UNSEALING-BOARD.en.md` defines the role of the `FSC` and `U2-U3`
  thresholds.

- `ROLE-TO-IAL-MATRIX.en.md` defines the minimum `IAL4` for chamber members.

- `FEDERATION-MEMBERSHIP-AND-QUORUM.en.md` remains the general federation act, but
  the `FSC` is its specialized tightening.
