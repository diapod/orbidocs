# DIA Conditional Disclosure of Accountability for Abuse Protocol

## Document Status

| Field | Value |
| :--- | :--- |
| `policy-id` | `DIA-ABUSE-DISC-001` |
| `type` | Implementing act (Level 3 of the normative hierarchy) |
| `version` | 0.1.0-draft |
| `basis` | Art. III.9, Art. X.4-10, Art. XVI.1-3 of the DIA Constitution |
| `date` | 2026-03-12 |
| `procedure review` | Proposed amendments of 2026-12-16 for protected cases, pending adoption. |

---

## 1. Purpose of the Document

This document defines the conditions, scope, and procedure of conditional disclosure
of accountability for ongoing or severe abuse in DIA. Its purpose is not
investigation of the past as such, but protection of people, the community, and
infrastructure against continued, concealed, or severe harm.

The document specifies:

- threshold for entering a case,
- evidentiary standard,
- roles and co-signing requirement,
- scope of permissible disclosure,
- classes of infrastructure sanctions,
- separate authority for enforcement, opening evidence and disclosure,
- mode of appeal,
- conditions for legal notification.

---

## 2. Base Principle

1. Without a credible present-day signal, no general investigation of the user's or
    operator's past is conducted.

2. A credible present-day signal includes at least one of the following:
    - continuation of abuse,
    - concealment of traces or evidence,
    - retaliation, intimidation, or attempted deanonymization,
    - a pattern of violence, corruption, or sabotage,
    - persistence of severe abuse effects,
    - continued benefit from earlier abuse.

3. Once the condition in item 2 is met, the system MAY examine the full genesis of
    the case and the entire chain of actions, including historical ones, provided this
    remains related to the case.

4. The greater the governing role, access to sensitive data, or influence over
    others' reputation, routing, and safety, the stricter the accountability standard
    and the longer the permissible assessment horizon.

---

### 2.1. Protecting a reporter

A dispute over truth, a complaint by the subject of a statement or
negative ratings in any number MUST NOT by themselves justify identifying
a speaker. Reviewing case history requires separate grounds for each
link. Searching other nyms is prohibited. Retaliation, attempted
exposure and abuse of disclosure proceedings require separate review
outside the accused body's control. An unsubstantiated good-faith
report is no offense.

Confidential reporting and requests for help MUST remain accessible
without documents, a phone, a sponsor or a publishing certificate,
including a route independent of a reported operator. Where retaliation
is a real risk, default to an anonymous channel without identity escrow.
If required protection is unavailable, withhold transmission and offer
a safe alternative. Retries must preserve that protection. Separate
publication requires informed consent.

## 3. Stakes and Evidence Thresholds

### 3.1. Stake Level (`stake-level`)

| Level | Meaning | Procedural effect |
| :--- | :--- | :--- |
| `S0` | no meaningful harm or relation to the community | no case |
| `S1` | low harm, no durable effects | observation or local correction |
| `S2` | real harm to procedures, reputation, or individual people | review and possible protective limitations |
| `S3` | severe harm, a pattern of abuse, or significant risk to people or infrastructure | disclosure and infrastructure sanctions may occur |
| `S4` | direct threat to life, health, freedom, or system integrity | immediate isolation and possible legal notification |

### 3.2. Evidence Level (`evidence-level`)

| Level | Meaning | Minimum standard |
| :--- | :--- | :--- |
| `E0` | rumor | no action beyond signal registration |
| `E1` | clue | single signal without independent confirmation |
| `E2` | substantiation | at least two converging signals or one artifact requiring verification |
| `E3` | hard evidence | auditable artifact or two independent sources, one of which is a material trace |
| `E4` | high evidence | multi-source auditable material, coherent in time, authorship, and integrity |

### 3.3. Decision Rules

1. Entering the full history of a case requires at least `S2` and `E2`.

2. Disclosure of identity, facts, or responsibility outside the internal track
    requires at least `S3` and `E3`.

3. Legal notification requires at least `S3` and `E3` if the case concerns a severe
    act violating people, the community, infrastructure, or the integrity of evidence
    or procedures, in particular violence, serious corruption, fraud, theft, extortion,
    retaliation against a whistleblower, deanonymization, or sabotage. For all other
    cases, the default threshold is `S4` and `E3`, unless the applicable law requires a
    lower threshold for mandatory notice.

