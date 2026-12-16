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
reports cannot suspend her. Three separately upheld incidents could
limit her ability to publish on one topic for a day. If one finding is
overturned, the system must remove the dependent limit across her
confirmed keys, even if the original nym has expired.

### Alpha release gate {#alpha-gate}

The project owner requires **one working `accountability-alpha.v1`**
in `alpha-node`. Require P113-001 through P113-008 and AP01–AP15.
Use the same federation, actors, public Whisper path, Agora, independent
receiving node and appeal path as [P112](112-nymosium.md#alpha-gate).
Use synthetic participants under an explicit test jurisdiction with
real mandates, signatures, decisions and observed effects. A table of
rules, simulated votes, a test-subject allowlist or a disabled service
cannot qualify.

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
does not yet accept the proposed P076-048 block.

## Proposed Model and Decisions

### 1. Separate mandate, rules and case {#mandate}

**Decision, 2026-12-15 (proposed).** Keep the four P076-048 references.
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
of abuse. A corrected finding must recompute every dependent decision.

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

The following is a proposed test jurisdiction. Its numbers define
reproducible vectors for one profile, not federation-wide defaults.
Use an authorized P051 procedure and the appropriate independent panel
for serious cases. A fixed rule needs no dynamic policy publisher or
P103-011 migration. No vote may be simulated where approval is required.

| Input in one federation and one public Whisper topic | Required profile behavior |
| --- | --- |
| Reports on an object | Test an alarm with three independent eligible reporters after duplicate, conflict and contamination checks. An alarm opens review only. The separate urgent protection path in P112 remains available. |
| First upheld publication-abuse finding | Issue `notice`, state the remedy and deliver a private appeal route. |
| Third distinct upheld finding in 30 days, following notice | Apply `restricted` once to new public Whisper submissions on this topic for 24 hours, with appeal. Other topics and protected actions remain available. |
| An independently substantiated serious act following the restriction decision | Require independent confirmation before `quarantined`. For 48 hours bar the same submissions and withdraw current source influence on this topic under P112. Preserve historical verification. No confirmation means no quarantine. |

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

Record the prerequisite restriction decision time `R` at commit.
Pin the 30-day act window and maximum confirmation time `C` in the
profile. Use **7 days** for C in the Alpha fixture. The upper bounds
below are exclusive.

| Event | Rule |
| --- | --- |
| New serious act at A | Require `R + 24 hours ≤ A < R + 30 days` using independently verified act time. A later report or finding cannot move A. |
| Confirmation at K | Require a substantiated act and a committed independent confirmation with `A ≤ K < A + C`. The original decision must still be substantiated at K. Never restart C on intake, panel replacement, retry or restart. |
| Prerequisite exclusions | Keep the [P112 union](112-nymosium.md#exclusions) until `R + 30 days + C` at the latest, subject to earlier invalidation. This outer retention limit cannot extend the deadline for a particular act. |
| Quarantine | Recheck authority, proof and exclusions at K. Only then can the 48-hour effect start. A late or incomplete decision withholds quarantine. Preserve review, appeal and correction. |

Reject a profile whose union cutoff falls before `R + 30 days + C`.
The initial restriction still expires at `R + 24 hours`. A qualifying
act near day 30 gets the full C. Do not shorten review to fit a limit.
Use a real confirming panel and a separate appeal panel. Each case
owner retains only its ordinary local record of who judged that act.
Keep the roster revision, proof of screening, tally and time in the
separate confirmation record. Never send exclusions back to case
owners. Require applicable review minima even for synthetic subjects.

For each act require the admitted U1 basis before applying a private
cross-nym consequence. If the basis is missing, keep protection local.
Neither the number of reports nor a dispute over truth can substitute
for it. A complaint by the person discussed alone cannot open a link.

Count original acts once under a verified private subject within the
authorized context. At finding commit T count eligible finding times
in (T − 30 days, T]. Resolve ties by the owner's committed order.
Require the transition from below three to at least three, with a
previously delivered notice for this series. If delivery is unproven,
withhold the automatic effect and require review. Duplicate reports,
redelivery, recomputation, another nym and another participant key
never restart a clock. Rearm only after leaving the triggering range
and a new qualifying finding.
Use half-open effect intervals from authorized decision time. A late
application receives only the remaining term.

The [private P051 projection](051-swarm-membership-and-reputation-bootstrap.md#private-execution)
alone joins eligible findings under the [P112 limits](112-nymosium.md#projection).
Bind the result to the rule and cutoff at T. Send the automatic
instruction privately for execution. Never disclose a threshold hit
or miss to the merits panel. Reject comparison queries, including
changes to filters, windows and comparison acts. Ordinary aging changes
future eligibility. On correction, recompute the decision at its
original cutoff and every dependent escalation. A filing alone leaves
these bounded effects on their original clocks wherever
that treatment is authorized. Honor any required stay. An independent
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

Default an appeal to one finding. Permit a separate proportionality
challenge using the measure, rule and verified predicate alone.
Require a fresh, independent panel and allow a private challenge to
the calculation even when the appellant withholds the series. Only
the appellant can choose to share specific additional findings.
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
the later case record. A procedure authorizing policy issuance binds
the proposed payload before signatures are assembled.

A proposal for data ownership, with fields abbreviated for readability:

```text
mandate     federation, genesis, id, revision, scope, authority, anchor,
            powers, parameter-bounds, protected-actions, review, ratchet
policy      federation, genesis, mandate/id, mandate/revision, stream,
            revision, previous-digest?, issued-at, effective-at, expires-at,
            profile, rules[], adoption-proof, signatures[]
rule        id, domain, event-type, eligible-sources, window, comparison,
            threshold, stage, operation, scope, duration, procedure-ref
merits      case/ref, act/ref, grounds, finding, revision, signature
projection  scoped/target, finding/keyed-digest, rule/id, eligible/at,
            adjudicators/digests[], roster/revision, key/version,
            count/until, erase/at, validity, revision
execution   execution/ref, policy/digest, mandate/digest, root/digest,
            rule/id, approvals, effect/source, effective-at, expires-at
confirm     review/ref, prerequisite/proof, redacted/grounds, measure,
            scope, validity, revision, signature
reporter    report/ref, remedy/status, signature
appeal      review/ref, mode, preview/digest, approved/selection?,
            audience, expires/at
oversight   period, bucket, count-or-suppressed, release/revision
```

**Fixed mode (Alpha).** Verify the detached policy signature even when
the digest matches. Make the exact mandate, policy and proofs available
offline with the pack. A different payload requires an authorized
successor pack. Cache verified bytes by digest. Keep the applicable rule
and evidence at the act, decision and appeal. A later rule cannot
retroactively aggravate an earlier act. Recheck current authority before
a new effect. Where versions conflict, withhold escalation and refer
for review. Preserve expiry and already authorized corrections.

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

## Trade-offs

Pinning one policy makes the first deployment reproducible offline.
Routine changes cost a root ceremony until delegation is qualified.
Separate signatures add verification work but let a council publish a
revision without custody of the federation root. A strict ratchet can
also prevent a legitimate repair. Make its consequences visible before
accession. Preserve private review even if public accountability would
make diagnosis easier.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| A popular faction floods the report queue | Bound intake and deduplicate by origin. Reserve capacity for inspection, urgent review and appeal. |
| Council, confirmer or reviewer is unavailable | Show the blocked procedure and authorized escalation. No sanction by silence and no extension of a temporary restriction. |
| A restriction is applied but its receipt is lost | Read back the source and revision before retry. Never create a second effect or restart its lifetime. |
| A mandate expires during correction | Preserve an already accepted exact withdrawal. Require a current mandate for new decisions. Never clear another case. |
| A node lacks the current policy | Defer new authority-dependent effects. Preserve valid existing limits to their independent deadlines and enforce P112 freshness on protected publication. |

## Open Questions

1. Which community instrument grants the first real jurisdiction, and
   who can hear appeals if the local pool is insufficient? Pin an explicit
   test jurisdiction and fallback before Alpha.
2. Which delegated comparison language admits a useful, decidable test
   of combined policy changes? Keep unproven variants disabled.
3. Which measurements and independent review justify operational scoring
   beyond the case-based Alpha rule? Keep score experiments in shadow.

## Implementation Recommendations {#reuse}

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

**Projection operator.** Supply the actual published panel records
for synthetic cases, including roster sizes, overlaps and dates.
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

| ID | Observable requirement |
| --- | --- |
| AP01 | Verify one signed policy offline from the root. Compare Genesis review, loader and consumer results. Refuse missing evidence, one signer out of three, wrong purpose, stale mandate, substituted bytes or a council relying solely on an endorsement. |
| AP02 | Refuse an unknown operation, ambiguous overlap, weakened appeal, unauthorized effect, unreachable quorum or an unimplemented mode. A signed but unpinned replacement cannot activate. An authorized successor must preserve historical case bindings. |
| AP03 | Compare two independent reports, three independent reports, a hundred coordinated reports, a duplicate, a negative rating and a low score. Only the qualifying report set opens this alarm. None produces guilt, identity opening or a final restriction. |
| AP04 | Exercise the first finding, delivered notice and second finding. At the third commit, place the oldest finding just inside, exactly at and outside the 30-day cutoff. Only the first variant qualifies. Verify no double count across retries and no automatic escalation on unproven notice. |
| AP05 | Observe one 24-hour restriction after the qualifying third finding. Try direct and delayed submissions, a fresh nym and a newly bound participant key. From the withdrawal deadline until expiry reject every new covered submission. Retain the weight of an otherwise valid earlier contribution. Another topic and protected operations work. |
| AP06 | After the limit ends, seek quarantine for a new act. Check [current-act context and expiry](112-nymosium/alpha-baseline.md#revision-3) with N16. Run the [draw comparisons](#draw-views), public panel record test and [late-act vectors](#late-act-vectors) with N13. Exclude every contributing adjudicator after rotation, restart, expiry of the counting window and reserve substitution. Reject expired exclusion evidence. Try a single overlapping panel, a pool that reveals a contributing case, partial screening, a depleted appeal reserve, missing approval, target substitution, a reversed prerequisite and a missed deadline. Reject each without extension or revealing exclusions. Confirm independently and observe the 48-hour bar and withdrawal across two contexts of the same topic after certificate expiry but before epoch end. Preserve an unrelated topic, another author's influence and history. |
| AP07 | Lose the device before first delivery under an active measure. Start N07 from the [private refusal](051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery) with no case reference. Verify fresh notice, receipt and independent appeal. Eligibility receives no case information. Reject an old proof or a grant from a superseded enrollment. Exercise protected rebind after seed loss. Default to one finding. Challenge proportionality without showing the series. Compare the preview with the received bytes for no selection and an expressly selected subset. Withhold an unapproved field and re-preview a changed audience. Verify actual review or bounded escalation even when the series is withheld. |
| AP08 | Reverse one contributing finding. Observe receipts for correction of dependent effects across the confirmed keys. Preserve an unrelated restriction, deny stale reapplication and permit fresh eligibility where appropriate. |
| AP09 | Interrupt each owner handoff and lose an application receipt. Resume after restart, replay identical and conflicting commands and compare source revisions, deadlines and observable effects. No duplicate or renewed term. |
| AP10 | Disable scheduled cleanup. Check immediately before, at and after expiry. Revoke a mandate between decision and application. Refuse a new effect but complete an already admitted exact withdrawal. |
| AP11 | Inspect public policy delivery, diagnostics, votes and cross-federation reads. No private case, identifying link or personal status grouping leaks. Reuse one public policy on two nodes without sharing the case database. |
| AP12 | Reproduce the allowed path and refusals on pinned clean candidates. Compare Lean and Rust traces and independently verify the redacted report. Check release assessment separately with the P113 result withheld and with a disabled profile. A P112 verdict cannot satisfy either. |
| AP13 | Repeat N08 with the same current act and local remedy after zero, one and two earlier findings under different nyms. Reuse the same merits panel and reporter. In a second set of runs, let this panel judge the same two earlier acts in every run. Vary only which findings privately relate to the current subject. Within each set compare their views of the current case, receipt availability, timing class, notifications, errors and retries after restart. With unrelated randomness fixed the views must match. Only the third run of each set triggers the restriction after delivered notice. Check the execution owner and oversight receipts separately. Reverse one prior finding under AP08. The reporter for the unchanged act sees no change. |
| AP14 | Report an implicated issuer independently. Refuse identification on a truth dispute, downvotes or a complaint alone. Distinguish retaliation from an unsuccessful good-faith report. Exercise sanction and repair. With synthetic demands verify received, challenged and fulfilled counts, a separate compelled-release incident, a notice bar, recheck and safe delivery after lifting. Suppress sparse counts, revealing totals and differences across periods. No live release. |
| AP15 | With a controlled clock prove notice, a protected objection and an independent hearing after key loss. Withhold delivery, exclude the last independent reviewer, let authority expire and present a hold as authorization. Each blocks disclosure. Check emergency deadlines and late notice in decision vectors only. No identifying data is released in Alpha. |

## Next Actions

### Implementation Tracker {#tracker}

Only the Alpha rows gate release. P113-001 supplies requirements for
P076-048 before P105-005 freezes the shared representation. No runtime
or qualification result is a prerequisite for that design step.

| ID | Scope | Status | Depends on | Owner and completion gate |
| --- | --- | --- | --- | --- |
| P113-001 | Alpha | todo | P112-001, P051 policy owners | Check [P112-001 revision 3](112-nymosium/alpha-baseline.md#revision-3) against the draft implementing rules before Lean and Schema Gate. Freeze the test jurisdiction, stages, evidence, act time, confirmation budget C, union expiry, finding-time exclusion sets, selector independence and mask binding, sealed notice, standing after key loss, appeal preview, protected floor, reserves, external-demand counts and suppression policy before modeling. Give P076-048 the mandate shape, signature boundaries and AP01–AP02 vectors. |
| P113-002 | Alpha | todo | P113-001, P112-002 | Model the order-sensitive transitions. Assign Rust owners and freeze replayable success and refusal traces for AP06, AP08 and AP09. |
| P113-003 | Alpha | todo | P113-002, P076-048, P105-019 | Pass Schema Gate for the fixed mandate and signed policy, policy signer consent, versioned case/effect contracts, Node mirrors and mixed-version refusals. Verify offline fixtures for AP01–AP02. |
| P113-004 | Alpha | todo | P113-003 | Responsibility and the root loader enforce the same policy bounds. Implement report filters, findings, deduplication and deterministic threshold decisions. Demonstrate AP01–AP04. |
| P113-005 | Alpha | todo | P113-004, P112-006, P112-007 | P051 and P018/S040 execute scoped effects with real confirmation and current status. Demonstrate AP05–AP06, AP10 and AP13 through application with N08 and the AP06 owner, projection and selector comparisons, including the single-service case and N13 cutoff checks. |
| P113-006 | Alpha | todo | P113-005, P112-008 | Participant and case owners exercise AP07–AP08 with P051-006/007 and P051-019/020, including N02/N07 protected routing, standing, preview, optional selection, independent review and observed correction. Complete AP13 on appeal and pass AP15. |
| P113-007 | Alpha | todo | P113-006 | Complete AP09, AP11 and AP14 with independent oversight, including a simulated compelled release, notice and suppression. Exercise the full functional path with minimal diagnostics before a fresh formal run. |
| P113-008 | Alpha | todo | P113-007 | Release owner independently qualifies AP01–AP15 and records the `federation-accountability-policy` check for `alpha-node`. |
| P113-009 | Later | deferred | P113-003 | Authorize delegated policy revisions. Accept a bounded council update without a new pack. Refuse self-expansion, stale or revoked authority, early activation, history gaps, rollback and forks across restart. |
| P113-010 | Later | deferred | P113-003, P103 decision profiles | Verify private council majority, unanimity and Guardian ratification with independent mandates. Test absent members, recusal, quorum failure, silence, substituted target and forbidden disclosure. |
| P113-011 | Later | deferred | P113-009, P113-010 | Qualify the ratchet over pack and policy histories. Accept a narrower rule. Refuse weaker thresholds hidden in changed weights, windows, delegate replacement, omitted flags or incomparable profiles. |
| P113-012 | Later | deferred | P113-004, reputation validation owners | Test additional domain profiles and score thresholds in shadow. Verify circuit-break behavior, false positives and correction before any separate adoption. |

P112-009 and P113-008 may share a run, source pins and redacted receipts.
Record two independent verdicts. Neither qualification depends on the
other's verdict. The broader P051-009 remote case replication and
P103-011 panel migration remain outside this gate.
