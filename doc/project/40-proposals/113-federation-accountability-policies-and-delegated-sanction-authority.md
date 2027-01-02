# Proposal 113: Federation Accountability Policies and Delegated Sanction Authority

Status: **Proposed (Draft)**. Date: **2026-12-15**.
Release scope: **one working profile mandatory for Alpha**.
Qualification: **open**.

Based on:

- [Challenge 002](../10-challenges/002-sybil.md), [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md)
  ("Reputation as Safeguard, Not Status") and the [draft Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
  (Articles IV, X.2, X.4, X.7–11, XII.12 and XVI.1–7).
- [P051 public adjudication](051-swarm-membership-and-reputation-bootstrap.md),
  [P018 restrictions](018-layered-capability-limited-participant-restrictions.md)
  and [P112 private continuity](112-nymosium.md#accountability).
- [P076-048](076-federation-identity-and-network-selector.md#nymosium-policies),
  [P103 Electum](103-electum-decision-and-voting-substrate.md#gates),
  [P105 Genesis](105-swarm-genesis-founding-ceremony.md#nymosium-review),
  [P106 policy signing](106-federation-software-sovereignty.md#authority)
  and [P107 Guardian powers](107-guardian-powers.md#power-keys).

## Executive Summary

A federation can authorize a council to maintain rules for handling
abuse. The federation fixes the limits of that mandate. Responsibility
applies a particular version of the rules to a case. A separate authority
checks and enforces the resulting restriction. A participant can inspect
the grounds, appeal and observe the correction.

For example, Ola posts a disputed public signal. A hundred coordinated
reports cannot suspend her. Once three upheld findings count against
her, she can face a 24-hour limit on that topic. If all three acts
predate the warning, only a new finding for an act after the warning
can trigger the limit. The count need not first fall below three.
Each finding and warning can support at most one I2 reservation.
Overturning a required finding removes the dependent limit across
her confirmed keys, even if the original nym has expired.
In Alpha, topic-wide quarantine (I3) requires **two critical
proceedings**, one for the merits of a fresh serious act and one
for independent confirmation. Both must fit the original seven days.

### Alpha release gate {#alpha-gate}

The project owner requires **one working `accountability-alpha.v1`**
in `alpha-node`. Require P113-001 through P113-008 and AP01–AP15.
Use the same federation, actors, public Whisper path, Agora, independent
receiving node and appeal path as [P112](112-nymosium.md#alpha-gate).
Use synthetic participants under an explicit test jurisdiction with
real mandates, signatures, decisions and observed effects. A table of
rules, simulated votes, a test-subject allowlist or a disabled service
cannot qualify.

[P113-001 revision 4](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
fixes the I2 reservation interval for the synthetic Alpha profile.
Use it with P112-001 revision 3 and [P051-022](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions).
No example widens a matrix cell.

Alpha uses one **fixed**, separately signed policy whose exact content
is pinned through the root. No live council updates, general-purpose
voting service or second working profile are required. The scope
decision does not adopt this draft, authorize live sanctions or change
a schema. Existing qualifications retain their original scope.

## Context and Problem Statement

A community can change its handling of repeated abuse without changing
its constitution. Handing a policy editor unlimited control over weights,
windows and thresholds would also let that editor make a nominally narrow
restriction almost universal. Signing every adjustment in a new root
pack makes the Guardians responsible for routine administration.

P051 already separates alarms, findings and appeals. Its first local
profile covers limited cases. The current [Responsibility contracts](../../schemas/responsibility-common.v1.schema.json)
restrict `EffectSpec` to six procurement and response operations.
P112 addresses private execution and eligibility across keys. Neither defines
how a federation delegates policy changes or selects the procedure for
each effect. The [current root schema](../../schemas/federation-root.v1.schema.json)
does not yet accept the four references frozen in [P076-048 r1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1).

## Proposed Model and Decisions

### 1. Separate mandate, rules and case {#mandate}

**Root reference design, frozen 2026-12-16.** P076-048 revision 1
retains the four references proposed on 2026-12-15.
The signed `sanction/review-policy-ref` pins a versioned **mandate** by
digest. The mandate binds the exact initial policy and determines whether
successors are allowed. Its contents have root-level protection. This
avoids a fifth root field and a second source of review authority.

| Document | What it determines | Who can change it |
| --- | --- | --- |
| Root-bound mandate | Competence, eligible bodies, signing rules, maximum effects, minimum procedures, permitted policy parameters, participant rights and optional self-restraint | A valid successor pack under P076-044, subject to prior commitments and the applicable governance procedure |
| `federation-accountability-policy.v1` | Admitted event classes, domain, evidence filters, weights, observation window, thresholds, effect selection, duration and recovery within those bounds | In Alpha, replacement requires a successor pack. In delegated mode, the appointed policy authority can issue a conforming revision. |
| Private case and decision | Evidence, case-bound execution authority, findings, applicable rules, responsible actors, approvals, effect sources and remedies | Only the competent procedure under P051, by new facts and corrections |

A community's own act of adoption or scoped agreement determines which
rules apply. Root signing grants no judicial office. A federation's
policy reaches only operations under its authority. A rule cannot
override another community's protected rights, create contact consent,
open a nym or acquire a new power by software update.

#### Mandate fields and verification {#validation}

Use the [P076-048 reference contract](076-federation-identity-and-network-selector/nymosium-policy-references.md#authority).
The fourth digest authenticates M. Verify its policy anchor and
detached signatures separately. Match `sanction/view-policy-ref`
and the accountability pin to the [independently admitted r3 view](076-federation-identity-and-network-selector/nymosium-policy-references.md#view).
A mutually consistent change to both pins cannot revise that view.

**Proposed [P076-048 r2 comparison](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition).**
Keep the frozen AP01–AP02 inputs intact. In a separate J fixture
use the independently admitted P112-001 r4 view on both sides.
On upgrade rebuild M and its fixed policy under fresh adoption.
The P113 marker stays private and retains its original cutoff.
Do not reuse the r3 approval for this profile. In the proposed
[F017 comparison](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
check the separate predecessor Guardian power to exclude one
lost installation for succession. No J1 approval can grant
that power or activate the file.

**J1 scope for a view change · candidate, 2027-01-02.** In the
[J upgrade comparison](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change)
use a separate predecessor whose M/1 already pins a J1 authorizing
A1 and A2 **jointly** to approve the exact change of view.
B names M and its revision but omits the view digest.
Both approvers sign the same [one-time profile change](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-switch)
under a purpose separate from adoption of B. This statement covers
the view pinned in M/2 and in accountability. Verify the additional
scope independently under the prior instrument before accepting
the statement. An earlier grant covering B alone is insufficient.
This comparison requires the same full J1 from M/1 onward. No
extension presented with M/2 can enable the change. The same
approvers must jointly bind a [replacement of the statement](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery)
to the failed proposal. Verify the contradiction in the original
pins independently of the approvers. A valid approved pack takes
ordinary succession.
In the r2 comparison check [prior decisions and recovery capacity](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change)
before A1 and A2 bind the first change. Their joint approval
does not select the [assembled file](105-swarm-genesis-founding-ceremony.md#nymosium-file).
Bind the separate selection mandate digest in the change.
Verify the predecessor Guardians' ordinary quorum after assembly.
Neither J1 nor a reduced founding quorum can select a file.
Missing selection cannot authorize a replacement.
Neither the policy signers, the pack signers nor the P015 authority
can supply the missing approval. No new sanction power follows.

The following are proposed fields **inside the referenced mandate**.
They illustrate responsibilities before Schema Gate.

| Field | Bound meaning |
| --- | --- |
| `mandate/id`, `mandate/revision` | Federation, genesis lineage, jurisdiction, scope, validity and amendment procedure. |
| `sanction/policy-authority` | Admitted organization, authority to decide policy changes, purpose-specific signing roster, suite, threshold, withdrawals and rotation. No onward delegation by default. |
| `sanction/policy-anchor` | Mode (`fixed` or `delegated`), stream ID, first revision, canonical payload digest and permitted policy format. |
| `sanction/powers` | For each allowed stage and operation, eligible procedure, competent bodies, confirmation and appeal rules, maximum duration, renewal limits and protected minimum. Missing entries grant nothing. |
| `sanction/parameter-bounds` | Allowed event types, combinations, evidence and independence floors, score functions, ranges, maximum lookback, act window, confirmation budget C, cumulative impact and safe update delay. |
| `sanction/view-policy-ref` | Bind the [P112 matrix](112-nymosium.md#knowledge-matrix), exceptions and clocks under one digest, including role-specific outputs, retention ceilings, exclusion procedure, protected appeal preview and oversight rules. Reject conflicting bindings to the same matrix. |
| `sanction/powers-ratchet?` | Optional continuing commitment against later expansion of sanction powers. |

Reuse the P076 organization custody rule shape in the **separate mandate**
under a new signing purpose `sanction-policy`. Version and validate this
contract explicitly. Apply distinct eligible keys, dedicated custody,
purpose-specific consent and rotation checks. For the Alpha fixture use
two of three policy signing keys. No change to the inventory of purposes
inside `custody_policies[]` is implied. A council can hold this mandate
without entry in `attestation_roots[]` or any right to sign root packs.
A decision procedure and a signature threshold answer different questions.
Verify both when both are required.

The federation can reserve rule-making to its own procedure or name
a council by organization ID. Specify who may approve a policy change,
who signs the resulting bytes and who may adjudicate each class of
case. Do not infer one mandate from another. An appeal cannot be decided
by the people whose decision it challenges.

For example, the following **later** mandate fragment admits a council
vote followed by a separate ratification. The full mandate must resolve
both body references, set deadlines and preserve appeal and panel rules.

```json
{
  "sanction/powers": {
    "federation-blocked": {
      "procedure": "approval",
      "body/ref": "accountability-council",
      "voting/type": "unanimous",
      "ratification": {
        "body/ref": "seated-guardians",
        "voting/type": "electorate-majority"
      }
    }
  }
}
```

The base loader checks the closed reference format, authenticated pack,
lineage, purpose, size and digest. It dispatches by admitted schema and
version to a bounded, deterministic Responsibility validator shared by
Genesis, the loader and the consumer. Nymosium validates the identity and
status constraints it owns. P018 validates supported operation effects.
Ship the validators for offline use. No remote code, arbitrary expressions
or automatic plugin installation.

Reject partial sets, duplicates, unknown mandatory vocabulary, unreachable
quorums, overlapping ambiguous rules and combinations outside the
mandate. A syntactically valid reference alone enables nothing. Refuse an
invalid candidate before activation. Preserve the last authorized state
within its lifetime, protected access, appeal and cleanup. An absent
profile confers no powers and cannot satisfy Alpha.

### 2. From observations to decisions {#procedure}

Keep five independent questions in the policy.

1. **Observation.** Which signals warrant attention to the material?
   A negative [resource opinion](026-resource-opinions-and-discussion-surfaces.md)
   is an evaluation of its object. It supplies no finding against an author.
2. **Alarm.** Which reports justify opening a case? Check effective
   independent support, duplicate origins, conflicts and contamination
   under P051. A serious evidenced report can take a separate review path.
3. **Protection.** Is a mild reversible hold necessary before judgment?
   Require its own mandate, reason, expiry and remedy. No automatic
   renewal, guilt, identity opening or final score follows from the hold.
4. **Finding.** Which independently substantiated acts may affect a
   participant's domain history? Require an independent basis for
   each private binding under P112. Local moderation can protect
   people before this step. No search for other nyms is permitted.
5. **Consequence.** Which rule is satisfied by the current eligible
   findings, what decision and approvals are required, and who may
   execute it? Reject missing evidence or authority. Keep notice,
   inspection, appeal and correction available.

Use [signal polarity](../../schemas/reputation-signal.v1.schema.json)
and domain projections. The [snapshot score](../../schemas/reputation-snapshot.v1.schema.json)
is in [0, 1]. A downward crossing can use a domain floor. An alternative
is a rising count of upheld incidents within a fixed window. Define
direction, equality, rounding, event time, evidence minimum, rearming
and correction for each rule. A newcomer or missing score is no evidence
of abuse. On correction recheck every dependent decision.

[Scoring functions](../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md)
remain hypotheses. Require the applicable [validation and circuit breaker](../../normative/50-constitutional-ops/en/REPUTATION-VALIDATION-PROTOCOL.en.md)
before granting a score operational weight. Shadow measurements and
disabled scores cannot trigger a restriction. Alpha uses explicit case
findings with an independent merits procedure.

#### Oversight and irreversible disclosure {#oversight}

Under the [draft abuse protocol](../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md)
separate the sanction, the execution instruction and any further
disclosure. Record the required evidence, responsible decision,
permitted result and expiry for each. U1 execution needs at least
S2/E2 and two independent roles after exclusions. I4 requires at least
S3/E3 and its own co-signatures. A policy publisher, council vote or
Guardian majority cannot change disclosure minima through a sanction
rule. Alpha has no identifying release operation.

Stay irreversible disclosure until confirmed notice, at least 14 days
to object and resolution of timely objections by a fresh body. Protect
the reporter and the person harmed when presenting the allegations.
Check the reserve roster before approval. An imminent threat of serious
harm may justify a narrower emergency sequence only under a separately
adopted procedure when reversible measures cannot suffice. Preserve all
approval thresholds. Record the necessity, a hard deadline for safe
notice and independent review, and retain the full appeal window from
delivery. Fail closed on missing authority, reserve or deadline.
An urgent reversible hold does not authorize disclosure.

Route suspected retaliation, attempted identification, suppression of
notices and misuse of office to an independent body outside the implicated
operator. Preserve an alternate intake path. A good-faith report that
fails on the merits is no offense. An upheld abuse by an official follows
the ordinary finding, sanction, appeal and repair process. Give the
person harmed only the [remedy receipt](#appeal-views) for their report.

Require delayed aggregate statistics by fixed period. Count requests,
refusals, actual openings by scope, objections, appeals, reversals and
upheld official abuses. Count a private execution separately from an
identifying release. Pin the minimum group size, delay, grouping and
suppression rules before activation. A separate reviewer checks small
cells, complementary totals and differences across releases. Combine
periods or withhold unsafe breakdowns. Never publish per-case rows.

Record external demands, including those from state authorities,
separately as received, challenged and fulfilled. One demand can pass
through several states. Count it once per state and period. Apply the
same delay, suppression and review to these counts. Log a compelled
release as a separate incident even if both custody and execution
were compelled together. Require independent handling and protected
notice to the person as soon as permitted. Record any temporary bar
on notice, its basis, next review and responsible owner. Recheck
until resolved without extending evidence retention. A demand grants
no new opening power. No public signal or silence substitutes for
personal notice or proof of a release.

### 3. Sanctions and decision rules {#powers}

Use the common ladder of draft Articles X.10 and XVI where adopted.
Distinguish severity from procedural escalation. Ordinarily move one
stage at a time. Skipping a stage requires explicit evidence of direct
danger and the applicable approvals. Do not rank protected rights
below the highest available sanction.

| Stage | Example effect | Example rule within a mandate |
| --- | --- | --- |
| `notice` | Warning and correction request | Issue after an upheld finding, with appeal |
| `restricted` | Limit a specified operation or its rate | Automatic application with appeal for a bounded low-impact rule |
| `quarantined` | Suspend new influence on one surface | Independent confirmation before activation |
| `role-suspended` | Suspend a specified high-stakes role | Independent review followed by a council majority |
| `routing-isolated` | Isolate specified routes | Independent review followed by unanimous council approval |
| `federation-blocked` | Exclude within an explicit federation scope | Independent review, unanimous council approval and ratification by a majority of all eligible Guardians |

These are examples, not implicit grants. Preserve a reasoned decision,
named human responsibility, expiry, review, independent appeal and
return after repair. Protect the applicable minimum, including filing,
basic communication, export and exit. Provide an isolated equivalent
where the normal channel itself presents danger.

**Automatic with appeal** dispenses with a second vote on the specified
consequence. It still requires a competent finding, a named policy owner,
a recorded reason, a separately authorized application and correction.
High-stakes cases require the applicable independent multi-role and
adversarial review. Where [panel selection](../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md)
governs, preserve its draw, conflicts, party challenges, replacement and
quorum. A council approval can add a condition to execution. It cannot
replace that panel. Keep appeal independent of the first decision.

For [P042 F2F08](042-inter-node-artifact-channel.md#f2f-acceptance),
exercise the same withdrawal deadline across direct and relay copies.
Count no additional finding per delivery. A retained copy or a delayed
peer observation cannot reverse an effective measure. This application
does not change the frozen Alpha decision rules.

#### Voting by a council or Guardians {#voting}

Use P103's `council-ordinary.v1` or `council-approval.v1` where
admitted. Resolve the organization to a decision-bound roster of
eligible people at a specific revision after conflicts and replacements.
Seats are personal. No proxy or reputation weighting. Verify the roster
authority separately. An organization ID, service passport, key count
or P107 electorate rule cannot establish the vote.

Bind the exact proposal, evidence commitment, effect, scope, mandate,
policy, base revision, electorate and deadline to each private decision.
Require participation quorum separately. For `electorate-majority`
require more than half of all eligible members. For `unanimous` require
every eligible member to vote yes. Missing quorum or an unfilled
required seat blocks advancement. Never shrink the denominator on timeout.

For a second body, use P103's nested `ratify` gate over an adopted
tally digest. A refusal or silence at deadline withholds the effect.
A majority of Guardians may ratify only under a distinct mandate.
[Guardian interventions](107-guardian-powers.md#power-keys) cannot
impose individual sanctions. Never expose a case, its existence or
its votes in a public intervention bundle. Supply redacted reasons to
authorized reviewers and keep the case path private. No deciding role
automatically obtains access to sealed identity evidence.

### 4. One working Alpha profile {#profile}

Use [test jurisdiction J](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#authority)
and its [evidence rules](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#evidence)
for the following vectors. These choices apply only to this fixture.
Use an authorized P051 procedure and the appropriate independent panel
for serious cases. A fixed rule needs no dynamic policy publisher or
P103-011 migration. No vote may be simulated where approval is required.

| Input in one federation and one public Whisper topic | Required profile behavior |
| --- | --- |
| Reports on an object | Test an alarm with three independent eligible reporters after duplicate, conflict and contamination checks. An alarm opens review only. The separate urgent protection path in P112 remains available. |
| First upheld publication-abuse finding | Issue `notice`, state the correction duty and deliver a private appeal route. Give each later finding its own notice and remedy. |
| Fresh eligible finding with [no live I2 marker or competing measure](#counting), at least three findings in 30 days and [prior warning](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#notice-acceptance) | On the I2 route (including ordinary serious cases) require a timely R before applying `restricted` once to new public Whisper submissions on this topic for 24 hours, with appeal. Other topics and protected actions remain available. |
| Independently substantiated serious act on the I3 route | Require independent confirmation before `quarantined`. At most one quarantine may follow each restriction decision. For 48 hours bar the same submissions and withdraw current source influence on this topic under P112. Preserve historical verification. No confirmation means no quarantine. |

For both effects, the maximum verified P112 withdrawal delay must fit
strictly inside the effect lifetime, including propagation and clock
uncertainty. Reject a profile that cannot meet that bound. The 24-hour
rule covers admission of new submissions only. The 48-hour rule also
requires independent status for existing contributions whose influence
outlasts their certificates. It covers every current context in
the affected topic. [P112-010](112-nymosium.md#influence-lease)
must demonstrate this separately for late binding. A profile that
only blocks new submissions cannot claim this quarantine. A weaker
rule would need a separate policy decision. Alpha keeps its existing
withdrawal path.

#### Serious act and confirmation clocks {#confirmation-clock}

At finding commit T choose [one route](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
in the private projection. I3 requires a serious act, a qualifying
prior restriction and two critical tracks under [J's schedule](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule).
With both assessments verified, an ordinary result on either sends
the finding through normal I2 evaluation. When both are critical,
distinguish a verified lack of a qualifying R from an unresolved
prerequisite. The latter blocks both routes for this finding.
Preserve ADP §4 signatures
on both routes. A failed I3 referral cannot later trigger I2.
Keep the merits outcome and notice independent of the private route.

Record the prerequisite restriction decision time `R` at commit.
Pin the 30-day act window and maximum confirmation time `C` in the
profile. Use **7 days** for C in the Alpha fixture. The upper bounds
below are exclusive.

| Event | Rule |
| --- | --- |
| New serious act at A | Require `R + 24 hours ≤ A < R + 30 days` using [verified publication time](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#evidence). A later report or finding cannot move A. |
| Confirmation at K | Require a substantiated act and a committed independent confirmation with `A ≤ K < A + C`. The original decision must still be substantiated at K. Never restart C on intake, panel replacement, retry or restart. |
| Prerequisite exclusions | Keep the [P112 union](112-nymosium.md#exclusions) until `R + 30 days + C` at the latest, subject to earlier invalidation. This outer retention limit cannot extend the deadline for a particular act. |
| Quarantine | Recheck authority, proof and exclusions at K. Only then can the 48-hour effect start. A late or incomplete decision withholds quarantine. Preserve review, appeal and correction. |

Reject a profile whose union cutoff falls before `R + 30 days + C`.
The initial restriction still expires at `R + 24 hours`. A qualifying
act near day 30 gets the full C. Do not shorten review to fit a limit.
Use the [two proceedings](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule).
The merits, confirmation and appeal panels are independent. Each case
owner retains only its ordinary local record of who judged that act.
Keep the roster revision, proof of screening, tally and time in the
separate confirmation record. Never send exclusions back to case
owners. Require applicable review minima even for synthetic subjects.

For each act require the admitted U1 basis before applying a private
cross-nym consequence. If the basis is missing, keep protection local.
Neither the number of reports nor a dispute over truth can substitute
for it. A complaint by the person discussed alone cannot open a link.

#### Counting and the fixed I2 interval {#counting}

Count each act once within the same federation, jurisdiction, private
subject, topic and rule family under [J](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting).
Combine qualifying findings across contexts of that topic only.
At each finding commit T count eligible finding times in (T − 30 days, T].
Apply expiries before simultaneous commits. Serialize corrections
and insertions in committed order.

Whenever at least three findings count, check each fresh finding
on the I2 route at its own T. Require [verified endpoint acceptance](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#notice-acceptance)
of a complete notice for at least one earlier finding still counted.
Compare the verified commit only with publication of the act decided
at this T (`t_accept < A`). A tie or uncertain order fails. Only
personal receipt starts the appeal clock. Missing prior warning
defers eligibility to a new finding. Review unproven delivery.
Never re-evaluate an earlier act on delivery.

Require no live marker and no pending or active competing measure
in scope. At the first qualifying T reserve one decision and set
the [private marker](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit)
atomically. Block further I2 reservations until **T + 44 days**,
even if the count falls to zero. Timeout, reversal, key changes and
later findings cannot move this cutoff. At expiry erase the marker
before evaluating a simultaneous finding. Only a fresh eligible
finding can reserve again. No automatic decision or queued effect.

Require `T ≤ R < T + 24 h` and valid authority and evidence at R.
Commit against the original three inputs with current corrections.
The separate 24-hour term runs from R. No new reservation restores
a lapsed authorization or renews an old term.
I3 still requires its own eligible act and a valid prior R.

Use half-open effect intervals from authorized decision time. A late
application receives only the remaining term.

The [private P051 projection](051-swarm-membership-and-reputation-bootstrap.md#private-execution)
alone joins eligible findings under the [P112 limits](112-nymosium.md#projection).
Bind the result to the rule and cutoff at T. Send the automatic
instruction privately for execution. Never disclose a threshold hit
or miss to the merits panel. Reject comparison queries, including
changes to filters, windows and comparison acts. Ordinary aging changes
future eligibility. On correction, recheck the original basis of
each decision and every dependent escalation at its own cutoff.
Correction is monotone in authority. It may cancel a referral or
withdraw a consequence, never choose another route or produce I2.
Use the [private correction proof](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
after projection erasure. Apply the [stay and transfer rules](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#redress)
on appeal or blockage. A stay cannot extend expiry. An independent
panel must hear the appeal even after expiry. Provide actual notice,
at least 14 days to file after confirmed notice and any longer applicable
window. Preserve compensation and correction for past effects.
After lifting an effect, offer fresh credentials subject to remaining
limits. Never reactivate an invalidated certificate or replay a publication.

#### Who sees a decision and who can challenge it {#appeal-views}

The [role matrix](112-nymosium.md#knowledge-matrix) bounds each view.
The merits panel decides one act. Give it no previous findings,
count, threshold result, consequent action or execution receipt.
Only the separate case execution owner and authorized oversight
receive the observed effect receipt. Deliver private reasons and
review rights directly to the affected person through the
[P112 protected return path](112-nymosium.md#notice-and-standing).
Eligibility learns the operation, scope and term it must enforce for
a participant. No reason, case reference or formal stage travels with
that instruction. Deliver on the status cadence under [P112](112-nymosium.md#admission).
Disclose what the office can infer from public slots, including the
nym and act in a sparse topic. Separately disclose the [V4 risk](112-nymosium.md#view-exceptions)
from source reservations even without a measure.

The reporter sees only `pending`, `applied` or `corrected` for a remedy
in their own case. Confirm application or correction by readback.
Do not include the stage, duration or a shared execution identifier.
A neutral procedural closure is separate when no remedy is due.
Use the same availability, cadence and response shape whether or not
the act changes a cumulative sanction. A later change to another
finding cannot change this receipt unless it changes that local remedy.

For `quarantined` exclude everyone who decided the current act or
any contributing finding before drawing the independent confirmation
panel. Reuse [P051 screening](051-swarm-membership-and-reputation-bootstrap.md#private-execution)
inside the private projection, including replacements and related roles.
No candidate, merits panel or reporter receives the exclusion list,
reasons for a specific exclusion or an interface to probe it. Verify
the draw and the reserve for appeal independently. Recheck at
confirmation.
Without an eligible panel and reserve, withhold quarantine.
Confirmation sees the proposed measure, redacted grounds for the
new serious act and a signed proof that the prerequisites hold.
The panel may see the current act's exact Whisper context until the
same D cutoff as the act. Even redacted grounds can identify the
public record on Agora by digest or text. Keep the public nym out
of the panel payload and disclose that inference risk under V3.
The proof reveals that prerequisites hold without supplying any
earlier act, context or link to the underlying series.

Use [P051's appeal floor](051-swarm-membership-and-reputation-bootstrap.md#appeal-size) and
[protected replies](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation). Permit filing after the
initial route expires and require independent standing before release.
Keep individual decisions out of public panel reports. Release only
the procedure and safe [aggregate statistics](#oversight).

Default an appeal to one finding. Permit a separate proportionality
challenge using the measure, rule and verified predicate alone.
Require a fresh, independent panel and allow a private challenge to
the calculation even when the appellant withholds the series. Only
the appellant can select additional findings. In J disclose only
the [standardized recheck grounds](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#redress)
derived from that selection. Never send a recognizable act, nym or
context to proportionality review, even with consent.
Preview the exact fields, recipients, linkability and retention
before filing. Require a separate affirmative choice bound to that
selection and audience. Reconfirm after changes. Redact third-party
data and respect every independent disclosure limit. Declining to
share cannot bar review or count against the appellant.

### 5. Policy publication and evolution {#revisions}

**Common contract.** Sign canonical policy payload bytes under a distinct
domain and the admitted P104 suite. Verify the issuer's mandate, decision
basis and effective time. Use identifiers established before signing.
The policy names the federation, Genesis ceremony, mandate ID and
revision, stream and policy revision. The mandate pins the initial
payload digest, and the pack pins the mandate digest. The initial policy
cannot depend on either enclosing digest. Bind all three digests in
the later case record. The adoption procedure approves the proposed body
before the adoption proof is attached. Sign the body and proof
together. Exclude detached signatures from the pinned payload.
Use the [AP01 chain](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline).

A proposal for data ownership, with fields abbreviated for readability:

```text
mandate     federation, genesis, id, revision, scope, authority, anchor,
            powers, parameter-bounds, protected-actions, review, ratchet
body        federation, genesis, jurisdiction, mandate/id, mandate/revision,
            stream, revision, previous-digest?, issued-at, effective-at,
            expires-at, profile, rules[]
policy      body, adoption-proof
envelope    policy, signatures[]
rule        id, domain, event-type, eligible-sources, window, comparison,
            threshold, stage, operation, scope, duration, procedure-ref
merits      case/ref, act/ref, grounds, finding, revision, signature
projection  scoped/target, finding/keyed-digest, rule/id, eligible/at,
            adjudicators/digests[], roster/revision, key/version,
            count/until, erase/at, notice/commit-at?, validity, revision
threshold   reserved?  (one protected flag with expiry per count scope)
execution   execution/ref, policy/digest, mandate/digest, root/digest,
            rule/id, approvals, effect/source, effective-at, expires-at
confirm     review/ref, prerequisite/proof, redacted/grounds, measure,
            scope, validity, revision, signature
reporter    report/ref, remedy/status, signature
appeal      review/ref, mode, preview/digest, approved/selection?,
            audience, expires/at
oversight   period, bucket, count-or-suppressed, release/revision
```

In J, `notice/commit-at` is the first verified acceptance commit
for the notice revision (`t_accept`). It never carries an endpoint
timestamp. Keep `reserved?` inside the projection for the [same
count scope](#counting). Schedule its erasure at reservation using
the finding's original deadline. Do not mark a readable finding
row or expose an expiry-to-finding index. A reversal can leave the
flag and its protected expiry in force without retaining a digest
or any history of count changes. Neither field travels with the policy.

**Fixed mode (Alpha).** Verify the detached policy signature even when
the digest matches. Make the exact mandate, policy and proofs available
offline with the pack. A different payload requires an authorized
successor pack. Cache verified bytes by digest. Keep the applicable rule
and evidence at the act, decision and appeal. A later rule cannot
retroactively aggravate an earlier act. Recheck current authority before
a new effect. Where versions conflict, withhold escalation and refer
for review. Preserve expiry and already authorized corrections.

For J check the [I2 audit invariant](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit)
at every handover. Reject a successor whose reservation interval
is shorter than its counting window. Also compare the incoming
window with the spacing guaranteed across the transition. Require
the exact 44-day interval and 30-day window in J. A change of pack,
signer or policy revision cannot start a second reservation scope.
Use one protected check for pending cases and new findings across
both revisions. Keep each live marker until its original cutoff.
If continuity cannot be verified, withhold I2. No case state
travels with the pack.

**Delegated mode (later).** An explicit mandate can authorize a council
to change weights, thresholds, windows, limits and mappings within
declared bounds. Reuse the ordering and distribution patterns of
[P105 §8.2](105-swarm-genesis-founding-ceremony.md#documents)
and [P106 §5](106-federation-software-sovereignty.md#conformance).
Use a separate signed policy artifact. The document index, directory
or conformance signer has no such authority by default.

- Verify every successor against the active mandate and the prior
  authenticated revision. Require one revision step, predecessor digest,
  notice delay, activation time, expiry and a bounded freshness proof.
  Persist the highest accepted revision and digest across restart.
  Separate a scheduled revision from the effective one.
- Exact replay is idempotent. Reject rollback, missing ancestry and stale
  bases. Quarantine conflicting signed payloads at one revision. A first
  observation proves no global freshness. Block new effects on unresolved
  authority, stale evidence or a fork. Keep appeals and expiry available.
- Carry public rules and verifiable authority via Artifact Delivery,
  approved mirrors or explicitly supported directory distribution.
  No public case evidence, participant history or private ballots.
- Changing the issuer, bounds, protected floor or amendment procedure
  requires a valid successor pack and any approvals required by the
  previous mandate. A new pack cannot bypass an outstanding gate.
  Rotation preserves history and revokes old signing authority for new
  revisions. Never merge histories across federations.

#### Optional self-restraint {#ratchet}

The proposed `sanction/powers-ratchet?` extends the idea behind the
[P107 Ulysses pact](107-guardian-powers.md#accession) to this separate
mandate. When enabled it binds both policy and pack successors. It
cannot be switched off, omitted or bypassed by a new delegate, renamed
rule, schema upgrade or temporary override. Reject a change that could
make a sanction easier to trigger, more severe, broader or longer, or
weaken approvals or redress. Compare the effective role views as well
as weights, windows and repeated effects. A new identity lookup,
shared recovery power or a disclosed threshold in the merits view
can undo a commitment even with the same numeric thresholds.
Refuse incomparable changes. The P107 flag alone cannot supply this
guarantee. Alpha refuses unsupported delegation and ratchet modes
explicitly.

### Standing personas after Alpha {#persona-effects}

[P112-018](112-nymosium/persona-proof-feasibility.md#activation)
must distinguish a scoped remedy from withdrawal of one grant and
retirement of a signing key. Neither key reuse nor key retirement
constitutes a finding. In NP07 retire one key while a grant is live.
In NP09 suspend a dependent path on loss of independent control.
Neither event creates a sanction. Correction of a sanction cannot
revive a retired key or clear that suspension. Keep protected
filing and appeal available throughout.

In NP08 verify the effect across matching aliases, including live
source withdrawal where mandated. Leave unrelated acts unaffected.
Verify corrections against independent key and grant status. A private tag
for W1 cannot locate influence in W2. Require an authorized withdrawal
path under [G4](112-nymosium/nym-personas-and-operation-proofs.md#gates)
that works while the author is offline and within the original bound.
Use the [NP08 comparison](112-nymosium/nym-personas-and-operation-proofs.md#public-correlation)
for scheduled changes and sparse rounds, including after correction.
Do not delay the effect to hide a link. Refuse a successor profile
that cannot meet both the deadline and its privacy limit.

**[P112-017 profile H on r2, draft 1](112-nymosium/persona-privacy-baseline.md#h-profile).**
Compare [`H` with `r2` and `H+hold` with `r2+hold`](112-nymosium/persona-privacy-hidden-use.md#profiles)
separately. Under X2 eligibility still knows the
scope of an active instruction until correction or expiry under D.
In both hidden-use runs its per-request role ends at qualification.
It receives no later outcome, matching handles or count of matches.
Keep the handle lifetime independent of use. The issuer receives
no clear effect or participant identifier.

In NP09 change one restriction during a five-minute status round
without changing policy. Enforce the change by the next boundary
or earlier if required. Test new issuance and reuse of a grant
against the same complete, locally verified current round. Defer
on missing or stale evidence. Repeat for correction and expiry.
Check whether the qualification outcome itself identifies a target.

Run [NP08](112-nymosium/persona-privacy-hidden-use.md#withdrawal)
separately for I2 and I3. Both deny new and delayed submissions in W.
With the author offline after grant expiry, I2 preserves influence
in W1 and W2. I3 withdraws it in both within 15 minutes of the
authoritative decision. Charge waiting, delivery and clock error
to that same limit. Keep Z unaffected. Test correction within
the epoch and after it. Enforcing both outcomes without disclosing
which uses matched remains an open feasibility question.

In the post-Alpha H comparison a [P013-COORD-002 r1 change](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
on an admitted original is private case control. Apply the
[P112 check for new influence](112-nymosium.md#admission) before
counting and again at acceptance. I2 bars new submissions and
preserves the eligibility of admitted reports. A first opt-in can
therefore add support during I2 without publishing again. Barring
this would extend I2 to existing reports. I3 additionally excludes
their affected weight regardless of the choice. Keep the ordinary
opt-in limit and permit withdrawal under both measures and on
correction.
No change to the frozen Alpha profile follows.

Under [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#action-reference)
keep these same I2 and I3 scopes for invitations and reminders.
Check both permission types separately. An opt-in during I2
cannot admit a new submission or override I3. Recheck eligible
contributions before the single atomic choice.
In [MS03](112-nymosium/private-threshold-counting.md#suggestion-tests)
distinguish a known withdrawal with uncertain local precedence
from a missing effect prefix. Exclude only the affected original
in the first case. Defer the dependent decision in the second.
Neither gives a new opportunity. In MS07 apply the existing
screening and investigation limits to separate r2 cohorts.
A community with only two groups cannot meet a minimum of ten.
Keep the general check and suppress targeted disclosures.
The owner sees no threshold result. One observed action cannot
establish or refute exclusion. In [HA02](112-nymosium/hidden-use-counting-experiment.md#action-cuts)
order a correction at 300 on each side of the signed cut.
Only the earlier one can restore W1 at 450. Correcting at 400
also leaves that basis unchanged. Test restoration at cut 600
with a separate history booked only for 650. Preserve the
unaffected topic and never rearm the point.
For [P112-027](112-nymosium/hidden-use-finite-experiment.md#cases)
derive these ordered histories independently, including a common
coverage gap and ambiguous local withdrawal. Compare the eligible
sets in the synthetic reference only. Pin the same effects and
order for [P112-029](112-nymosium/hidden-use-protected-experiment.md#routes).
HP03–HP04 must separately show that actual enforcement preserves
the permitted views. An ideal clearance answer supplies no such
evidence. Include the order in P104-033 review.
Independent release uses no source weight.
Keep its own authorization, holds and applicable publication
restrictions in force. For [P015-017 ER05](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#current)
distinguish loss of influence alone from a prohibition covering
this publication. Supply the effective order and current coverage
at proposal and commitment. A later measure cannot rewrite an
accepted act. Delivery keeps its separate access rules.

For [P112-025 r1](112-nymosium/hidden-use-counting-experiment.md#experiment)
retain the same decision order and deadlines. P112-027 checks
[the first mandatory cut and the outer deadline](112-nymosium/hidden-use-counting-experiment.md#boundaries)
separately. A synthetic overlap test grants no new authority
to combine measures. Test a valid instruction with a different
X1 target and a corrected decision with an old
effect revision. Neither can authorize exclusion. The P013 owner
alone receives a threshold decision. No list, per-person count
or new sanction authority follows. Require private execution at
[each use of current weight](013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers)
without a public I3 slot change. Compare disclosure and
[coordination](013-whisper-social-signal-exchange.md#private-coordination)
independently. The same I3 cut applies even when the next authorized
decision comes later. Preserve already committed releases and
announcements as history.

For [P112-026](112-nymosium/private-reconciliation.md#experiment)
reuse the [independent oversight route](#oversight) only under a
separate post-Alpha mandate. A party that interrupts the count
must not control the availability review. Apply [C-05](112-nymosium/private-threshold-counting.md#availability-review)
to the review itself, including incomplete coverage and suppression
of identifying follow-up. Neither a gap nor an aggregate proves
misconduct. Keep these totals outside the case statistics.
The reviewer must close the availability inquiry and erase any
referral and follow-up records by the [tally deadline](112-nymosium/private-threshold-counting.md#retention).
Keep contribution journals and witness gap records out of P113
proceedings. They cannot serve as independent evidence.
Leave an unfinished inquiry inconclusive. A separate P113 proceeding
needs its own mandate and independently obtained evidence.

Any extension of the admitted surface requires its own policy decision.
P113-001 revision 4 and its limits stay unchanged.

## Trade-offs

Pinning one policy makes the first deployment reproducible offline.
Routine changes cost a root ceremony until delegation is qualified.
Separate signatures add verification work but let a council publish a
revision without custody of the federation root. A strict ratchet can
also prevent a legitimate repair. Make its consequences visible before
accession. Preserve private review even if public accountability would
make diagnosis easier.

J [chooses the route once](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting).
A veto or replacement can exhaust C even when the serious act
also crossed the I2 threshold. J accepts the loss of escalation
in that case. This also applies if correction removes R after T while
the three qualifying findings remain. The original merits remedy
and right to challenge remain. [Substitute service](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#due-service)
preserves access to adjudication when a client never accepts. It can
consume the remaining time or miss a conflict the person would see.
An initial series before warning cannot immunize later abuse.
After a missed deadline the same finding cannot trigger a retry.
A [fixed interval](#cadence) prevents more frequent reservations
for a person whose findings regularly age out of the count.
It also preserves protection against another I2 after a pause
or reversal until the original 44 days elapse.
Even without exact publication times, the operator may infer bounds
on A from I2 or I3 decisions. A rare topic may leave one plausible
public act. Document this risk and run the [sparse-topic test](112-nymosium.md#time-inference).

A client that accepts notices but withholds personal confirmation
can face I2 while the appeal period has yet to start. Refusing even
endpoint acceptance for every finding leaves I1 and merits remedies,
without a new R to support I3. An existing valid R remains usable.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| A popular faction floods the report queue | Bound intake and deduplicate by origin. Reserve capacity for inspection, urgent review and appeal. |
| Council, confirmer or reviewer is unavailable | Show the blocked procedure and authorized escalation. No sanction by silence and no extension of a temporary restriction. |
| A restriction is applied but its receipt is lost | Read back the source and revision before retry. Never create a second effect or restart its lifetime. |
| A mandate expires during correction | Preserve an already accepted exact withdrawal. Require a current mandate for new decisions. Never clear another case. |
| A node lacks the current policy | Defer new authority-dependent effects. Preserve valid existing limits to their independent deadlines and enforce P112 freshness on protected publication. |
| The person cannot be reached for a roster challenge | Test independent proof of three attempts and a separate advocate on merits and confirmation. Replace an inactive advocate under a fresh appointment and allow the full window. On exhausted alternatives or no mandate, block seating, preserve the complaint and refer to independent oversight. Never infer fault, receipt or waiver from absence. |
| The lawful review outlasts C | Withhold quarantine and complete review and repair. Never compress a veto window or renew a hold. |
| A prior finding expires in the projection | Require scoped proof for recheck. End unsupported effects without restoring the erased series. |
| The appellant volunteers a recognizable act in proportionality review | Refuse that field. Offer separate single-finding review without losing the filing. |

## Open Questions

1. Which community instrument and external fallback can support a
   live jurisdiction? The [test mandate](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#authority)
   covers synthetic cases only.
2. Which delegated comparison language admits a useful, decidable test
   of combined policy changes? Keep unproven variants disabled.
3. Which measurements and independent review justify operational scoring
   beyond the case-based Alpha rule? Keep score experiments in shadow.

## Implementation Recommendations {#reuse}

**DOK-05/07 · Candidate.** For the [last holder request](015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#last-stop)
agree with P015 and P112 who can authenticate and attest voluntary
origin at the private boundary. Refuse a caller-supplied label.
Keep imposed instructions and corrections mandatory from their
own effective times even if an identical holder request is pending.
Test relabeling, loss and simultaneous orders in [SC06](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#boundary).
No reason, participant or new classification flag goes to the
issuer. Preserve P113-001 r4 and its remedy clocks.

**DOK-01 · Design frozen, r1.** At [EC03 and EC08](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#acceptance)
carry a live remedy across grant, operator and epoch changes
within its admitted scope. Verify the original act under its
historical mandate. A new publication grant neither clears an
I2 restriction nor restores influence withdrawn under I3.
An administrative cut cannot defer an effective restriction.
Check the unrelated topic, correction order, deadlines and
protected remedies against P113-001 r4 and P051-022. Preserve
the original counting scope for findings. Neither the grouping
key nor a new source is an adjudicated subject.

Treat the [Alpha baseline](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md)
as shared test data. P051 owns the evidence, review procedure and
appeal clock. Use its existing hearing and transfer states. Evaluate
the count, marker and single-use prerequisite on a private committed
snapshot. Serialize expiry, correction, insertion and reservation.
Commit the marker with the original decision inputs and outbox.
Reuse the finding's erasure schedule. Never copy the marker to a
later entry or infer availability from an absent R after restart.
Fence stale cleanup so it cannot clear a newer reservation. Verify
[current marker state](#marker-order) without replaying count changes.
Check freshness against the authenticated commit order before
insertion. A retry keeps its original position even after erasure.
An absent digest cannot prove freshness. Never retain a list of
erased findings for replay protection.
A rehearing updates the original act under its existing time limits.
It cannot enter as a fresh act.
Pass only the resulting scoped command to P018. Test a correction
racing confirmation, including after projection erasure.
Keep short-lived threshold checks out of durable panel records.
Record both urgency assessments on every serious finding. Verify
the [party opportunity](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#veto)
separately from X1 destination proof, votes and appeal receipts.
Track panel mandate, roster revision, each party's exercised veto
and dispatch evidence separately. A panelist replacement changes
the roster. Advocate replacement changes only the appointment.
Fence the old response on timeout. Replay the original deadlines
after restart. Verify [prior warning](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
separately from both veto service and the inner receipt challenge.
Reuse the authenticated publication time check for I3. Bind its
private comparison to the act decided at the current T. Reject
direct disclosure of A or its retention for replay. Measure what
can be inferred from outcomes separately.
Only authorized full dissolution replaces the mandate in that proceeding.
Reuse [P051 procedural checks](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks).
Bind each attempt to its own U1 instruction. Serialize direct return,
appointment and veto exercise against the same roster and party.
Keep the attempt summary separate from delivery secrets. Recheck
authority on recovery. No case-driven request to eligibility.
Use the [joint vectors](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) at each boundary.
Reuse P051 correction delivery and P112 independent key custody.
Test the [witness design](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
before committing to a representation. Reject a design that needs
the threshold result at the case execution owner.

Use one AP01–AP02 input set per profile across P076-048,
P105-019 and the Responsibility consumer. Change one authenticated input at a time
and compare both the reason and the authority left after refusal.
Keep signing, adoption and effect approval as distinct checks.
P113-003 supplies the validator, mandate, adoption and signed policy
to [P105-019](105-swarm-genesis-founding-ceremony.md#nymosium-review).
Reuse its [offline inputs](076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence)
and stage-specific decisions in P113-004. A refused candidate leaves
a still-valid predecessor in force. Loss of evidence for an accepted
successor cannot restore earlier powers. Verify actual private marker
continuity at execution, outside pack review.

| Reuse first | Minimum additional work |
| --- | --- |
| P076-048, P105-005/019, P104 signed records and [P032 verification](032-key-delegation-passports.md#shared-verification-operations) | Check signed references, purpose-bound roster, approval evidence, exact bytes and supported offline profiles. One validator for the ceremony, loader and service. |
| [P051](051-swarm-membership-and-reputation-bootstrap.md#25-close-the-correction-loop-without-creating-another-authority-plane), `responsibility-core`, `panel-procedure-core` and `responsibility-service` | Extend the existing mandate, command, decision and effect families under a versioned contract. Supply verified time, policy, evidence and authority to a pure evaluator. Keep the existing case journal and outbox. |
| [P018](018-layered-capability-limited-participant-restrictions.md), [S040](../60-solutions/040-capability-limited-restrictions/040-capability-limited-restrictions.md#social-correction-boundary) and [P112](112-nymosium.md#admission) | Add an exact public Whisper operation and topic binding. Map it to the admitted P112 scope at producer, Agora and consumer. Reuse source-addressed effects, private continuity and current status. Never reinterpret v1 or block all publishing as a shortcut. |
| [P098](098-alpha-ui.md), [S039](../60-solutions/039-notifications/039-notifications.md) and S020 | Use protected participant actions and notices. Register bounded deadline jobs. Always check expiry at use even if scheduling fails. |
| [Electum](103-electum-decision-and-voting-substrate.md#profiles), P105 and P106 | For later profiles reuse tally verification, gates, revision ordering and distribution. Extract common verification only after testing two consumers. Each family retains its own authority and signatures. |

Reuse P051-021 for protected intake, screening, standing and appeals.
At each finding commit, supply the [P112 exclusion set](112-nymosium.md#exclusions)
alongside the keyed finding reference. Keep original records at origin.
Screen the entire frozen pool inside the projection. No draw, reserve
check or retry may contact an originating owner, resolve a finding
digest or selectively refresh a roster. This applies when a single
Responsibility service owns all the cases.

Use the [P112 position mask](112-nymosium.md#exclusions). Only the
independently controlled selector knows which person occupies each
position. The projection receives a full ordered batch of keyed
digests on opaque positions and returns a bound eligibility mask
with proof of complete screening. Withhold the draw if any input
is missing or comparison with public records identifies a case.
Forbid repeated draws with altered pools to probe participation.
Reuse the matrix in enrollment, role tests and appeal previews.
Restrict P018-15 readback to authorized recipients. Keep the journal
out of analytics services.

The oversight reviewer checks proposed releases against already released
totals and records the publication or suppression decision.

Follow `node:DEV-GUIDELINES.md` DB01–DB11 and the boundaries in
`node:docs/development/LOCAL-ACCOUNTABILITY-CONTRACT.md`. Commit facts,
revision and outbound intent in one owner transaction. Keep external
calls outside it. Fence application by case, source and revision. Require
authenticated status and readback at each owner. Bound records, work,
retention and retries. Keep identifying evidence with its authorized
owner. A public rule needs no per-participant data.

Use decision tables for rule boundaries. Before Rust reuse
`node:messaging-core/lean` and P112-002 for a small Lean 4 model of
approval, withdrawal and delayed application. Identify the owning Rust
transition and run the same traces there. Prove a reachable success,
no severe effect before approval, no duplicate term and no stale
reapplication after correction. Exercise real clocks and crashes separately.

First checks from the development guidelines:

- **D03.** A bypass may exist on delayed publication. Exercise one
  admitted submission and the same operation under restriction via
  direct and delayed ingress. A differing outcome requires fixing the
  shared operation binding before adding profiles.
- **D11.** A valid policy signature might be mistaken for an approval.
  Keep signatures valid and remove the separate confirmation. If the
  effect applies, fix mandate evaluation before broadening voting.
- **D15.** A lost receipt might renew a restriction. Stop the consumer
  after applying it and replay after restart. A changed expiry or second
  effect requires correcting source fencing before qualification.

## Acceptance Criteria {#acceptance}

Exercise the complete Alpha profile through ordinary entry points.
Pin a controlled clock, policy bytes, applicable procedure and distinct
operators. Keep unrelated inputs valid for each refusal. Observe the
effective permission at the final consumer as well as the case journal.

### AP04 prior warning and route selection {#route-vectors}

**Earlier notice.** Unless the row specifies its own trace, use
ordinary findings at days 0, 12 and 18, T on day 18 and no prior
reservation.
Leave day 0 undelivered. For the day-12 finding commit verified
endpoint acceptance one hour after that finding. Hold T fixed.
Use exact clocks except in the uncertainty case. Each row is an
independent run.

| Act decided at T and warning | Expected I2 decision |
| --- | --- |
| A one tick after `t_accept` | Commit R once, even without personal confirmation. No filing countdown. Repeat with confirmation. Only the corresponding appeal clock changes. |
| A equal to `t_accept` or one tick earlier | Withhold even if the warning sorts first or the merits ruling comes much later. Repeat with overlapping time bounds. |
| Three distinct acts on day −6, warning recorded on day 1 | No reservation at the third finding. The fourth finding can qualify under the [continuation trace](#episode-vectors). |
| Earlier act decided last | Instead warn for day 0 on day 1. The act decided on day 12 occurred on day 2. The act decided on day 18 occurred on day −1. Withhold despite the other post-warning act. |
| Endpoint accepts before A but the verified update commits between A and T | Withhold. Never backdate the commit to dispatch or the endpoint's time. |

On the positive run invalidate the sole qualifying acceptance after R.
Correct the restriction and refuse any dependent K. Repeat with the
original publication time corrected to equal `t_accept`. A retry or
later update cannot create a new effect.

Reject an incomplete or superseded notice, a different nonce, a
roster acceptance, a relay receipt or a substitute's response alone.
Withhold I2 in each run, even on retry. With a client refusing
every endpoint delivery, complete merits via due service. Preserve
I1 and merits remedies, refer delivery failure for review and refuse
a later I3 for lack of R. Keep issuance independent.

#### Fresh findings and reservations {#episode-vectors}

Start with three ordinary acts on day −6. Uphold them on days 0,
2 and 4. Commit acceptance of the day-0 notice on day 1. At day 4
the count reaches three. All three acts predate the warning. No
marker exists yet. Use the same topic throughout. Vary the first
run one row at a time. Assume no other warnings unless specified.

| Variation | Expected outcome |
| --- | --- |
| New acts on days 5 and 10, findings on days 11 and 16 | At T on day 11 reserve and commit R once with findings 11, 0 and 2. Exclude all three sets of adjudicators. Keep day 4 out of the decision witness. No second R on day 16 even though the term has expired. |
| Repeat delivery of the day-0 notice on day 6 | Keep the verified commit on day 1, including after restart. The day-5 act still qualifies at T on day 11. |
| Move the only acceptance commit to day 6 | Acceptance alone changes no effect. Day 11 still fails because the act was on day 5. Day 16 qualifies on the day-10 act. |
| Day-11 decision delayed | Add a second eligible finding at the same timestamp on day 11. Race the commits before R. Restart with the first reservation pending. Reject a second reservation. Commit once just before the cutoff. In a separate run miss it at day 12. Neither day 16 nor replay revives the missed opportunity. |
| Correction with four counted findings | Reverse day 2 after R. Correct R without substituting day 4. Three remain. Keep the marker to day 55. In a control, reversing only the unused day 4 leaves R supported. |
| Return to three | On day 34 expire day 4 before inserting a finding for a day-21 act. Even with acceptance of the day-16 notice on day 17, the rise from two to three cannot override the day-11 marker. |
| Continuous count | Run the [day-55 boundary](#marker-vectors) with a late first R, a timeout and a reversal. Never retain the day-11 marker on day 61. |
| Aging before issuance | Place the oldest of three findings one tick inside the counting window at T. Age it out before R. Keep the original snapshot and deadline. Test timely issuance and timeout. Both keep the same marker to T + 44 days. Invalidate a required input before R in a third run. Refuse R and keep that marker too. |

#### Finding frequency in AP04 and AP05 {#cadence}

In separate runs start on day 0 with no marker. Through day 110
commit ordinary findings at the stated intervals. Each act occurs
six days before its finding. Commit acceptance one day after each
finding. Issue R immediately when eligible.

| Interval between findings | Reservation days | Check |
| --- | --- | --- |
| 11 days | 22, 66, 110 | Day 30 reduces the count to two. The next finding on day 33 cannot reserve. |
| 5 days | 10, 55, 100 | The first marker expires on day 54. Wait for the next eligible finding. |

Allow at most one reservation in each half-open 44-day interval.
Early erasure on a drop would allow the first run to reserve every
11 days. The fixed rule gives both runs the same minimum spacing.
Actual dates still depend on when findings qualify.

#### Disjoint inputs in AP04 {#disjoint-inputs}

Use the day-11 reservation on findings 11, 0 and 2. Omit day 16.
Add findings on days 25, 43 and 55 for acts six days earlier.
Commit acceptance of the day-25 notice on day 26. At day 55 the
marker expires, but day 25 is outside the open lower bound.
Only two findings count. The later acceptance cannot move day 25
into the window.

Move the day-25 finding one tick later in a separate run. Keep
the acceptance and act times fixed. At day 55 reserve with 55,
25 plus one tick and 43. The earlier warning on day 1 and all
three original findings support only the first reservation.
Compare synthetic inputs in the test harness only.

Repeat with the [AP02 row 6 successor](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline)
effective on day 15. Insert an extra finding on day 22 for an act
on day 16. The unchanged rule still recognizes the day-1
warning. The live marker blocks I2 on day 22. Restart and check
the same two outcomes on day 55. Day 22 has left both counts by
then.

#### Reservation expiry in AP04 and N13 {#marker-vectors}

Start with the day-11 reservation. Keep the count at or above
three by adding findings every five days from day 21 through day 51.
Use acts six days before their findings. Commit acceptance for
the day-41 finding on day 42. The day-11 finding stops counting on
day 41. Its marker expires on **day 55**. The first R may commit
18 hours after T without moving this boundary.

- In independent runs insert a fresh finding for a day-49 act one
  tick before, exactly at and one tick after day 55. Only the last
  two can reserve. Race two eligible commits at equality. Allow
  only the first in committed order. A delayed cleanup for day 11
  cannot clear its successor. If authenticated time bounds straddle
  day 55, withhold I2 without extending retention.
- With no insertion on day 55, erase the marker and issue nothing.
  Replay the day-11 finding after erasure and retry the day-51
  finding. Neither changes the count or reserves I2. A day-56
  finding for a day-50 act can reserve once. Restart on day 61.
  Only the day-56 marker remains. Erase it on day 100 even if
  no further findings arrive.
  In a control without the day-42 warning, refuse the new reservation.
- Repeat after missing the day-12 issuance deadline and after
  reversing the day-11 finding while three others remain. No early
  reservation or revived authority. Restore a pre-cutoff backup
  across day 55 and repeat [N13](112-nymosium.md#reservation-erasure).
  Restore it again after the day-56 reservation. An older copy
  cannot establish that the current marker is absent.

#### Marker recovery without count history {#marker-order}

Use the day-11 reservation but omit all subsequent findings through
day 41. The count reaches zero. Restore on day 42 with verified
current marker state alone for the reservation check. No trace of
past drops is needed. Verify the fresh count and warning separately.

Add findings on days 43 and 48 for acts six days earlier.
Commit acceptance for day 43 on day 44. In separate runs decide
a day-49 act one tick before day 55 and exactly at day 55. Only
the latter can reserve. Repeat after reversing the day-11 finding
and removing its inputs. The same cutoff applies.

For the control leave the day-0 notice undelivered so day 11
cannot reserve. Verify absence of the marker. With the day-43
notice accepted on day 44, both runs can reserve.

A missing or stale backup proves neither current absence nor
expiry. Withhold I2 on uncertain state. Once freshness returns,
never reconsider an act skipped at T.

#### Urgency and route {#urgency-vectors}

Start each run with findings at days −29, −21 and 0. Commit acceptance
for the first on day −20. The act on day −7 yields a valid R on day 0.
The count drops below three on day 1. Add a finding on day 12 with
verified acceptance committed by day 15.
Use a new serious act at A on day 16. At T only days 0 and 12 remain
in the prior count. Keep the merits ruling fixed.
Vary the independently documented risk of irreversible harm from
delay before selection and at T. The day-0 marker lasts to day 44.
In a control assign day −21 privately to another subject. This
prevents both the day-0 reservation and R. Hold current evidence
and urgency fixed. Compare the origin's view across both runs.

| Merits / assessment at T | T | With day-0 R and live marker | No prior reservation |
| --- | --- | --- | --- |
| Ordinary / ordinary | Day 22 | I2 route blocked by marker. | Apply I2 for 24 hours. |
| Ordinary / critical | Day 22 | I2 blocked. No confirmation draw. | Apply I2. |
| Critical / ordinary | Day 18 | I2 blocked. No confirmation draw. | Apply I2 even if fast confirmation could fit C. |
| Critical / critical | Day 18 | Refer only to I3. Confirm on day 20. Repeat with failed confirmation and observe no fallback. | Verified absence of a qualifying R permits I2. |
| Critical / missing | Day 18 | Withhold both routes for review. | Withhold both routes for review. |

On two critical assessments repeat with missing proof of validity
for the known R. Withhold both routes. Restore proof after T and
retry. No retroactive escalation. Compare [AP08](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
with reversal before T. The marker alone neither proves R nor bars
an otherwise valid I3 referral.

In the control repeat the S3+ ordinary case with one required execution
co-signature missing. Withhold I2 without a callback or promotion
to I3. On retry after the risk changes keep the route chosen at T.
Require identical origin traffic for equal assessments regardless
of the private route.

For each eligible control test first issuance just before, at and
after T + 24 h. Reject the first commit at or after cutoff, including
after a crash. Test earlier authority loss and an intervening
correction. An exact retry of a timely R returns only its original
decision within retention. No retry moves the marker deadline.

### AP06 comparisons before confirmation {#draw-views}

**Originating owner.** Freeze all local case histories, the
triggering act, total series size and candidate pool. Vary only the
private grouping so that zero, one or two of the observed owner's
earlier findings contribute. Fill remaining places from other owners.
Verify the expected exclusions in each run. Require identical views
at the observed origin, including callbacks, logs, traffic, errors
and retries. Repeat with all cases at one Responsibility service,
varying which findings contribute. No origin receives a draw request
or learns the selected series. Inspect the combined access of its
operator, including queue and recovery access. Hold the observable
local outcomes fixed. A callback, selective roster read or linked
execution notice at origin fails AP06 even if the draw is correct.

**Protected publication.** Reproduce the draw in restricted audit
using the authorized pool. Retry with the same blinded challenge.
On redraw require a fresh binding. Reject a reused or substituted
declaration. Under AP11 reject a public seed or proof even without
a roster or ruling. A public constitutional draw remains verifiable.

**Projection operator.** Supply the protected public releases for
synthetic cases, including publication times, other public panel
records and any observable overlaps. Exclude individual protected
records from the positive run.
Permute case assignments while keeping authorized outputs fixed.
Include a distinctive small panel and repeated members. Inspect
timing, storage, logs, backups and recovery access. Fail if the
operator can associate a digest set with a case, nym or public act.
Require a negative control where exposing the date and roster
identifies the case and the test detects it.

**Selector.** Test the mask against a known eligible set. Refuse a
reordered, truncated, stale or substituted mask and a position map
reused across draws. Do not expose per-finding intersections.

#### Late-act vectors for AP06 and P112 N13 {#late-act-vectors}

Run the [96-hour trace](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule)
before the boundary cases. Show both panels completed independently
and respected both parties' rights to object. Repeat with replacement
and late intake. Test [ordinary and missing assessments](#route-vectors)
separately. Never recategorize a case to meet C.

Run the [veto clock](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#veto)
with staggered dispatches. Announce the roster before the last
verified acceptance. Keep the veto available past the cutoff that
announcement alone would imply. Honor a justified veto one tick before
cutoff and require fresh U1 authority on replacement. Record waiver
on party silence only after verified direct service and a full window.
An X1 proof, enqueue or failed delivery cannot start it. Repeat with
[three failed attempts](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) and a duly served advocate
on both draws. Require an explicit response for an available veto.
Reject unauthenticated service or a missing panel vote. On advocate
timeout run the [replacement trace](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#advocate-replacement)
and the 135-hour case in the [schedule](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule).
Check the full replacement window, stale responses, failed handover
and referral to oversight without a mandate.
No dispatch starts the appeal clock. Check
[interim protection](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#interim)
at hours 2 and 24, including refusal of unauthorized suspension.
Use the [replacement and full redraw cases](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors).
Reject reuse of a spent veto on a new roster under the same mandate.
Reopen an unused opportunity after verified service of the new roster.
Check the appeal draw independently.

Use fresh runs with a controlled clock, positive tick `δ` and valid
unrelated prerequisites. Times below are elapsed since R.

| A | K or observation | Expected result |
| --- | --- | --- |
| Day 29 | Day 33 | Confirm with the full exclusion set after restart. Check the 48-hour effect from day 33 and the original restriction's expiry on day 1. |
| Day 29 | Day 36 exactly | Withhold. C has elapsed even though the union may still exist. |
| Day 30 exactly | Day 33 | Reject the act as a basis for escalation. |
| Day 30 minus δ | Day 37 minus 2δ | With valid evidence confirmation is still possible. |
| Day 30 minus δ | Day 37 exactly and one tick later | The union is erased and unavailable even after restore. Withhold quarantine. |

Also inspect an unconsumed union one tick before day 37. Its presence
alone cannot authorize a late confirmation. Invalidate the prerequisite
in a separate run and require immediate withdrawal of the union.

### Acceptance vectors

For AP01 and AP02 use the [offline inputs](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline).
For AP03–AP15 apply the same jurisdiction. Keep the P112 role and
clock checks active throughout.

| ID | Observable requirement |
| --- | --- |
| AP01 | Verify one signed policy offline from the root. Compare [NR02–NR05](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance) across Genesis, loader, restore and consumer. Distinguish prospective review from activation. Reject matching but unauthorized view pins. Refuse missing evidence, one signer out of three, wrong purpose, stale mandate, substituted bytes or a council relying solely on an endorsement. Check the reviewed procedure revision separately from the policy stream revision. |
| AP02 | Refuse an unknown operation, ambiguous overlap, weakened appeal, unauthorized effect, unreachable quorum or an unimplemented mode. A signed but unpinned replacement cannot activate. Check [NR06–NR09 and NR11](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance) for removal, expiry, continuity and fresh evidence. An authorized successor must preserve historical case bindings and live marker deadlines. Reject spacing shorter than the counting window, including across handover (rows 8–9). Reject checking warning only at T, allowing a tie with A, substituting an act not decided at the current T, testing only the rise to three, resetting the marker on a drop, retention beyond T + 44 days or using the marker to bar I3. Reject a widened issuance bound independently of effect duration, a live-opening requirement for filing, publication of a protected ruling or veto renewal on partial redraw. |
| AP03 | Compare two independent reports, three independent reports, a hundred coordinated reports, a duplicate, a negative rating and a low score. Only the qualifying report set opens this alarm. None produces guilt, identity opening or a final restriction. Compare W1 and W2 reports on different objects. Reject pooling them to reach the alarm. Exercise the separate bounded hold without a finding. |
| AP04 | Exercise the first finding, verified endpoint acceptance and second finding. Use an act strictly after the warning for the counting tests. At the third commit, place the oldest finding just inside, exactly at and outside the 30-day cutoff. Only the first variant qualifies. Verify no double count across retries and no automatic escalation on unproven notice. Use W1, W2, W1. Substitute Z for W2 and withhold I2. Exercise ties, an expired notice basis and late delivery. Run [fresh findings](#episode-vectors) and [recovery after a zero count](#marker-order). The fourth finding may qualify after missing warning. Check marker erasure and fresh eligibility at day 55 with N13. Check [disjoint inputs](#disjoint-inputs) across AP02 row 6. Run the [endpoint and serious crossing vectors](#route-vectors), with and without an earlier reservation. |
| AP05 | Observe one 24-hour restriction per timely decision. Verify [44-day spacing](#cadence) even across drops and changes of key or context within the same topic. Try direct and delayed submissions, a fresh nym and a newly bound participant key. From the withdrawal deadline until expiry reject every new covered submission. Retain the weight of an otherwise valid earlier contribution. Another topic and protected operations work. Check the [protected floor](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#redress) during both effects and after losing the device. Delay R until just before its own cutoff and verify 24 hours from R. Reject a first R exactly at cutoff. |
| AP06 | After the limit ends, seek quarantine for a new serious act. Check [current-act context and expiry](112-nymosium/alpha-baseline.md#revision-3) with N16. Run the [draw comparisons](#draw-views), protected publication test and [late-act vectors](#late-act-vectors) with N13. Exclude every contributing adjudicator after rotation, restart, expiry of the counting window and reserve substitution. Reject expired exclusion evidence. Try a single overlapping panel, a pool that reveals a contributing case, partial screening, a depleted appeal reserve, missing approval, target substitution, a reversed prerequisite and a missed deadline. Reject each without extension or revealing exclusions. Confirm independently and observe the 48-hour bar and withdrawal across W1 and W2 after certificate expiry but before epoch end. Preserve Z, another author's influence and history. Race two serious acts against one R. Failure before K leaves a still-valid R available for a distinct qualifying act. After K commits, exact retry returns that decision and no later act can reuse R. Verify both U1 purposes independently, reject mixed views and check the veto budget with the 96, 156 and 216-hour traces. Exercise ordinary and critical substitute service, including the 122-hour trace and K at 135 after replacing the silent advocate. Reject stale U1 authority, premature certification and an extra veto. |
| AP07 | Lose the device before first delivery under an active measure. Start N07 from the [private refusal](051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery) with no case reference. Verify fresh notice, receipt and independent appeal. Eligibility receives no case information. Reject an old proof or a grant from a superseded enrollment. Exercise protected rebind after seed loss. Default to one finding. Challenge proportionality without showing the series. Compare the preview with the received bytes for no selection and an expressly selected subset. Withhold an unapproved field and re-preview a changed audience. Verify actual review or bounded escalation even when the series is withheld. Reject even consented recognizable material in proportionality review. Test stays, blocked transfer, expired recovery reference and independent filing without it. Test separate appeal floors with combined exclusions, transferred service and [standing after X1](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation). Check the [roster objection](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors), private receipt, independent rehearing and correction without extending C. Repeat with a new ruling on the same act after the count drops below three. Verify a fresh appeal window on personal receipt without a new count, I2 reservation or I3 referral. |
| AP08 | Reverse one contributing finding. Observe receipts for correction of dependent effects across the confirmed keys. Preserve an unrelated restriction, deny stale reapplication and permit fresh eligibility where appropriate. Run the [post-erasure cases](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction), including reversal before K, on day 34 and a filing after D. Reject swapped witnesses and stale revisions. Check the owner view and key erasure after restore. Require a ruling via fresh replies in the [day-4 filing](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) and a separate stay on disputed binding. Invalidate R after the critical referral with the crossing intact. Observe no K or rerouting even at T + 1 h. Reverse before T in a separate run. The I2 route still respects the marker. |
| AP09 | Interrupt each owner handoff and lose an application receipt. Resume after restart, replay identical and conflicting commands and compare source revisions, deadlines and observable effects. No duplicate or renewed term. |
| AP10 | Disable scheduled cleanup. Check immediately before, at and after expiry. Revoke a mandate between decision and application. Refuse a new effect but complete an already admitted exact withdrawal. |
| AP11 | Inspect public policy delivery, diagnostics, votes and cross-federation reads. No private case, identifying link or personal status grouping leaks. Reuse one public policy on two nodes without sharing the case database. Refuse individual protected panel publications, including in an audit export intended for public release. |
| AP12 | Reproduce the allowed path and refusals on pinned clean candidates. Compare Lean and Rust traces and independently verify the redacted report. Check release assessment separately with the P113 result withheld and with a disabled profile. A P112 verdict cannot satisfy either. |
| AP13 | Repeat N08 with the same current act and local remedy after zero, one and two earlier findings under different nyms. Reuse the same merits panel and reporter. In a second set of runs, let this panel judge the same two earlier acts in every run. Vary only which findings privately relate to the current subject. Within each set compare their views of the current case, receipt availability, timing class, notifications, errors and retries after restart. With unrelated randomness fixed the views must match. Only the third run of each set triggers the restriction after endpoint acceptance of an earlier notice. Require the verified acceptance commit before A. Repeat with the sole warning committed between A and T. No restriction in any run. Preserve identical merits and reporter views within each set. Check the execution owner and oversight receipts separately. Reverse one prior finding under AP08. The reporter for the unchanged act sees no change. Include panel release schedules, public reports and suppressed cells in the paired observations. Run the separate [N02/N08 timing test](112-nymosium.md#time-inference) for the projection operator. |
| AP14 | Report an implicated issuer independently. Refuse identification on a truth dispute, downvotes or a complaint alone. Distinguish retaliation from an unsuccessful good-faith report. Exercise sanction and repair. With synthetic demands verify received, challenged and fulfilled counts, a separate compelled-release incident, a notice bar, recheck and safe delivery after lifting. Suppress sparse counts, revealing totals and differences across periods. No live release. Use the [fixed release tests](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#oversight) and require independent approval before release. Repeat with a unique ruling time or hash that defeats suppression. Withhold the revealing release. |
| AP15 | With a controlled clock prove notice, a protected objection and an independent hearing after key loss. Withhold delivery, exclude the last independent reviewer, let authority expire and present a hold as authorization. Each blocks disclosure. Check emergency deadlines and late notice in decision vectors only. No identifying data is released in Alpha. |

## Next Actions

### Implementation Tracker {#tracker}

Only the Alpha rows gate release. The P113-001 result covers design
only. [P051-022](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions)
records the procedure review for Lean and Schema Gate. P076-048 r1
uses the P113-001 r4 vectors and supplies the design to P105-005.
[P105-019](105-swarm-genesis-founding-ceremony.md#nymosium-measurements)
measures the assembled offline evidence after P113-003 supplies
signed policy inputs. Model revision 4 in P113-002. Keep earlier
fixtures separate for historical verification. Reopen the affected
design if the model requires wider access or a longer deadline.

| ID | Scope | Status | Depends on | Owner and completion gate |
| --- | --- | --- | --- | --- |
| P113-001 | Alpha | done | P112-001, P051-002 | [Frozen revision 4](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4) fixes J, evidence, act time, panel procedure, reserves, C and exclusions, decision scope, notice, appeals, protected actions, correction after erasure and oversight under [P112-001 revision 3](112-nymosium/alpha-baseline.md#revision-3). It fixes the [reservation interval and disjoint inputs](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit) under [P051-022](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review) and revises the [logical AP01–AP02 inputs](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline) to P076-048. Keep the earlier fixture separate. Signed bytes and qualification remain open. |
| P113-002 | Alpha | todo | P113-001, P112-002, P051-022 | Model warning, deferral, reservation, timeout, [fixed spacing](#cadence), [disjoint inputs](#disjoint-inputs) across policy changes, [marker recovery](#marker-order), expiry and routing at each T, verified dispatch, waiver, reaching K with two full draws, single consumption of R, loss of a prerequisite after erasure and a correction racing approval. Assign Rust owners and freeze replayable success and refusal traces for AP04, AP06, AP08 and AP09. Include the exclusive R limit, veto continuity on redraw and standing after X1 expiry. Model strict warning order against A independently of the count at T and of confirmed receipt, three attempts, advocate timeout and replacement, handover, a single veto and correction of R without rerouting. |
| P113-003 | Alpha | todo | P113-002, [P076-048 r1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1), P105-005 | Pass Schema Gate for the fixed mandate and signed policy, policy signer consent, versioned case/effect contracts, Node mirrors and mixed-version refusals. Supply the fixed-mode validator and materialize M, B, P, independent J1 approvals, policy signatures and AP01–AP02 inputs for [P105-019](076-federation-identity-and-network-selector/nymosium-policy-references.md#handoff). With P112-003 verify the [private comparison](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof) and its correction after erasure. Bind distinct proof purposes for endpoint acceptance, personal receipt and advocate response to the relevant revisions. Verify body approval, signed payload, digest chain, deterministic selection of three inputs and bounded correction proof independently. Check witness separation, correction completeness and key erasure under P112-001 revision 3. Verify split U1 and protected reply proofs with P112-003. Reject earlier procedure bounds in the new J fixture. Verify the blinded attempt summaries and appointment proof against P112 r3. For proposed P076-048 r2 compare the full r4 view with P112-003, including V5, notices and both amendments. Verify [J1 authority and the joint statement](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change) by A1 and A2 covering the exact M/2 view independently of adoption of B. Replay AP01–AP02 and NR07 with full prior J1, a narrower predecessor, linked replacement for contradictory pins even under a full quorum and ordinary succession through a valid approved pack. Supply shared inputs before integrated qualification. For r2 check prior r1 positions and the D2 reserve before either J1 signature on D1. Keep file selection and the F017 exclusion outside J1. Verify the separate quorum and its historical effect in AP01–AP02. Test the separate predecessor mandate and reject substitution of an adoption or change signature for a selection vote. |
| P113-004 | Alpha | todo | P113-003, P105-019 | Responsibility and the root loader enforce the same policy bounds. Check the admitted outcomes of NR02–NR11 at consumption, including surviving authority, expiry and recovery without rollback. Implement report filters, findings, deduplication and deterministic threshold decisions. Demonstrate AP01–AP04, including the warning boundary at A, independent endpoint and personal receipt proofs, rolling count, one reservation under contention, the [AP04/N13 cutoff](#marker-vectors), rehearing without reinsertion and restoration after a crash. |
| P113-005 | Alpha | todo | P113-004, P112-006, P112-007 | P051 and P018/S040 execute scoped effects with real confirmation and current status. Demonstrate AP05–AP06, AP10 and AP13 through application with N08 and the AP06 owner, projection and selector comparisons, including the single-service case and N13 cutoff checks. Verify both challenge windows, intervening protection and single use of R after K. Run AP06 with no participant acceptance on either draw and replace a silent advocate without changing C. |
| P113-006 | Alpha | todo | P113-005, P112-008 | Participant and case owners exercise AP07–AP08 with P051-006/007 and P051-019/020, including N02/N07 protected routing, standing, preview, bounded optional selection, blocked transfer, late filing and observed correction after erasure. Complete AP13 on appeal and pass AP15. Run the [appeal and publication vectors](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) with P051-021. |
| P113-007 | Alpha | todo | P113-006 | Complete AP09, AP11 and AP14 with independent oversight, including a simulated compelled release, notice and the monthly suppression tests. Exercise the full functional path with minimal diagnostics before a fresh formal run. |
| P113-008 | Alpha | todo | P113-007 | Release owner independently qualifies AP01–AP15 and records the `federation-accountability-policy` check for `alpha-node`. |
| P113-009 | Later | deferred | P113-003 | Authorize delegated policy revisions. Accept a bounded council update without a new pack. Refuse self-expansion, stale or revoked authority, early activation, history gaps, rollback and forks across restart. |
| P113-010 | Later | deferred | P113-003, P103 decision profiles | Verify private council majority, unanimity and Guardian ratification with independent mandates. Test absent members, recusal, quorum failure, silence, substituted target and forbidden disclosure. |
| P113-011 | Later | deferred | P113-009, P113-010 | Qualify the ratchet over pack and policy histories. Accept a narrower rule. Refuse weaker thresholds hidden in changed weights, windows, delegate replacement, omitted flags or incomparable profiles. |
| P113-012 | Later | deferred | P113-004, reputation validation owners | Test additional domain profiles and score thresholds in shadow. Verify circuit-break behavior, false positives and correction before any separate adoption. For standing personas compare [NP08 and NP09](#persona-effects) separately for each proposed configuration without applying live effects. |

P112-009 and P113-008 may share a run, source pins and redacted receipts.
Record two independent verdicts. Neither qualification depends on the
other's verdict. The broader P051-009 remote case replication and
P103-011 panel migration remain outside this gate.