4. For public-trust roles and operators with access to data or routing, the threshold
    for entering the full history of a case may be lowered to `S2` and `E2`, but the
    threshold for external disclosure remains no lower than `S3` and `E3`.

---

## 4. Roles and Co-Signing Requirement

1. Every case MUST have at least the following roles assigned:
    - `Triage`,
    - `Evidence`,
    - `RedTeam`.

2. External disclosure, `S3+` sanctions, or legal notification require co-signing by
    at least two of the following three roles:
    - `Evidence`,
    - `RedTeam`,
    - `Governance` or `Legal`, if the role exists in the federation.

3. A person with a conflict of interest, dependency relation, personal dispute, or
    financial interest in the case MUST be recused.

4. Absence of the `Legal` role does not block the case, but it does block legal
    notification, unless the federation is under a statutory duty to notify.

5. `U1` defaults to enforcement in one case without disclosing identity.
    Identifying `node-id` requires separate infrastructure grounds under
    the [unsealing rules](IDENTITY-UNSEALING-BOARD.en.md).
    Assess the thresholds for a measure, opening and disclosure separately.
    All applicable minima apply, including those for `I4` and external
    disclosure. `D0` gives the case team no right to learn an identity.

6. Compromise of trusted issuance or evidence custody requires
    independent audit. Apply the profile-specific [emergency procedure
    §3.3](EMERGENCY-ACTIVATION-CRITERIA.en.md). Audit cannot expand
    authority to open evidence.

7. Separate the assessment of one act from the decision on a cumulative
    measure. The merits panel sees the act and necessary evidence without
    the person's history, threshold result or sanction stage. The confirming
    body receives the minimum grounds for the current case, the verified
    threshold result and the proposed measure. Keep the underlying series
    private. A remedy receipt discloses neither the threshold nor the stage.

8. When a measure depends on several findings, exclude everyone who
    adjudicated any contributing finding from independent confirmation.
    Check conflicts privately before selecting the panel and again before
    confirmation. Reveal only eligibility for this assignment. If no
    independent quorum remains, withhold confirmation. No deadline or
    shortage of reviewers relaxes these exclusions. Apply the private
    [screening procedure in §3](PANEL-SELECTION-PROTOCOL.en.md)
    to the full pool, including reserves, before any draw.

9. In protected proceedings require the applicable co-signatures
    separately on every S3+ measure. Sign an individual notice at
    origin regardless of history. Sign a cumulative instruction in
    the authorized execution view. Where independent confirmation
    is required, assign co-signing roles before voting. Require both
    the vote and those approvals. Neither a retrospective assignment
    nor an earlier signature can replace missing authority.

---

## 5. Case Data Model

For protected U1 verify the logical record in
[separate views](UNSEAL-CASE-MODEL.en.md#case-views).
Keep `case-id` local to the responsible owner.

Every case MUST have a minimum record:

| Field | Description |
| :--- | :--- |
| `case-id` | stable case identifier |
| `opened-at` | time when the case was opened |
| `present-signal` | type of present-day signal |
| `stake-level` | stakes assessment `S0-S4` |
| `evidence-level` | evidence assessment `E0-E4` |
| `role-risk` | relation of the case to role and power over others |
| `scope-justification` | justification of data scope and retrospection |
| `coi-check` | result of conflict-of-interest check |
| `multisig-by` | roles and people co-signing the decision |
| `disclosure-scope` | disclosure level `D0-D4` |
| `sanction-level` | infrastructure sanction level |
| `appeal-window` | time window for appeal |
| `retention-class` | material retention class |
| `jurisdiction` | potentially applicable jurisdiction |
| `notification-mode` | legal notification mode or `none` |

---

## 6. Disclosure Scope (`disclosure-scope`)

| Level | Meaning |
| :--- | :--- |
| `D0` | no disclosure outside the case team |
| `D1` | internal disclosure with identity redacted |
| `D2` | federation-level disclosure with pseudonymous attribution and risk description |
| `D3` | identifying disclosure inside the community if necessary for protection of people or infrastructure |
| `D4` | identifying disclosure plus legal notification under section 10 |

1. Scope of disclosure MUST be case-related, proportional, and minimal.

2. Disclosure of personal, relational, or lifestyle material without direct relation
    to the assessed abuse is prohibited.

3. The mere fact of holding a public-trust role does not cancel the principle of
    minimal disclosure; it only increases the scope of accountability and the
    requirement of procedural transparency.

---

## 7. Infrastructure Sanctions (`sanction-level`)

| Level | Meaning |
| :--- | :--- |
| `I0` | no sanction |
| `I1` | warning and monitoring |
| `I2` | permission restriction or suspension of a specific function |
| `I3` | reputational quarantine or role suspension |
| `I4` | routing cut-off, federation block, or node isolation |

1. A sanction MUST correspond to `stake-level`, reversibility of harm, and quality of
    evidence.

2. `I4` requires at least `S3`, `E3`, and co-signing under section 4.

3. A sanction may be imposed before external publication if protection of people or
    integrity of evidence requires it.

4. If a case reveals a recurring mechanism of abuse, the decision SHOULD also
    identify the necessary systemic correction, the party responsible for carrying
    it out, and a deadline for reviewing its effects. If correction exceeds the
    case team's mandate, the decision SHOULD identify the appropriate escalation
    path rather than assign new powers to the team. Protection of those harmed
    MUST NOT wait for systemic repair to be completed, and responsibility MUST NOT
    be transferred to others without individual evidentiary grounds.

5. The prevalence of violations is grounds for reviewing the conditions of
    cooperation, not an independent basis for increasing or reducing sanctions
    against a particular participant. Systemic correction does not replace an
    evidence-based case decision, an appeal path, or the definition of conditions
    for a safe return after repair.

6. <span id="prior-warning"></span>Unless [Article X.10](../../40-constitution/en/CONSTITUTION.en.md#const:art-10.10)
    permits skipping `notice` on explicit evidence of direct danger,
    the person's confirmed receipt of the warning MUST precede the
    act that triggers `restricted`. A policy MAY instead recognize
    verified acceptance of a complete earlier finding notice by the
    person's own endpoint. In that case the verified acceptance MUST
    be recorded strictly before the act. A later ruling cannot make
    a late warning timely.

---

## 8. Retention and Data

1. Case data may be collected only to the extent necessary for signal verification,
    protection of people, preservation of evidence integrity, and performance of legal
    duties.

2. Retention classes:
    - `R0` - dismissed case: 90 days,
    - `R1` - closed case without severe sanction: 2 years,
    - `R2` - case with `I3-I4` sanction: 7 years,
    - `R3` - case under legal hold or legal track: until end of proceedings + 7 years.

3. Material beyond the scope of the case MUST be redacted or deleted without undue
    delay.

4. Data correlates may be used only when their relation to the case is explicitly
    described in `scope-justification`.

5. Case retention never extends deposit access. Preserving specific
    evidence requires a separate decision before cutoff naming the case
    and a final deadline. End unsupported effects if evidence required
    for defense is lost.

---

## 9. Appeal Mode

1. A person covered by disclosure or sanction MUST receive:
    - description of the allegation,
    - information about the evidentiary material to the extent that it does not harm the
     victim, whistleblower, or integrity of the case,
    - deadline and appeal path.

2. Allow at least 14 days (`appeal-window`) from the person's confirmed
    receipt of the complete notice. Endpoint acceptance alone cannot
    start this period. No advocate may accept a warning or confirm
    receipt on the person's behalf.
    Earlier isolation for a direct threat leaves this period intact.
    Failed delivery cannot waive appeal.

3. The appeal is heard by a new composition, excluding people who participated in the
    original decision.

4. An appeal may challenge attribution, merits or effect without the
    former key or a persistent identifier visible to the panel.
    Grounds include counter-evidence, procedural error, mistaken binding,
    a conflict of interest in the case team and disproportionate action
    or disclosure.

5. Before irreversible disclosure the deciding body MUST ensure an
    independent appeal panel is available and stay execution through
    the objection window and resolution of any timely objection.
    An exception requires a documented imminent threat of serious harm,
    no adequate reversible protection and all required approvals.
    Set hard deadlines in advance for independent review and safe notice.
    Delay preserves the right of appeal. If authority expires during a
    stay, a new decision is required before disclosure.

6. An appellant may challenge one finding, its binding or the
    proportionality of a combined measure without showing the series.
    The review body receives the contested item or the rule, verified
    threshold result and effect needed to assess proportionality. It
    may require a private recheck and correction. Withholding the series
    carries no adverse inference. An unsupported effect must end.

7. Only the appellant may choose to present selected items together.
    First show the appellant a private preview of exactly what the named
    reviewers would see, including links they could infer. Require a
    separate, informed choice for that view. Preserve third-party rights.
    This choice cannot authorize unsealing, further use or publication.

8. Before encrypting, the case owner must verify that the person
    authorized this one-time destination. An intermediary's assertion
    alone is insufficient. Require proof of receipt from the person
    before starting the appeal clock. The delivery route carries only
    an opaque envelope. Neither delivery nor possession of that
    envelope proves standing to appeal.

9. A role independent of the case owner, eligibility office and deciding
    panels verifies a one-time proof of standing bound to the case. The
    panel receives only the result of that check. After key loss, the
    person can privately re-establish continuity at the eligibility office
    and obtain fresh return and appeal material. Every reconfirmation
    replaces the sealed return pool on the same regular schedule.
    Only the independent verifier checks the new proof of standing.
    A person subject to an active measure must be able to request notice
    without prior delivery or a case reference. The office receives no
    case information or indication that a notice or appeal is involved.
    Recovery grants no access to other cases.

#### Continuing a protected appeal {#protected-appeal}

At a verified exchange allow the person to establish independent
proof of standing limited to that decision. On filing and for each
reply, verify fresh proof of control and a one-use destination for
the authorized action. The sender receives proof limited to that
dispatch. The panel receives only the standing result. Neither an
expired initial route nor the end of a measure bars filing. Never
reopen an expired binding or extend a record's retention for this
purpose.

If proof is lost, accept the filing independently and preserve its
time. Withhold protected evidence pending verification. Review any
evidence gap, stay enforcement on disputed binding, end unsupported
measures and provide repair. Loss of access never constitutes waiver.

#### Objection after substitute service {#roster-challenge}

After [substitute service](PANEL-SELECTION-PROTOCOL.en.md#due-service)
give the person private notice of the ruling, roster, service grounds,
advocate's response and right to challenge service or composition.
Only the person's confirmed receipt of the complete notice starts
the §9 filing window. Accept an earlier objection. If an independent
panel upholds it, set aside the ruling, correct dependent measures
and rehear before a fresh panel. Preserve existing limits on authority,
evidence and sanctions. If evidence has expired, provide independent
review and repair without restoring access.

### 9.1. Oversight of decision makers

An independent body also reviews refusals, attempted circumvention and
missing notice. A finding of abuse triggers separate proceedings for
sanctions and repair. The harmed person receives safe confirmation of
the outcome and available protection. Publish delayed counts for fixed
periods covering requests, refusals, openings by scope, appeals,
corrections and upheld abuses. Count external demands received, challenged
and fulfilled separately, where publication is permitted. These categories
may overlap. Pool periods or suppress small groups and totals that could
reconstruct hidden values, including across releases.

---

## 10. Jurisdictional Notifications

1. `notification-mode = none` is the default value.

2. Legal notification is permissible only when all of the following hold:
    - the act meets the threshold under section 3.3,
    - an applicable jurisdiction can be indicated,
    - notification does not violate a stronger duty to protect the victim,
     whistleblower, or ongoing proceedings,
    - the decision has been co-signed under section 4.

3. A federation SHOULD prefer the mode of documented transfer of material to the
    competent authority over public announcement if this better protects people and
    case integrity.

4. Every notification MUST leave a trace containing:
    - `jurisdiction`,
    - `legal-basis`,
    - `notified-at`,
    - `notified-by`,
    - `payload-hash`.

### 10.1. External demands for data

An incoming demand grants no authority under this protocol to open a
deposit, combine records or bypass §9. Arrange independent review of its
origin, jurisdiction, basis and scope. Seek narrowing or challenge where
available. Record the request, review and actual response separately
under restricted access. These rules do not determine the legal force
of an external demand.

Treat any release under compulsion as a separate incident. Require
independent oversight of what was actually exposed and available remedies.
Notify the affected person privately as soon as permitted. If notice is
prohibited, record the basis and scope of the delay and set a mandatory
independent review date. Recheck until the bar ends. Preserve the full
appeal period from delivery. A delay grants no additional disclosure
authority and cannot substitute for the urgent procedure.

---

## 11. Final Principle

This protocol is not for punishing a past biography as such. It is for detecting and
limiting abuse that continues, is being concealed, still benefits the perpetrator, or
remains relevant to the safety of people and the integrity of the community.
