# Proposal 051: Swarm Membership, Reputation Bootstrap, and Public Adjudication

Based on:
- `doc/normative/30-core-values/en/CORE-VALUES.en.md`
- `doc/project/50-requirements/requirements-001-node-onboarding.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/20-memos/nym-layer-roadmap-and-revocable-anonymity.md`
- `doc/project/20-memos/reputation-signal-v1-invariants.md`
- `doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces.md`
- `doc/project/40-proposals/080-multiplexed-middleware-channel-executor.md`
- `doc/project/60-solutions/019-middleware/019-middleware.md`
- `doc/normative/50-constitutional-ops/pl/ROOT-IDENTITY-AND-NYMS.pl.md`
- `doc/normative/50-constitutional-ops/en/MEMBERSHIP-AND-SPONSORSHIP-POLICY.en.md`
- `doc/normative/50-constitutional-ops/en/PARTICIPANT-COVENANT.en.md`
- `doc/normative/50-constitutional-ops/en/ADVOCACY-AND-SOLICITATION-POLICY.en.md`
- `doc/normative/50-constitutional-ops/en/MARKETPLACE-ANTI-FRAUD-POLICY.en.md`
- `doc/normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md`
- `doc/normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md`
- `doc/normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md`
- `doc/normative/50-constitutional-ops/en/REPUTATION-VALIDATION-PROTOCOL.en.md`
- `doc/normative/50-constitutional-ops/en/NODE-RIGHTS-CARD.en.md`

## Status

Draft

## Date

2026-04-23

Design/reuse review: 2026-10-10. The original date and frozen decisions remain;
the social-correction integration below is planned, not a runtime completion claim.

Systemic-repair follow-up: 2026-10-13. P051-010–014 translate the protection,
reintegration and systemic-repair norms into planned contracts and runtime work;
they do not reopen or extend the qualified local baseline.

Sequencing clarification: 2026-10-14. The preferred lower-rework order below is
separate from the manual slice's necessary dependencies and qualification scope.

## MVP Decisions Frozen on 2026-05-27

The following decisions are frozen for the MVP membership/sponsorship contract.
Later documents may refine scoring, UX, or federation policy without changing these primitives:

1. Entry is per influence surface, not one global membership bit.
2. Entry classes are defined by `doc/schemas/_shared/membership-enums.v1.schema.json`.
3. Influence surfaces are defined by the same shared enum; the high-trust surface is `public-trust`, while `public-trust-role` remains an entry class.
4. `surface-access-policy.v1` is the canonical policy-axis source of truth.
5. `participant-entry-profile.v1` is a computed subject read model, not an independent source of per-surface permission truth.
6. `participant-effective-limits.v1` is the runtime-facing composed read model for entry defaults, surface policies, capability sanctions, and appeal results.
7. Sponsorship gives candidacy, not authority.
8. Sponsor liability is one-hop by default and becomes wider only after an anti-collusion process establishes a sponsor ring.
9. Sponsorship uses named templates and ordinal liability classes instead of ad-hoc numeric exposure parameters.
10. Public-object adjudication separates alarm, review, mediation/appeal, sanction, and anti-collusion sweep.
11. Anti-collusion MVP baselines are sponsorship velocity, co-flagging coherence, and closed-loop receipt detection.

## Executive Summary

Orbiplex already states that reputation is a safety instrument rather than a
status ladder, that endorsements carry asymmetric risk, and that major
decisions must leave a trace and an appeal path. What is still missing is one
proposal that freezes the bootstrap shape of swarm membership and the first
adjudication layer for public pseudonymous objects.

This proposal covers:

- how a new member enters,
- how sponsorship works,
- how early trust and early accountability compose,
- how artifact-level judgments can turn into participant-level reputation
  events,
- how public objects should be flagged, reviewed, mediated, escalated, and
  appealed,
- and how anti-collusion logic should remain a separate layer rather than a
  hidden side effect of one case.

The decisions of this proposal are:

1. swarm membership SHOULD begin through invitation or sponsorship by at least
   one existing member rather than through anonymous open self-enrollment,
2. sponsorship is not a symbolic gesture; it creates bounded reputational
   exposure for the sponsor,
3. first-run node onboarding SHOULD guide the operator through identity
   creation, role choice, service posture, and community-surface selection,
4. participant reputation is procedural and event-based, not a single global
   score,
5. artifact reputation may affect author reputation only after explicit
   quantity and quality thresholds are crossed,
6. for public pseudonymous artifacts, signaling danger, community judgment, and
   reputational sanction MUST be treated as distinct layers,
7. a participant MAY choose mediation with the parties who influenced a
   reputation event before opening a formal appeal,
8. formal appeal is handled by a randomly selected independent community group
   that did not participate in the original decision and is at least as large
   as the decision-forming group within the applicable panel-size rules,
9. a separate anti-collusion sweep SHOULD continuously look for correlated
   group behavior and procedural contamination across cases,
10. concrete mechanisms MUST vary by pseudonymization class and accountability
    surface rather than assuming one universal identity regime.

This keeps the stratification clean:

- constitutional and values documents define the principles,
- this proposal defines the bootstrap procedure and decision frame,
- later schemas and implementations specialize by community policy and
  pseudonymization class.

## Context and Problem Statement

Orbiplex already has strong language for:

- procedural reputation,
- appeal rights,
- asymmetric endorsement risk,
- revocable pseudonymity,
- and evidence-based challenge paths.

What it does not yet have is one explicit project-level contract for:

- the first phase of swarm membership,
- the transition from artifact-level judgments to reputation events,
- and the public-object adjudication path that separates alarm from sanction.

Without that contract:

- "joining the community" remains folklore,
- invitation and sponsorship have unclear operational meaning,
- artifact evaluation may drift into ad-hoc author scoring,
- public-object review can collapse into majoritarian reflex,
- appeal rights exist normatively but not yet as a concrete bootstrap flow,
- and privacy-sensitive communities may accidentally copy the wrong
  accountability posture from public or federation-facing layers.

The hard part is not only technical. The membership edge is where:

- trust is weakest,
- social attack cost is lowest,
- Sybil pressure is highest,
- and privacy/accountability trade-offs are easiest to oversimplify.

There is one more problem specific to public pseudonymous surfaces. Some public
objects become strongly nootically charged: an opinion, comment, rating, or
short utterance starts carrying one or several memes in the memetic sense. From
there, groups do not always behave like stable permanent factions. Sometimes the
system is facing exactly that; sometimes it is facing an ad-hoc cluster of
correlated action temporarily assembled around one charged symbol, fear,
identity marker, grievance, or worldview cue.

In a more apophatic and enactive reading, the system should avoid prematurely
reifying "the cartel" as a single durable substance. What must be detected
first is correlated procedural force:

- repeated co-flagging,
- unusually dense co-voting,
- synchronized threshold-pushing,
- asymmetric targeting,
- or self-reinforcing reputation exchange.

This proposal therefore treats collusion primarily as a dynamic procedural
pattern, not only as a named faction with stable membership.

## Goals

- Define the recommended bootstrap path for entering a swarm community.
- Define sponsorship as a first-class accountability relation.
- Freeze the distinction between artifact-level reputation and participant-level
  reputation.
- Define a bootstrap adjudication path for public pseudonymous artifacts.
- Separate alarm, review, sanction, and anti-collusion sweep.
- Define mediation and appeal ordering for bootstrap governance.
- Make pseudonymization class a first-class parameter of these mechanisms.
- Define membership as access to bounded influence surfaces rather than as one
  global "accepted participant" switch.
- Define newcomer capability slow-start as a default safety posture, not as a
  permanent caste.

## Non-Goals

- This proposal does not define the final global reputation engine.
- This proposal does not define exact scoring formulas, weight functions, or
  aggregation math.
- This proposal does not define private deniable communication moderation rules.
- This proposal does not define the final random-selection protocol for every
  review and appeal pool.
- This proposal does not define the final schema family for every membership,
  sponsorship, review, mediation, appeal, or collusion artifact.
- This proposal does not require one network-wide uniform policy. Federations,
  communities, organizations, and private groups may tune thresholds and
  visibility surfaces.

## Decision

### 1. Membership Bootstrap Is Relational

Joining a swarm community SHOULD begin through invitation or sponsorship by at
least one existing member.

The design intent is not aristocratic gatekeeping. The intent is to make entry
into a trust-bearing network social and auditable rather than purely
mechanical. An invitation means:

- an existing participant is willing to create a local trust edge,
- the new participant starts with bounded but non-zero social context,
- and the network can reason about early accountability without pretending that
  all fresh identities are equivalent.

Communities MAY require more than one sponsor for higher-risk roles or broader
service exposure.

Open self-enrollment is not forbidden forever, but if a community permits it,
that path SHOULD carry lower initial trust, tighter capability limits, and
slower eligibility for trust-bearing roles.

The practical rule is:

```text
Orbiplex does not build a wall around personhood.
It builds sluices around shared influence.
```

Membership SHOULD therefore be evaluated per influence surface rather than as a
single global admission bit. Common surfaces include:

- `local-read`,
- `contactability`,
- `public-comment`,
- `public-publishing`,
- `unsolicited-dm`,
- `broadcast`,
- `marketplace`,
- `custody`,
- `routing`,
- `moderation`,
- `arbitration`,
- `governance`,
- and `public-trust`.

Each surface may have its own threshold: contact attestation, sponsorship,
probation, reputation, IAL, source diversity, anti-collusion checks, conflict
disclosure, multisig, or manual review.

The entry class for high-stakes role eligibility remains `public-trust-role`.
The surface where that authority is exercised is `public-trust`.

The default entry ladder is:

- `guest`,
- `contactable-participant`,
- `sponsored-candidate`,
- `probationary-member`,
- `full-participant`,
- `public-trust-role`.

Contact attestation is useful for anti-spam and recovery, but it is not civil
identity and not a substitute for reputation, IAL, or public-trust screening.

### 2. Sponsorship Creates Bounded Reputational Exposure

Sponsorship is not a ceremonial marker. It is a bounded reputational relation.

If a sponsored participant later causes harm, repeatedly violates contracts, or
accumulates serious evidence-backed negative procedural events, the sponsors and
introducers MAY themselves receive derived reputation events proportional to:

- their proximity to the sponsored participant,
- the sponsorship template and declared scope,
- the freshness of that sponsorship,
- and the severity of the resulting harm.

This is the bootstrap form of endorsement asymmetry already present in the
normative layer. The purpose is not collective punishment. The purpose is to
make trust extension carry real care and discernment.

Federation or community policy SHOULD cap how far this derived liability can
propagate and MUST keep it challengeable by evidence and context.

The sponsor does not guarantee the moral essence of the invitee. The sponsor
states only:

> I know this subject well enough to introduce it to this Orbiplex surface, in
> this scope and risk limit, and I accept bounded reputational exposure if that
> act of trust proves grossly careless or collusive.

Sponsorship gives candidacy, not authority. The sponsored participant must still
pass the threshold of the target surface.

The first sponsorship artifact is `membership-sponsorship.v1`.
It SHOULD carry sponsor subject, invitee subject, scopes, `sponsorship/template`,
issued and expiry times, probation window, structured due-diligence references,
revocability, revocation-tail duration, and evidence policy.

Sponsorship templates avoid false precision. The first template set is:

- `light-vouch`,
- `standard-introduction`,
- `strong-vouch`,
- `mentor-with-liability`.

Derived liability SHOULD be bounded by policy and classified ordinally rather
than calculated as a product of local coefficients.
The first liability classes are:

- `negligible`,
- `mitigated`,
- `moderate`,
- `serious`,
- `collusive`.

Each liability decision should state the triggered conditions and evidence refs.
For example, "classified as `serious` because the sponsor ignored three prior
red flags and continued mass-sponsoring into the same surface" is more
auditable than an unexplained numeric score.

Derived sponsor liability is one-hop by default. It should propagate further
only when a separate anti-collusion process establishes an organized
`sponsor-ring`.

To prevent clan capture, a sponsor SHOULD only sponsor into surfaces where the
sponsor has sufficient reputation and authority. Higher-risk surfaces SHOULD
require multiple sponsors from sufficiently independent clusters, active
sponsorship caps, and anti-sponsor-ring monitoring.

### 3. First-Run Node Onboarding Should Be a Guided Wizard

A user starting a local Node SHOULD be guided by a multi-step onboarding wizard
rather than dropped into raw configuration.

The wizard SHOULD at minimum:

- generate or import the operator's identity material,
- explain the selected accountability surface and pseudonymization posture,
- ask which services or roles the operator wants to expose,
- ask whether the node is joining an existing community or starting a new local
  one,
- collect invitation or sponsorship material when applicable,
- and explain the consequences of joining with a public, accountable, or more
  private participation surface.

The first-run experience matters because social bootstrap is part of system
security. Incorrectly defaulting a participant into the wrong visibility or
accountability surface is not a cosmetic error; it can become a privacy breach
or a governance mismatch.

### 4. Reputation Is Event-Based and Multi-Surface

Every participant identity that is visible on a reputation-bearing surface has
reputation, but that reputation MUST be modeled as a history of events and
domain-specific projections rather than as one timeless scalar score.

The practical bootstrap invariant is:

- evidence or judgments produce append-only reputation events,
- read models derive local, domain, and community views from those events,
- and authority decisions should key off those bounded views, not off a myth of
  one universal number.

This keeps reputation auditable and lets communities apply different thresholds
for:

- safety,
- competence,
- reliability,
- social care,
- moderation,
- or service stewardship.

### 5. Artifact Reputation Precedes Author Reputation

When a community evaluates an artifact, service output, publication, or other
user-authored result, the first reputation subject SHOULD be the artifact or
event itself. Participant-level reputation impact should arise only after an
explicit threshold is crossed.

Examples of threshold parameters include:

- minimum number of independent evaluations,
- minimum evidence quality,
- minimum evaluator diversity,
- waiting period before projection to author reputation,
- and conflict-of-interest filtering.

This avoids premature personal scoring from a handful of reactions and keeps the
system closer to facts before identity-level consequences are derived.

A later implementation MAY emit an explicit derived event such as:

- "artifact X crossed threshold T and now contributes procedural/community
  signal Y to author Z".

The threshold policy is local or federation-scoped, not global protocol law.
For accountable nyms, any such projection stays private and requires
an independently upheld finding under [section 23](#private-execution).
Thresholds alone cannot establish authorship.

#### Private positive recognition after Alpha {#positive-benefits}

[P114-004](114-private-reputation-and-benefits-across-nyms.md#recognition)
proposes a holder-presented proof of distinct, independently validated
contributions in one domain. Keep the finding requirement above.
P114-001 must establish the independent validation mandate and review
path before activation. A threshold, payment or sanction decision alone
cannot establish a benefit. Never use a case opening for this purpose.
Preserve the original signal subject. Count its private derivative
at most once together with that signal. PB02–PB04 cover decay,
correction, self-dealing and the limits of selective presentation.

### 6. Public Adjudication Must Separate Alarm from Sanction

For public objects in a public or otherwise reputation-bearing pseudonymous
surface, Orbiplex SHOULD explicitly distinguish at least four layers:

- `flagging`
- `review`
- `appeal`
- `cartel-detection`

The core invariant is:

```text
Flagging raises an alarm.
Review forms a provisional social judgment.
Appeal challenges that judgment.
Sanction happens only after the judgment path is sufficiently grounded.
```

A cluster of flags MUST NOT by itself be treated as a final reputation penalty.
Otherwise the system becomes cheap to weaponize by:

- majoritarian pressure,
- factional mobilization,
- dynamic meme-driven clustering,
- or ordinary ideological bubbles.

The default public adjudication flow is:

```mermaid
stateDiagram-v2
    [*] --> Clear
    Clear --> Alarm: effective threshold crossed
    Alarm --> Review: open first review
    Review --> Clear: dismiss alert
    Review --> Contested: concern remains but sanction is not grounded
    Review --> Mediation: author requests mediation
    Review --> Substantiation: plural review needed
    Review --> Contaminated: procedure contaminated
    Mediation --> Clear: support falls below threshold
    Mediation --> Contested: disagreement remains
    Mediation --> Substantiation: mediation fails
    Substantiation --> JudgedSubjective: subjective dispute
    Substantiation --> JudgedSubstantiated: substantiated deregulation
    Substantiation --> Contaminated: contamination found
    JudgedSubjective --> Appeal: formal appeal
    JudgedSubstantiated --> Appeal: formal appeal
    Appeal --> Clear: appeal succeeds
    Appeal --> JudgedSubjective: prior subjective judgment upheld
    Appeal --> JudgedSubstantiated: prior substantiated judgment upheld
    Appeal --> Contested: merits review finds sanction basis insufficient
    Appeal --> AppealBlocked: eligible pool or quorum unavailable
    AppealBlocked --> Appeal: independent pool restored
    AppealBlocked --> Council: authorized escalation
    Contaminated --> Council: high-significance or repeated failure
    Council --> Review: remit for independent reconsideration
    Council --> Appeal: constitute independent appeal
    Council --> AppealBlocked: no authorized quorate path available
    Clear --> Withdrawn: author withdrawal
    Contested --> Withdrawn: author withdrawal
    JudgedSubjective --> Withdrawn: author withdrawal
    JudgedSubstantiated --> Withdrawn: author withdrawal
```

Mediation and council review are branches of one state machine, not parallel
systems of authority.
The diagram summarizes the procedure, not effect-application state. An unsuccessful
appeal does not upgrade a subjective dispute into substantiated misconduct;
only a competent merits review finding the sanction's basis insufficient leads
from appeal to `Contested`. An appellant's failure to supply new evidence does
not itself invalidate the prior finding.

`AppealBlocked` is a procedural-liveness state, neither exoneration nor confirmation
of the prior finding. Retain that finding as history; the recorded applicable
policy separately determines whether its effects are stayed or remain effective,
subject to current authority and expiry. Blockage cannot renew a hold, create guilt
or remove unrelated restrictions. The first local profile uses Council to remit
or arrange independent review, not as an additional unqualified merits authority.

### 7. Public Adjudication Applies to Publicly Indexed User Objects

The protocol described here is intended for public objects in a public or
otherwise reputation-bearing pseudonymous mode, especially:

- opinions,
- comments,
- ratings,
- short public statements,
- and other publicly indexed user-authored content.

It does not directly govern private deniable communication. At most, aggregate
and anonymized traces from private layers may inform higher-level abuse
detection, but not by silently importing private content into public
adjudication.

### 8. Protocol States Must Preserve Semantic Distinctions

A public object under adjudication SHOULD move through explicit protocol states
rather than a binary "acceptable / punished" model.

The minimum recommended state shape is three orthogonal axes:

- `lifecycle`: `clear`, `under-review`, `judged`, `withdrawn`
- `judgment_qualifier`: `contested`, `subjective`, `substantiated`, `contaminated`
- `withdrawal_reverts_event`: boolean, meaningful only when `lifecycle = withdrawn`

The equivalent diagnostic labels can be rendered as `judged.substantiated`,
`under-review.contaminated`, or `withdrawn.reverted` without multiplying the
wire enum into every possible combination.
Case-procedure progress, including `AppealBlocked`, and effect-application status
are separate from these public-object axes. Do not overwrite a judgment qualifier
with a scheduling or pool-availability failure.
These axes matter because the system must be able to say:

- "this object triggered concern",
- "this object is controversial",
- "this object was judged procedurally unsafe",
- or "this case was contaminated and cannot ground a clean sanction"

without collapsing all of those into one punitive label.

### 9. Alarm Thresholds Must Use Independence, Not Raw Count

When participants flag an object as potentially deregulating, the system SHOULD
store not only the raw signal but also enough metadata to reason about
independence and contamination.

At minimum this includes:

- object identity,
- flagger pseudonyms,
- timestamps,
- local justification or reason codes,
- and correlation hints between participating flaggers.

The system SHOULD then derive at least:

- raw flag count,
- effective independent support,
- cluster dispersion,
- growth velocity,
- and historical co-action coherence.

An alert should trigger only when all of the following are true:

- the raw threshold is reached,
- the effective independent threshold is reached,
- and initial contamination is not already too high.

Crossing that threshold creates an alert and review state, not a final author
sanction.

### 10. Provisional Holds Must Stay Mild and Reversible

If a deployment wants immediate defensive reaction, it MAY apply only a mild and
reversible provisional hold at alert time.

The hold:

- MUST have a bounded lifetime and an explicit removal/compensation path,
- MUST NOT be treated as final guilt,
- and MUST cease to affect current admission when it expires or the later review
  does not substantiate the case. A failed cleanup job must not prolong its authority.

"Reversible" concerns the continuing restriction, not erasure of past effects:
a missed opportunity or a disclosed allegation cannot be undone by clearing a
record. Preserve the original facts, append the correction, and identify any
remaining repair obligation. Soft penalties need their own validity boundary;
expiry of a hard block does not currently expire the soft factors in S040.

This keeps the safety posture responsive without letting the alert threshold
silently become punishment.

### 11. First Review Must Be Anti-Collusive and Temporarily Blind

The first review answers a narrower question than the final sanction path:

> does this alert appear to come from plural enough social concern, or mainly
> from a local faction, correlated cluster, or contaminated process?

The reviewing group SHOULD therefore be:

- smaller than the later escalation jury,
- selected with anti-collusion filters,
- and protected against premature exposure to each other's judgments until the
  declared voting barrier closes. The subject receives panel composition in time
  to exercise conflict-of-interest and veto rights; blindness concerns judgments,
  not concealment of that procedural information.

Selection SHOULD be drawn from several baskets at once, for example:

- high procedural reputation,
- medium but stable reputation,
- graph distance from the author and principal flaggers,
- topic competence,
- and low historical co-voting correlation.

Candidates SHOULD be excluded when they:

- are too close to the author,
- are too close to the primary flagging cluster,
- belong to an already overrepresented dense cluster,
- show strong prior signs of collusive co-action,
- or have an active conflict of interest.

The first review SHOULD be able to emit at least:

- `dismiss-alert`
- `continue-as-contested`
- `continue-to-mediation`
- `continue-to-substantiation`
- `mark-review-contaminated`

These baskets and temporary blindness describe lightweight anti-collusion triage,
not a replacement for a normative panel. Where `DIA-PANEL-SEL-001` applies,
reputation is an eligibility gate, not a draw weight; its uniform selection,
disclosure and party-veto rules take precedence. Hiding votes must not hide the
composition information needed to exercise those rights.

**Planned assessment-round binding (2026-10-23).** Reuse the shared
[P026 commitment/barrier contract](026-resource-opinions-and-discussion-surfaces.md#shared-commitment-and-barrier-contract)
with `eligibility = enumerated` over the admitted panel snapshot. Responsibility
owns the case, review payload, signing domain, recusal transitions and authority;
the common primitive does not turn a procedural disposition into a resource
opinion or publish private votes in Agora. Bind case, review round, reviewer,
policy and eligibility revision; changing the panel invalidates or explicitly
restarts the affected round instead of silently changing its quorum denominator.

Use one signed barrier closing the exact admitted commitment set. The existing
case-service owner and durable outbox serialize closure, reveal verification and
outcome projection. A digest reference does not prove publication time: verify
authority, admission/closure evidence, deadlines and conflicts as specified by
P026. Keep `missing-reveal`, equivocation, invalid reveal and unavailable evidence
visible; none means guilt, agreement or a zero-valued vote. Failure to obtain a
valid closure or quorum follows the existing `AppealBlocked`/escalation policy, not an automatic
sanction removal, sanction renewal or substantive disposition.

Local `local-display-only` hiding is insufficient evidence of an independent
panel judgment. Only `counted` commitments can enter a round-derived independent
assessment input, still subject to §9's independence/collusion checks and the
normative procedural-reputation rules. This does not replace those rules with a
universal voting score. Emergency protection, access to evidence, recusal and
appeal must remain available; required safety disclosure limits any claim of
cognitive blindness. Enforcement still uses S040's source-bound adapter and D7,
never the exposure core or an unqualified aggregate.

### 12. Mediation Comes Before Formal Appeal When the Participant Chooses It

Before opening a formal appeal, the affected participant MAY choose mediation
with the person or group that influenced the reputation event.

Typical cases include:

- evaluators of an artifact,
- a moderation subgroup,
- sponsors contesting how derived liability was applied,
- or other participants whose judgments contributed directly to the event.

Mediation is not mandatory. It is an optional lower-cost path that can:

- correct misunderstanding,
- add missing context,
- retract low-quality inputs,
- or narrow the dispute before it reaches a formal review group.

If mediation fails, is refused, or is inappropriate due to direct safety risk,
the participant retains the full right to formal appeal.

For public-object adjudication, mediation is especially useful after a first
review but before larger escalation. It is one bounded chance to let the author
submit justification and let original flaggers:

- maintain their flag,
- withdraw it,
- soften their classification,
- or remain silent until expiry.

If mediation drops the effective support below the safety threshold, the object
SHOULD return to `contested` or `clear`, and any provisional hold MUST be
reverted.

### 13. Community Escalation Must Be Larger, More Plural, and Anti-Collusive

If the case continues, the next layer is community escalation through a larger,
plural, anti-collusively selected jury.

This jury SHOULD:

- be substantially larger than the first review pool,
- preserve strict anti-cluster composition rules,
- require both nominal quorum and effective pluralistic participation,
- and receive the object plus structured case material, but not a herd-forming
  "N people already condemned this" summary.

Jurors SHOULD be asked on multiple axes rather than by a single binary button.
The minimum useful questions are:

1. does the object violate conditions of cooperation?
2. is the current classification too strong?
3. does the case mainly express ideological disagreement?
4. does the input procedure appear contaminated?

Each juror SHOULD also choose one class such as:

- `not-deregulation`
- `subjective-dispute`
- `possible-deregulation`
- `substantiated-deregulation`
- `procedural-contamination`

and provide a short justification.

Larger here means relative to lightweight first triage, not an unbounded crowd.
Where the normative panel protocol applies, its panel-size and quorum rules govern;
additional advisory reviewers do not acquire votes or expand the adjudicating panel.

If quorum is insufficient, the result SHOULD be `insufficient-quorum` and the
protocol MAY re-open the case only through backoff windows rather than immediate
retries.

### 14. Final Reputation Events Require Substantiation

The cautious default is:

- alert stage -> at most provisional hold,
- substantiated escalation result -> final reputation event,
- successful challenge or contamination finding -> retract or supersede the
  affected reputation consequence and recompute current projections while
  preserving procedural metadata. Already observed external effects require
  correction or compensation, not a claim that history was rolled back.

This is the point where the proposal most clearly rejects soft tyranny by raw
majority. The sanction should be grounded only after enough independent review
has survived:

- anti-collusion filtering,
- mediation or challenge opportunity,
- and a plural final review path.

### 15. Object Withdrawal Should Revert the Linked Reputation Event When Early Enough

The author MAY withdraw the object regardless of case status.

If the object is withdrawn within a policy-defined early window, the system MAY:

- mark the object as withdrawn,
- revert the linked reputation event,
- and keep only the procedural metadata needed for audit, cartel detection, and
  historical reconstruction.

This gives the protocol a repair path without pretending that the case never
happened.

### 16. Formal Appeal Uses an Independent Randomly Selected Community Group

A formal appeal MUST be handled by an independent randomly selected community
group whose members:

- did not participate in the original decision,
- have supplied an admissible COI declaration and have no disqualifying conflict
  of interest in the matter,
- and are numerous enough to avoid being weaker than the original decision
  surface.

#### Size and exclusions {#appeal-size}

For each challenged decision require at least as many voting reviewers
as the body that made it. For a protected appeal require at least three,
even for an automatic decision. Apply any higher minimum. Validate
capacity in advance. Flaggers and advisers have no vote.

For a cumulative measure, take the union of exclusions across all
contributing decisions without adding their panel sizes. Apply
[Panel Selection §11](../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#review-size)
across changes of keys, including alternates and reserves. In J three
findings and a confirmation, each by three people, still require
at least three independent appeal reviewers. A smaller pool triggers
escalation. Never reconstruct erased links to seat a replacement.

The purpose is procedural symmetry. A participant should not need to overturn a
group decision before a smaller or less independent body than the one that
produced it.

The governing rules are not a blank slate: `DIA-PANEL-SEL-001` defines eligibility,
recusal, party veto, quorum and insufficient-pool escalation for panels in its scope.
Its VRF mechanism remains a hypothesis. Different lightweight local profiles may
specialize admissible pools and selection only within their declared competence
and the normative floor described in section 25. The resulting process stays:

- auditable,
- conflict-aware,
- and challengeable.

This rule applies both to ordinary appeal of participant-level decisions and to
appeal of public-object adjudication results.

### 17. Newcomers Use Slow-Start Capability Limits

A new or low-evidence participant SHOULD receive narrow initial influence
limits.
The canonical newcomer fixtures are:

- `doc/schemas/examples/default.surface-access-policy.json`
- `doc/schemas/examples/newcomer.participant-entry-profile.json`
- `doc/schemas/examples/newcomer.participant-effective-limits.json`

These limits are not a punishment. They represent influence that has not yet
been earned. `participant-entry-profile.v1` is a computed subject read model.
`participant-effective-limits.v1` composes entry defaults, surface policy,
sanctions, and appeal results into the runtime-facing view.
A separate `participant-capability-limits.v1` artifact may express sanctions or
explicit restrictions, but it should not be confused with ordinary newcomer
entry policy.

### 18. Spam, Solicitation, Advocacy, and Fraud Are Surface-Abuse Classes

Orbiplex SHOULD avoid global worldview bans. It SHOULD instead regulate how
shared communication and marketplace surfaces are used.

The default abuse rules are:

- no broadcast or unlimited unsolicited DM for fresh participants,
- no mass import of contacts without relationship or recipient consent,
- no unsolicited political, ideological, religious, campaign, or financial
  persuasion outside opt-in surfaces,
- clear tags for advocacy and campaign content,
- material conflict-of-interest and sponsorship disclosure,
- marketplace offers through explicit marketplace/service surfaces, not hidden
  acquisition funnels,
- low value caps and escrow/procurement contracts for newcomers,
- no transferable reputation from self-dealing or closed receipt loops.

This preserves pluralism while defending the surfaces on which pluralism
depends.

### 19. Governance Council Is Reserved for High-Significance or Contaminated Cases

The governance-council layer SHOULD remain exceptional.

It is appropriate only for cases such as:

- highly precedent-setting disputes,
- very large or heavily contested public cases,
- repeated failed escalation attempts,
- explicit `review-contaminated` outcomes,
- or disputes that require constitutional interpretation.

The design goal is not to create a standing aristocracy. The goal is to provide
one higher procedural layer for rare cases where ordinary community escalation
is insufficient or itself compromised.

Council composition SHOULD mix:

- attested expertise,
- procedurally trusted participants,
- anti-cluster random selection,
- and rotating civic assessors.

Council decisions SHOULD permit:

- full justification,
- separate opinions,
- conflict-of-interest registry,
- ex post audit,
- and doctrinal revision later without forcing retroactive erasure of every old
  case.

For the first local correction profile, the Council destination must identify an
authorized body able to arrange independent review or remit a contaminated case.
If that route is also unavailable, retain an explicit blockage, not a synthetic
ruling. Any later merits-adjudication role requires its own applicable mandate and
panel safeguards; the label `Council` alone grants none.

### 20. Anti-Collusion Sweep Must Be a Separate Continuous Subsystem

Cartel detection should not live only inside one case file. Orbiplex SHOULD run
it as a separate periodic sweep over many cases.

Its purpose is not primarily punitive. It is to:

- detect correlated procedural force,
- reduce the influence of highly correlated groups,
- improve future jury selection,
- mark cases as potentially contaminated,
- and, only when needed, open separate procedural-abuse review.

Useful sweep inputs include:

- flagging history,
- co-voting history,
- co-occurrence in disputes,
- timing patterns,
- mutual reputation boosting,
- topic distribution,
- asymmetry of targeting,
- and mediation and escalation metadata.

The MVP baseline detectors are deliberately narrow:

- sponsorship: abnormal sponsorship velocity,
- public adjudication: co-flagging coherence across objects,
- marketplace: closed-loop receipt detection.

Additional detector families should be added only when a concrete operational
need appears, so "anti-collusion" does not become an unbounded bucket.

The sweep SHOULD prefer graded outputs such as:

- `low-correlation`
- `watch`
- `elevated-collusion-risk`
- `high-collusion-risk`

rather than a binary "cartel / not cartel" ontology.

This again matches the apophatic-enactive caution of the proposal: the system
should first see dynamic correlated patterns before it reifies them as enduring
factions.

### 21. Influence Weighting Must Track Independence

The effective force of a set of flags or votes SHOULD depend not only on the
number of accounts but on their independence.

In practice this weighting should inform:

- alert thresholds,
- mediation outcome assessment,
- escalation validity,
- contamination scoring,
- and future reviewer selection.

This means that 150 accounts from one dense correlation cluster need not count
as 150 independent judgments.

### 22. Public Agora Nodes May Host Aggregates, Not Final Authority

Public Agora nodes MAY host public aggregation and query surfaces for
reputation-relevant artifacts, for example:

- public counts of flags, reviews, and appeals,
- public timelines of object-case state transitions,
- public derived read models for artifact reputation,
- public candidate projections of participant or nym reputation,
- and public dashboards of collusion-risk or contamination markers.

This is acceptable because Agora is already the public substrate for ingest,
query, and subscription of relevant records. What MUST remain separated is the
difference between:

- storing and serving public facts,
- projecting those facts into one read model,
- and issuing an authoritative reputation judgment.

Therefore a public Agora-backed reputation surface is allowed only as:

- an index,
- a projection,
- a read model,
- or a publicly inspectable candidate view.

It MUST NOT silently become the sole authoritative reputation layer for the
network.

If a federation or community wants a public Agora-backed reputation service,
that service SHOULD be modeled as a separate policy-bearing component operating
over Agora data, not as Agora itself.

This preserves the stratification:

- Agora stores and serves records,
- reputation components evaluate policy and derive judgments,
- nodes remain free to accept, reject, or down-weight a given public projection
  under local policy.

### 23. Pseudonymization Class Changes the Appropriate Mechanism

The concrete membership, sponsorship, reputation, review, mediation, appeal,
and collusion-handling mechanics MUST depend on the pseudonymization class and
accountability surface defined elsewhere in Orbiplex.

This proposal explicitly does **not** assume that one mechanism fits:

- `accountable-nym`,
- `private-nym`,
- public federation participation,
- local community participation,
- organization-scoped membership,
- or future stronger anonymity constructions.

Examples:

- in an `accountable-nym` context, ordinary public or domain reputation and
  sponsor liability may be appropriate,
- in a `private-nym` context, community-local invite graphs, scoped reputation,
  sealed adjudication, or group-local exclusion handles may be more appropriate
  than portable public sanctions,
- a private group may need stronger local exclusion without creating a global
  cross-group correlation handle,
- and an organization may use different membership visibility and appeal pools
  from a public federation.

Therefore the invariant is:

```text
The stronger the public blast radius, the stronger the accountability hook.
The more consent-bound and private the context, the stronger the unlinkability default.
```

This proposal should be implemented in conjunction with the evolving nym and
root-identity documents, not as an independent identity regime.

#### Private execution for Alpha {#private-execution}

Under [P112](112-nymosium.md#accountability), the merits panel decides
only the act before it. It sees neither the threshold result nor the
resulting effect. The same limit applies on review of the merits.
The private executor maintains the restricted Responsibility projection
under independent control, separate from eligibility, issuance, custody,
the ordinary case owner and all panels. Require a separate basis for
each act. Check the [P113 threshold](113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
only on authorized transitions. No caller may submit pairs of acts or
vary a window to discover a common subject.

For quarantine, a separate confirmation panel privately checks the
proposed measure against the authorized predicate and redacted grounds.
The [private projection](#private-case-projections) screens the frozen
candidate pool against every contributing case and the current act
before the draw. Keep the contributing list private. Recheck exclusions
and the predicate at confirmation. Missing independence, evidence,
quorum or appeal reserves blocks quarantine.

The proposed [U1 procedure](../../normative/50-constitutional-ops/en/IDENTITY-UNSEALING-BOARD.en.md)
permits private execution with `scope_granted = none`. A separate
`node_id` decision concerns a specific infrastructure abuse only.
Stay any irreversible disclosure until confirmed notice, expiry of the
objection window and resolution of timely objections. Only an independently
authorized, narrowly necessary response to imminent danger may depart
from this sequence. Record the grounds and require prompt independent
review and notice. Alpha exercises disclosure refusals only.

Give the affected person private notice, reasons, appeal status and
separate challenges to the binding and the merits. Preserve access
after key replacement, expiry and correction. Verify standing without
exposing a stable identifier to any panel. Route complaints about
officials outside the implicated body.

Only the designated case execution owner and authorized oversight may
receive the actual effect receipt. A reporter can verify only the status
of a remedy in their own case (`pending`, `applied` or `corrected`).
Require observed action on that remedy before reporting `applied`.
When no such remedy applies, issue a separate neutral procedural closure.
Neither path reveals other findings, threshold crossings, sanction
selection or a target identifier.

#### Standing nyms after Alpha

For [P112-020](112-nymosium/nym-personas-and-operation-proofs.md#withdrawal)
use the private subject and the exact operation, topic and term of
each authorized effect. Neither the number of matching keys nor the
number of blocked retries adds a finding. Reuse appeal and correction
readback. NP08 must leave other acts and protected access untouched.
Repeat [the NP09 confirmation comparison](112-nymosium/persona-privacy-baseline.md#vectors)
under AP06. Recognizing K in the public corpus cannot authorize
retrieval or disclosure of which earlier acts qualified.

### 24. Concrete Mechanisms Remain Community-Policy Objects

The following items are intentionally left as policy parameters or later
artifacts:

- sponsor count required for entry,
- sponsor-liability window,
- alert thresholds,
- minimum effective-independent support,
- contamination cutoffs,
- thresholds for artifact-to-author reputation projection,
- mediation timeout and admissibility,
- size and eligibility of review and appeal pools,
- evidence threshold for high-stakes sanctions,
- whether reputation is public, domain-local, community-local, or hidden,
- and how pseudonymization-class-specific exclusions are implemented.

Orbiplex should freeze the shape early, but not pretend that every community
must share identical social mechanics.

**Required Alpha policy.** [P113](113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
binds one such set of rules to the root through P076-048.
Use [P113-001 revision 4](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
for synthetic jurisdiction J. Apply the [P051-022 decisions](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions)
when modeling the two proceedings and private correction path. Keep
the exclusive deadline for issuance (T + 24 hours) separate from the
24-hour duration after R. Never renew a decision by retry.

Responsibility validates the rules and selects the procedure.
Count independently upheld acts in scope. An alarm, a low score or an
opinion cannot establish a finding. Reuse the existing mandate,
private case and effect boundaries with a versioned publication
profile. Preserve the earlier local test-subject qualification scope.

P113-004 supplies the policy evaluation. P112-007/008 and P113-005/006
require the applicable P051-006/007 and P051-019/020 paths for confirmation,
notice, appeal, deadlines and observed correction.
The optional [council gates](113-federation-accountability-policies-and-delegated-sanction-authority.md#voting)
cannot replace a required independent panel or authorize opening a nym.

### 25. Close the Correction Loop Without Creating Another Authority Plane

P051 owns the social procedure; [S040](../60-solutions/040-capability-limited-restrictions/040-capability-limited-restrictions.md)
owns restriction enforcement under P018. Neither a Room role, a Corpus Chair
decision, a signed artifact nor a notification action supplies adjudication
authority by itself. An admitted community policy must name the authorized
decision makers, affected surface, evidence threshold, conflict exclusions and
appeal path. Operator authority to run a host is not automatically authority to
judge its participants.

The first local profile is a bounded, non-disclosure community correction procedure,
not an implementation claim for the full constitutional panel system. It must
declare stakes, competence and limits. Constitutional, high-stakes or identifying
disclosure cases cannot remain in this lighter procedure merely because it is
locally available; route them to the applicable normative procedure or expose the
missing route as blocked. Local autonomy does not waive the rights floor.

| Upstream norm | What this slice preserves and newly determines |
| --- | --- |
| [Panel Selection](../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md), `DIA-PANEL-SEL-001`, sections 2–8 and 11 | Full panel rules govern constitutional/high-stakes/adversarial panels: eligibility, uniform draw, COI and prior-service exclusions, veto, quorum and tiered escalation. P051-002 names the lighter triage scope and the boundary requiring this procedure; it does not replace those rules with reputation baskets. VRF selection remains a mechanism hypothesis. |
| [Abuse Disclosure](../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md), section 9 | Notice, appeal and a new review composition apply on its sanction/disclosure track. The first local profile adopts at least 14 days to file an appeal; urgent protective isolation is a separate decision, not automatic closure of that window. |
| [Procedural Reputation](../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md), sections 2 and 8 | Procedural reputation and identity assurance remain separate eligibility gates; evidence is portable, not an automatically accepted score. Local fixtures do not validate the hypothetical scoring functions. |
| [Reputation Validation](../../normative/50-constitutional-ops/en/REPUTATION-VALIDATION-PROTOCOL.en.md), M11 and section 5 | Reuse M11's reason, review/expiry and appeal-path evidence for denials. P051-008 qualifies a local correction mechanism, not the simulation/shadow/pilot/adversarial-review sequence for reputation leverage. |
| [Node Rights Card](../../normative/50-constitutional-ops/en/NODE-RIGHTS-CARD.en.md), rights and graduated enforcement | Preserve inspection, appeal, subsidiarity and the rights floor against an operator. This slice binds each sanction to its author, basis, deadline and route back, without granting the operator adjudicative power. |

The 14-day local floor is an explicit profile decision, not a claim that every
normative track has the same deadline. Panel Selection §7 lists 14 days
for normal and 7 for critical appeals. Its protected abuse exception
applies the 14-day minimum of Abuse Disclosure §9 on both tracks,
including after earlier isolation. P051-002 must pin the applicable
track and start event. Queuing or failed delivery cannot establish
receipt. Longer applicable protections remain in force.

The smallest useful implementation is one community-local public-object case:

```text
signal -> case + assigned owner -> bounded review / optional mediation
       -> reasoned decision -> authorized effect -> observed effect receipt
       -> notice + independent appeal -> correction -> recomputed effects + notice
```

This is a composition of existing contracts with a small case-domain state
machine, not a new transport, global reputation service or generic workflow engine.
No sanction, insufficient evidence, voluntary repair and contamination are legitimate
outcomes. Insufficient quorum is an explicit procedural blockage, not a merits
verdict. Silence, missed notification or an expired review window is not agreement,
guilt or permission to extend a hold.

Each open case must retain an accountable procedure owner, a next action, its
deadline, and an explicit escalation destination. Ownership transfers require
acceptance by the successor and a durable handoff. Departure, expiry or revocation
of an owner leaves an actionable unassigned/blocked state; it neither closes the
case nor silently delegates it to the infrastructure operator. Historical
decisions retain their authors after handoff.

The case owner persists distinct review deadlines, appeal-filing windows and
effect-validity limits. S020 owns wake-ups and bounded reconciliation launches,
not the meaning of those deadlines. Admission checks current mandate/effect validity
synchronously, independently of scheduled cleanup. Read-only inspection may derive
an overdue status but must not execute a correction. The baseline does not promise
proactive detection while Scheduler and all declared triggers are unavailable:
validity is enforced on use; durable reconciliation and notices resume through an
authorized execution path or resumed scheduled work. A stronger proactive guarantee
needs a separately declared independent monitor, outside this slice, not a private
timer loop hidden in the case service.

Record separately the signal author, subject, reviewer, decision authority,
effect executor and appeal authority. Bind actions to the exact case revision,
object revision/digest, policy revision, target decision and admitted mandate.
Historical replay uses retained inputs; new effects recheck current authority,
revocation and time validity. A policy change must not silently rewrite the
standards used to judge the original action.

Appeal can be filed without participating in the disputed Room or receiving a
notification. Selection retains auditable eligibility, recusal and randomness
evidence under the chosen policy; another agent or nym controlled by the original
decision maker is not evidence of independence. If a valid appeal pool cannot be
formed, expose that blockage and use the declared escalation path, not the
original group relabeled as an appeal body. Do not require civil-identity
disclosure or cross-community correlation merely to establish a review pool.
If the case owner or host operator is a party, they cannot accept the case as its
adjudicator, including through controlled alternate identities. Transfer requires
an independently authorized recipient's acceptance; otherwise record the blockage
and escalation destination. OQ6 concerns provisioning that route, not permission
for self-adjudication. The admitted policy must also state the effect-stay rule
during an appeal or blockage; runtime must not invent one.

### 26. Correct the Targeted Consequence, Not the Whole Participant

A correction targets identified decisions and their derived effects. It does not
grant new privileges, erase unrelated sanctions, override protected floors or
reopen revoked capability passports. Newcomer defaults remain entry policy, not
evidence of misconduct.

Maintain case/source attribution above S040 and recompute the remaining applicable
restrictions after a retraction. The current participant-wide clear operation is
not a case-specific undo. Likewise, `membership-policy-core`'s ordered overlays
are a deterministic composition mechanism, not authority precedence: an
`appeal-result` appended last must not defeat an unrelated case merely because
its value is `allow`.

The composition adapter must account for existing operator-imported restrictions
as independent sources and serialize or fence all competing writers. Unknown
source attribution blocks automatic relaxation and is visible for reconciliation;
it is not permission to retain an already-expired case effect. Recompute only
from still-applicable sources, with explicit bounds on sources and evidence.

Before the adapter's first case effect or correction, P018-13 must inventory the
existing restriction records and clear tombstones and retain a revision/digest-bound
baseline. Represent retained operator inputs as `legacy-operator-source`, preserving
their original evidence and unknown attribution; the label is not proof of a signed
verdict or recovered case ownership. Fence every writer during cutover and verify
effective restrictions at the same evaluation time for valid, unambiguous sources.
Malformed or ambiguous inputs retain their source and a typed refusal/diagnostic;
preserving a legacy fail-open result is not a compatibility goal. Resume a partial
migration idempotently before enabling correction. Unresolved inputs require
explicit reconciliation, not guessed attribution or silent removal.

Keep procedural outcome and effect application status separate. A successful
appeal can coexist with pending local recomposition or unacknowledged remote
correction delivery. Completion requires receipts for the declared effect scope;
unreachable consumers remain pending or explicitly unresolved. A local clear
cannot retract a publication already observed elsewhere.

### 27. Separate Protection, Reintegration and Systemic Repair

This extension implements the direction in [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md),
"Care and Justice as Two Relational Modes", [Membership and Sponsorship](../../normative/50-constitutional-ops/en/MEMBERSHIP-AND-SPONSORSHIP-POLICY.en.md),
"Sanctions and Return Path", [Abuse Disclosure](../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md),
section 7, and [Reputation Validation](../../normative/50-constitutional-ops/en/REPUTATION-VALIDATION-PROTOCOL.en.md),
M8 and intervention-effectiveness review. It adds reviewable responsibility and
evidence, not a new sanction ladder or adjudication mandate.

| Concern | Responsibility | Boundary |
| --- | --- | --- |
| Protection | Contain a specific evidenced risk through existing P018/S040 effects, with individual grounds, current admission and independent validity. | Systemic review or repair must not delay necessary protection; aggregate prevalence is not individual evidence. |
| Reintegration | Record explicit, reviewable return conditions tied to repair and behavior, and evidence of their assessment. Request any authorized narrowing through existing source-addressed correction. | Meeting return conditions does not clear unrelated restrictions, grant missing entry rights, rewrite historical findings or establish that return is safe without assessment. |
| Systemic repair | Review access rules, incentives and sponsorship practices; record a proposed correction, accepted responsibility or escalation, execution evidence and outcome review. | A plan does not authorize its execution. Responsibility must use the target component's authorized interface, not mutate its configuration or policy directly. |

The prevalence of violations is grounds for reviewing the conditions of
cooperation, not an independent basis for increasing or reducing sanctions against
a particular participant. Do not introduce a demoralization score, a universal
percentage threshold, collective guilt or automatic sanction changes from report
volume. Agent/Corpus analysis may support review, never supply authority.

Preserve the norms' MUST/SHOULD distinction: record justified non-applicability or
deferral where appropriate rather than making every repair field a prerequisite
for urgent protection. An unavailable or conflicted owner requires a competent
recipient or explicit blockage; infrastructure ownership does not authorize
self-adjudication. Neither a missed repair deadline nor a pending outcome review
renews a protective restriction or establishes a new violation by itself.

## Reuse and Implementation Recommendations

### Private case projections

At each upheld finding, admit its keyed reference digest together with
the complete set of scoped keyed digests of everyone who adjudicated it.
Authenticate completeness against the signed roster and finding revision.
Use a key purpose distinct from finding references, with custody
independent of projection storage. Match adjudicators by verified
continuity within scope, including across key changes. Keep raw
identities, rosters and findings with their owners.

The independently controlled selector freezes the full candidate pool
including reserves, assigns fresh positions in random order and keeps
the sole position-to-person map. Follow [P112 screening](112-nymosium.md#exclusions).
The projection compares only keyed digests at opaque positions with
the union of exclusions. Return a mask and proof of complete screening
bound to this ordered pool, draw and revision. Verify both before
applying the prescribed draw order. Never reverse a reference or query
a case owner. Reuse the frozen inputs on retry and for replacements.
Check continuity across key rotation. Missing coverage, an uncertain
match or an expired proof blocks quarantine.

Bound the projection by the rule window plus the applicable appeal
period. When a measure depends on a series, preserve its full exclusion
set through the [act window plus confirmation time C](113-federation-accountability-policies-and-delegated-sanction-authority.md#confirmation-clock)
unless invalidated earlier, even after a finding ages out. Retain
only the resulting screening proof for the frozen draw and appeal
reserve for bounded review. Neither record can extend counting or
authorize a new series.
Expire each index and its recoverable copies at its own cutoff.

Reuse P051-006/007 for independent review and deadlines, P051-019/020
for protected participant actions and S039 for private notices. Encrypt
each initial notice end to end only after the owner verifies the
[nonce-bound X1 proof](112-nymosium.md#return-pool) for the exact
one-use destination. Routing sees only the envelope. Keep the local case
reference inside the ciphertext. Verify a single-use proof of standing
bound to that local case, action and challenge. After key loss, repeat
the ordinary private continuity check at eligibility. Replace the
[sealed pool](112-nymosium.md#return-pool) on the normal schedule
without certificate renewal. Use [pending notice recovery](#pending-notice-recovery)
if the person has no case reference. X1 checks continuity for
the replacement dispatch. Only the independent standing verifier
checks the new appeal proof. Eligibility receives no case reference,
challenge or appeal signal.

For a protected appeal let the appellant supply a fresh one-use
[reply destination](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation) with independent proof of
standing. Verify it before encryption. After X1 expires, neither
reopen the binding nor require a live measure. Accept a filing even
when proof is lost. Withhold access pending independent review.
Check the [complete U1 request](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#authority) in separate views
before each authorized use. Reject mixed purposes and shared keys
that could link the views.

For every finding in J, check [endpoint acceptance](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
of the complete notice separately from personal receipt. Only a
verified acceptance for an earlier counted finding, committed
strictly before the act decided at the current T, qualifies as prior
warning for I2. No substitute can supply it. Only confirmed personal
receipt starts the appeal period.

Apply the [fixed I2 interval](113-federation-accountability-policies-and-delegated-sanction-authority.md#counting).
At three or more findings require a fresh eligible finding on
the I2 route, prior warning, no live marker and no pending or
active competing measure in scope. Reserve once at T and use the
three fixed inputs for correction and exclusions. Erase the
[private marker](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review)
at T + 44 days. A drop in the count, timeout, reversal or replay
cannot move that cutoff. Only a fresh finding can reserve again.
The marker never blocks an independent I3 review.

Preserve party veto rights. In J apply the [verified dispatch rule](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#veto).
Separate X1 proof, direct or [substitute service](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks)
for veto, and confirmed receipt for appeal. Authorize one procedural
U1 dispatch per attempt and roster. Require three verified failures
spanning a full window, independent certification and a separate
advocate with the person's remaining veto. Give that advocate a
full window. On inactivity [replace the advocate](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#advocate-replacement)
and verify acceptance again. Allow the full window within the original
deadlines. Without a mandate or on failed replacement, record blocked
seating, preserve the complaint and refer to independent oversight.
Neither absence nor substitute service starts the filing clock.
Upholding a service or roster objection requires rehearing and
correction. A rehearing preserves the original act and its counting
cutoff. Give the new ruling a fresh appeal opportunity without a
second insertion or a new sanction clock. Missing decision votes
never authorize a measure.
After a panel change serve all parties again. Preserve exercised vetoes
until lawful full reconstitution. Keep rulings and individualized
reasons private. Apply [the protected publication rule](../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#protected-publication)
to timing, panel records and cumulative releases together.
Send only separately authorized effects to [P018-15](018-layered-capability-limited-participant-restrictions.md#implementation-status).
Check dependencies at the original cutoff on correction. After erasure
use only the authorized [decision witness](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#correction). End an
unsupported measure without reconstructing the private series.
A correction cannot select a new route or create a restriction.
Keep source receipts private. Remote case replication (P051-009) and
qualification of the broader case service remain separate.

#### Recover an undelivered notice {#pending-notice-recovery}

On an authenticated private refusal due to an active measure,
eligibility returns its opaque `local/update-ref` to the affected
participant. Offer recovery directly from that refusal, without an
old nym key, case reference or prior delivery. The participant sends
the reference through the protected route to effect execution.
Resolve it against the current local effect source and revision.
Only the corresponding pending action reaches the case execution
owner, who issues a one-use challenge. Keep the reference out of
case records, panels, notices and logs. Never call back to eligibility.

The reference only locates an effect. Require [X1 rebind](112-nymosium.md#return-pool)
and a fresh verified destination before releasing a new notice.
Reject mismatches and replay without revealing case existence or
consuming another person's opportunity to recover. End lookup on
correction or expiry. Keep independent filing and review available
even when the reference is unavailable. A refusal or reissue alone
meets no notice prerequisite. Verified endpoint acceptance can
count only for a new finding whose act occurred strictly after
the acceptance commit. It cannot start the filing period.

Independent oversight reviews attempted misuse, refusals, delayed notice
and reversals under its own mandate. Record compelled release as a
separate incident. Notify the affected person as soon as legally permitted.
Recheck any notice restriction until it lifts. Use fixed reporting periods and
confidential totals. Suppress small cells and complementary breakdowns
that would reveal them. Provide no arbitrary filters or case drill-down.

### Existing Seams and Their Limits

Inspected on 2026-10-10 against the working tree and
`node:docs/implementation-ledger.toml`. These are implementation entry points,
not runtime acceptance results. This table records the pre-slice inspection;
the 2026-10-10 implementation checkpoint below supersedes its restriction gaps.

| Concern | Reuse | Boundary still to implement for P051 |
| --- | --- | --- |
| Surface policy and effective limits | `node:membership-policy-core/src/lib.rs`: `decide_surface`, `project_effective_limits`, source-tagged overlays and fixture/property tests | Ledger `membership-surface-access-policy-core` is `partial`: no complete daemon/storage/UI admission path. Admit sources, check validity and authority, then supply deterministic, case-aware composition. |
| Restriction application | S040/P018; `node:daemon/src/execution_host.rs`, `node:daemon/src/lib.rs`, `node:daemon/src/state_checkpoint.rs`, `node:daemon/src/tests/participant_policy.rs` | One current record per participant; clear is participant-wide; one hard expiry does not cover the soft layer or several independently expiring cases. Schema validation and `decision/author` text do not authenticate a community verdict. The pre-slice snapshot dropped an unparseable hard expiry through `.ok()?`; P018-13/14 now replace runtime reads with source-aware composition and retain malformed sources with explicit refusal diagnostics. |
| Identity and bounded relationships | P034 and S032; existing caller bindings and `local-relationship-core` | Reuse verified actor/owner context and private eligibility inputs. Relationship membership is not a grant; node-operator assurance is not reputation or a jury mandate. |
| Facts and recovery | S028; `node:temporal-event-log`, `node:storage-runtime`; existing restriction commit stream and notification store | One case-domain source of truth, rebuildable projections and an idempotent effect outbox; do not invent a global transaction registry or copy the case history into S040. |
| Attention and human action | [S039](../60-solutions/039-notifications/039-notifications.md), P057; `node:notification-core`, `node:notification-store`, `node:daemon/src/notifications_host.rs` | Recipient-bound case notices and registered actions must call the case owner, recheck revision/mandate, and report its result. Queue insertion, delivery, opening and substantive response are distinct. |
| Deadlines and long work | S020 Replay Scheduler; S029/P055 Bounded Deferred Operations | Scheduler wakes bounded reconciliation jobs; deferred handles describe individual work, not the lifetime of a social case. Admission itself checks expiry even if the scheduler is down. |
| Evidence exchange and provenance | S023 Artifact Delivery; S043/P081 causal context and execution receipts; P090/P086 evidence distinctions | Add domain acceptors and case-specific evidence references. Delivery, signature verification and host observation do not establish guilt, independent support or final adjudication. |
| Optional deliberation and policy extension | S036 Room, S038 Corpus, S047 Agent; P085 and `node:semantic-registry-core` | Reuse conversation/review assistance and exact revision-bound policy admission patterns. No existing generic social-policy registry or autonomous adjudicator is claimed. Agent output remains advisory; private case data needs its own disclosure/egress admission. |

Canonical companion contracts:

- [S019 Middleware](../60-solutions/019-middleware/019-middleware.md) and
  [P080 channel executor](080-multiplexed-middleware-channel-executor.md), with
  [S015 Module Store](../60-solutions/015-host-owned-module-store/015-host-owned-module-store.md)
  and [S016 bounded runtime](../60-solutions/016-bounded-local-server-runtime/016-bounded-local-server-runtime.md);
- [P034 operator binding](034-node-operator-binding-and-derived-node-assurance.md)
  and [S032 local relationships](../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md);
- [S028 temporal storage](../60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md),
  [S020 Scheduler](../60-solutions/020-scheduler/020-scheduler.md) and
  [S029 deferred operations](../60-solutions/029-bounded-deferred-operations/029-bounded-deferred-operations.md);
- [S023 Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md)
  and [S043 horizontal primitives](../60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md);
- [S036 Room](../60-solutions/036-room/036-room.md),
  [S038 Corpus](../60-solutions/038-corpus/038-corpus.md) and
  [S047 Agent](../60-solutions/047-agent/047-agent.md);
- [P085 extension admission](085-operator-sovereign-extensibility-and-experiment-packages.md),
  [P090 inference provenance](090-inference-execution-provenance-and-non-local-disclosure.md)
  and [P086 observation](086-component-communication-observation-and-trace-sessions.md).

### Case Service Hosting Decision

The implementation direction is a small Rust domain core, a case service hosted
through existing middleware, and a host-owned enforcement adapter. The service
records and guards the procedure; it is not an autonomous judge, a generic ticket
system or a new workflow engine. A procedural owner recorded in a case remains an
accountable actor, not the service process or its infrastructure operator.

1. **Rust core.** Keep case data, the transition table, semantic validation and
   replay/projection pure. Supply time and verified authority context explicitly;
   the core does not read the clock, files, network or daemon state. Reuse
   `membership-policy-core` vocabulary and evaluators where their semantics match;
   do not move the case lifecycle into that kernel or copy its policy composition.
   Keep runtime dependencies above the core and enforce that direction in tests.
2. **Middleware-hosted service.** Use S019/P080's supervised `channel_json`
   lifecycle, authenticated session, module reports, declared routes and host-call
   bridge. Reuse existing package admission, module data-directory and bounded
   runtime facilities instead of adding a private supervisor, listener or IPC
   protocol. The service owns the case fact store, rebuildable read models and
   durable effect outbox under S028, reusing existing storage primitives. Case
   transition and pending-effect intent share a transaction; host application is
   a separate, recoverable step, not a cross-store atomicity claim.
3. **Host-owned enforcement adapter.** Keep P018/S040 source composition, current
   authorization and restriction application behind the host boundary. The service
   requests a case-scoped effect through the existing host-call mechanism; the
   host checks caller binding, case/decision revision, mandate, target, revocation,
   validity and idempotency before applying it and returning an outcome. Module
   admission is not adjudicative authority. Do not expose unrestricted operator
   import/clear to the service or let it write the restriction store directly.

P051-002 defines the narrow command/outcome boundary jointly with P018-12. Any
missing operation is explicitly registered and schema-gated under P072; the
existing bridge is reused, not assumed to already provide a case-effect API.
`responsibility-core` / `responsibility-service` settle the local crate and process
boundary under P051-003 without duplicating the
Rust rules in a second implementation. Follow `node:DEV-GUIDELINES.md`; create
separate crates only where the dependency boundary warrants them. Daemon routing
stays a thin adapter, not the owner of social procedure.

Reuse S039 for notices and action delivery, S020 for bounded reconciliation
launches, and S029 when one operation needs a deferred handle. None replaces the
case's durable history. Detachment or loss of a required host capability leaves
pending work and an explicit unavailable/blocked outcome; reattachment revalidates
authority before retrying. It cannot transfer adjudication to the host operator,
renew a restriction or turn an unacknowledged effect into success. Existing host
admission continues to enforce effect validity independently of service uptime.

### Small Contracts Before Endpoints

Specialize only the first required artifacts from the family below. Freeze a
transition table and semantic validators before implementing UI or importing
remote judgments. Common case bindings should include `case/id`, `case/revision`,
`subject/ref`, `object/ref` plus digest, `surface/id`, `policy/ref` plus revision,
actor/mandate references, validity and targeted predecessor/effect references.
These are design requirements, not newly published schema fields.

Keep community criteria and thresholds in admitted policy data; do not create a
closed repertoire of acceptable opinions, problem topics or successful outcomes.
Start with explicit local policy admission; portability and signed community
packages are later adapters, not prerequisites for local correction. Where a
semantic-registry specialization is used, preserve exact binding, expiry,
revocation and unresolved-ceiling semantics. Package admission cannot create
adjudicative authority by itself.

Schema Gate must protect the exposed contracts, with semantic checks for current
mandates, target identity and permitted transitions in the owning core/host.
Register operations under P072 with their actual dispatch/host-route boundaries;
an inspection capability must not expose operator mutation. Reuse existing
signing, canonicalization, delivery and caller-binding facilities, not ad hoc
signatures, HTTP callbacks or UI-supplied actor identities.

### Durable Correction and Bounded Attention

Persist the authorized case transition and pending effects atomically in the case
store. Apply effects through existing owners with a case/effect-scoped idempotency
key; append their outcome references. Retry after restart without double sanction,
duplicate reputation events or repeated notices. Cross-store failure stays a
reconcilable pending effect, not a fabricated atomic success.

Use source-addressed retractions/supersessions for reputation projections. Keep
sealed or access-controlled evidence separate from minimal case metadata and
public corrections; neither notifications, SSE nor traces may export the full
private case. Bound retention, payload size, fan-out, queue length and retry time;
cleanup must preserve live appeal obligations and disclose evidence-retention gaps.

Protected access needs a real path: an affected participant must be able to read
the admissible reasons and file a bounded appeal despite a publication/marketplace
restriction, Room removal or muted notifications. "Not hard-blocked" alone is
insufficient; test soft cooldowns and ordinary anti-abuse limits for starvation.
This does not grant unlimited messaging or bypass recipient privacy.

### Structured Review and Repair Without a Parallel Workflow Engine

P051-010–014 extend the existing case service. The current
`node:responsibility-core/src/contracts.rs` has `RecordReview { reason }`,
decisions, evidence references and targeted correction; these are reuse entry
points, not evidence that structured repair is already implemented. Inspect the
current contracts and callers before selecting fields or new operations.

1. **Small contract extension.** Extend case/review artifacts or attach a bounded,
   case-bound artifact where that avoids coupling independent lifecycles. Freeze
   the minimal transition table before endpoints. Represent reviewed scope and
   observation window, evidence references and uncertainty, an alleged mechanism
   separately from an established finding, intended correction/outcome, owner and
   mandate bindings, accepted ownership or escalation, return conditions, review
   deadline, execution evidence and outcome assessment. These are semantic
   requirements, not preselected schema names or a closed catalogue of repairs.
   Keep criteria in admitted policy data; missing legacy information is unknown
   or not assessed, never completed, safe or harmless.
2. **Separate claims and authority.** Proposed, authorized, accepted, executed
   and outcome-reviewed claims require their own evidence. Reuse signed commands,
   current host admission and the accepted-handoff pattern rather than treating
   an owner label as acceptance. A plan's acceptance does not extend a mandate;
   execution must pass the owning component's current authorization. Preserve
   protected reasons/appeal access and the existing conflict/independence rules.
   Version changed wire/replay semantics where necessary, preserving historical
   signed bytes. Use canonical schemas, Node mirrors, Schema Gate and P072's
   existing registration boundaries; do not make operator writes module-dispatchable.
3. **Existing runtime and storage.** Keep transitions and validation pure in
   `responsibility-core`, durable coordination in `responsibility-service` through
   S019/P080 `channel_json`, and enforcement in the P018/S040 host adapter. Reuse
   S028 facts, rebuildable projections, transactional outboxes, exact receipts and
   idempotency. No second restriction engine, listener, supervisor or generic
   workflow engine. Bound cross-case references, history and review work so that
   repair analysis cannot starve protection, participant rights or correction.
4. **Attention and deadlines.** Extend the existing signed API and ParticipantSession
   UI; reuse S039 recipient-bound actions/notices. A queued notice does not prove
   acceptance, execution or receipt by the participant. P051-013 integrates review
   deadlines through P051-007/S020 bounded jobs, never a private timer. Before that
   integration, provide authorized manual review and explicit overdue/unavailable
   inspection without claiming proactive scheduling. Service/scheduler outages
   neither extend effects nor turn pending work into success.
5. **Outcome evidence, not a success score.** Build a bounded read model from
   authorized facts, distinguishing reports from confirmed harm and repeated
   reports of one incident from independent incidents. Preserve observation scope,
   window, policy/measurement revision, changes in reporting practices, evidence
   limits and participants who have not returned. Increased reporting may reflect
   better detection or trust; fewer reports or a short return time alone do not
   establish improvement. Missing follow-up stays unknown. Reviewer conclusions
   carry their basis and uncertainty; the system does not infer causality from
   these counts. Keep private cross-case evidence sealed/access-controlled and
   redact participant projections, notifications and traces.

### Necessary Dependencies Versus Lower-Rework Sequencing

The recommended implementation order is:

**A → N → B → C → D → P051-010/011/012/014 → optionally P051-013.**

The stage labels group the broader Responsibility follow-up and do not imply
completion. Normalization and recovery have separately scoped implementation
tasks P051-015/016 under their existing owners:

| Stage | Scope / existing ownership | Why prefer it before the repair slice? |
| --- | --- | --- |
| A | Admitted membership facts and runtime entry-policy integration under P051-001/004 | Reuse real admission and effective access composition when evaluating return, rather than rebuilding that integration later. |
| N | Host-state normalization under S028 and the existing Responsibility/P018 host owners | Put new facts, authorization snapshots, source revisions and receipts into the target stores, instead of extending a format already scheduled for migration. N precedes B in this follow-up plan. |
| B | Local panel procedure under P051-006 and versioned P018/S040 effect lifecycle | Reuse revisioned suspension, resumption and terminal retraction without confusing a panel disposition with applied consequences. |
| C | Procedural deadlines under P051-007/S020 | Establish the shared bounded-job mechanism; its availability does not itself implement scheduled repair reviews under P051-013. |
| D | Same-host backup, restore, reconciliation and compaction under S028 and the existing store owners | Reuse host-incarnation and receipt semantics, retention and recovery boundaries instead of qualifying a second interpretation later. |

This is a cost-of-rework recommendation, not a new hard dependency chain for the
manual repair slice. Its necessary task dependencies remain in the tracker:
P051-010 → P051-011 → P051-012 → P051-014, using the qualified
P051-002/003/005 and P018-13/14 baseline. Completion of all membership admission,
independent panels, scheduling or restore work is not a universal prerequisite.
N and D need separately scoped implementation/evidence work under their existing
owners; the ordering label does not add them to a completed baseline task.

Perform a short P051-010 contract-alignment pass **before N/B/D freeze their
interfaces**, without treating that pass as completion of P051-010 or starting
the whole repair implementation. Record the selected contract revisions,
owners, compatibility decisions and required regressions:

| Alignment point | Contract to agree | Required preservation / test |
| --- | --- | --- |
| N: durable review identity | Repair reviews have explicit identity, revision and their own deadline; facts refer to immutable authority snapshots and accepted ownership without granting a mandate. Map them to normalized stores, projections and outboxes using existing primitives. | Preserve signed source bytes, CAS, replay, idempotency and pending obligations across migration. Compare old/new projections at the same evaluation time; do not clone global authority state per repair command. |
| B: decision versus effect | Bind any repair-driven correction to the exact source and revision. Agree how `applied`, `suspended` and terminal `retracted` effects are inspected and corrected, independently of panel decisions and repair-plan status. | Correcting one source cannot clear another, resume a terminally retracted source, extend original validity or turn plan acceptance into execution authority. Preserve stale-command refusal and protected access. |
| D: execution evidence after restore | Bind new host execution receipts to the applicable incarnation. Historical evidence remains historical; current application requires explicit confirmation under the recovery contract. Include repair facts, evidence bindings, pending outboxes and live review obligations in snapshot/retention rules. | Restore preserves unfinished work without fabricating current application; compaction cannot remove live obligations, required authority evidence, idempotency or terminal fences. Extend existing D regressions rather than create a repair-only backup mechanism. |

The 2026-10-20 M0 [alignment record](../60-solutions/040-capability-limited-restrictions/040-safe-maintenance-contracts.md)
maps maintenance, review, correction, operator authority, notice and retention
owners against the selected implementation baseline. Ten canonical draft
maintenance schemas, mirrors and offline Gate/report checks freeze interface
decisions only; there is no new runtime qualification or maintenance route.
The future first new-protocol write requires an explicitly acknowledged storage-v4
fence; M0 changes no store, source authority or D7 component. This early pass does
not complete P051-010 or F-04/F-05 and cannot change the wider tracker status.

The 2026-10-20 M1 [internal progress checkpoint](../60-solutions/040-capability-limited-restrictions/040-safe-maintenance-contracts.md#m1-internal-progress-checkpoint-2026-10-20)
adds scoped epochs, exact CAS, finite retry and outside-admission WAL cleanup.
Pinned preparation finishes under v1 appends, with scoped owner/performance
conformance only. It neither opens D7 nor implements public operator authority,
durable alerts, F-04/F-05 or V3. Historical reports and tracker statuses retain
their scope; no broader task is closed by these component tests.

The 2026-10-20 M2 [internal incarnation checkpoint](../60-solutions/040-capability-limited-restrictions/040-safe-maintenance-contracts.md#m2-internal-incarnation-checkpoint-2026-10-20)
adds immutable foreign-generation history, explicit current-incarnation pinning,
addressed historical/corrupt inspection and in-flight refusal. Synthetic
membership-incarnation fixtures and restart tests qualify that internal F-04
boundary only. The old immutable facts and v1 authority remain unchanged; D7 is
closed. M3 capacity recovery, M4 operator admission, M5 delivery, V3/Q and restore
remain unqualified. This does not close P051-015/016 or extend historical reports.

The 2026-10-21 M3 [internal capacity checkpoint](../60-solutions/040-capability-limited-restrictions/040-safe-maintenance-contracts.md#m3-internal-capacity-checkpoint-2026-10-21)
adds reserved terminal abandonment, monotonic generation addresses, explicit
first-write storage-v4 fencing, host-sealed verified archive/index rotation and
bounded crash-resumable reclamation. Fresh compaction takeover preserves the
old pending command without reviving its authority. Synthetic authority and
incarnation fixtures establish internal conformance only. v1 is authoritative,
D7 stays closed, and public P072 admission, S039 delivery, V3/Q and the wider
F-04/F-05/P051-015/016 runtime/recovery gates remain open. Historical reports and
existing tracker statuses are unchanged.

The preferred path completes A–D first, then refreshes P051-010 against the actual
qualified baseline and implements the manual slice. An earlier insertion **after
A and N** is reasonable if the B/D interfaces above have been agreed, unsupported
operations remain explicitly unavailable, and later migration/regression work is
recorded. Contract agreement is not evidence that B or D works; exclude unbuilt
panel/restore behavior from that earlier profile. Do not run competing rewrites of
the same signed-command, host-store and replay contracts in parallel.

Reuse whichever prerequisite interfaces are actually complete. Excluding the
broader A–D work from the repair slice means not redoing or expanding it, not
avoiding its existing interfaces. Keep manual review independently usable even
after C lands. Integrating repair-specific scheduled jobs still belongs to
P051-013 and needs its own runtime evidence. This sequencing does not merge the
workstreams or promote local mechanism tests to real-participant readiness.

The next bounded Node plan is
`node:docs/development/RESPONSIBILITY-SAFE-MAINTENANCE-SHADOW-V3-PLAN-2026-10-19.md`.
It addresses pinned-generation progress under continuous v1 writes, F-04
foreign-incarnation history and F-05 reserved abandonment/verified capacity
recovery, then separate P072 operator authority, S039 alert delivery and exact
shadow comparison. Every stage is planned, not implemented by publication.
Shadow results compare the same pinned boundary and instant; stale preparation
cannot claim live parity. Only the two adopted quarantine identity classes may
differ, each with per-address proof and a qualified alert. v1 remains authoritative,
all D7 components remain false and no wider P051-006/007/008/015/016 scope closes.
The current F-02 conservative CAS can still starve under continuous writes;
its cost evidence does not prove progress or operator readiness.

The 2026-10-20 F-02 timing investigation is separately scoped to the internal
owner fixture. Node's
`docs/audits/RESPONSIBILITY-F02-GATE-DIAGNOSIS-2026-10-20.md` records the original
3.141-second batch-gate outlier and a new 2.135-second threshold failure, of which
2.134 seconds were measured in the interval surrounding COMMIT. Bounded
wall/thread-CPU diagnostics, controlled gate-wait/delayed-COMMIT checks and the actual owner stack distinguish
limited row work from synchronous WAL I/O. They do not identify the unique kernel,
storage or scheduling cause of the historical outlier; later passes cannot supply
that missing evidence. The coarse wall-time tail remains an open qualification
question, not a real-time guarantee. At that checkpoint, test instrumentation did
not change the existing one-second coarse regression guard, production SQLite
policy or lifecycle authority. This evidence checkpoint closes neither
pinned-generation progress, F-04/F-05 recovery, operator authorization, shadow
parity nor D7.

#### F-02 Ordinary Regression and Pinned Latency Qualification

Accepted follow-up decision, 2026-10-20: separate the ordinary bounded-work
regression from qualification of the complete admission-gate latency. This
amends the test contract, not the historical observations above.

- The ordinary owner regression requires one source-history replay, `2 * N`
  conversions for `N` sources, and at most 100 clear/copy/verify rows per batch
  gate. Capture and application acquire two separate admission-gate holds; meter
  each complete hold and report their individual maxima, not a sum or a CAS-only
  subphase. The coarse guards require less than one second of thread CPU and
  less than one second of wall time excluding only the exact COMMIT interval
  from that same hold. Do not subtract independently selected maxima or remove
  other I/O, locking or scheduling time.
- A separate pinned qualification probe retains the less-than-one-second
  **full wall-time** gate, including COMMIT. Its manifest must identify the
  source/image, fixture and volume/filesystem, SQLite durability/checkpoint
  policy, and competing workload. The threshold qualifies that declared I/O
  profile only; it is not a global library-test requirement or a portable
  real-time guarantee. Retain full wall, exact COMMIT wall and whole-gate CPU
  observations even when the ordinary regression passes.
- Keep SQL durability, the authoritative v1 path and atomic source-set CAS
  unchanged. A slow COMMIT still delays real admission: subtracting its interval
  for an algorithmic regression does not repair that latency or qualify the
  pinned profile.
- Controlled baseline, filesystem-synchronization and CPU-pressure experiments
  must use the same fixture and volume, retain their actual outcomes and state
  their changed conditions. Such comparisons can distinguish new observations;
  they cannot retrospectively establish the unique cause of the historical
  3.141-second outlier or relabel any retained failed run.

The amendment is implemented in the current Node candidate. Twelve valid
counterbalanced cost matrices, each covering 500, 1,000 and 8,192 sources on the
same verified fixture volume, preserve the work bounds in all 36 cases. With
four workers and paced 4 KiB writes at intervals of at least 100 microseconds,
all six matrices meet the pinned full-wall guard: the no-owned-load baseline
maximum is 14.0595 ms, the CPU-control maximum is 15.276917 ms, and the two
filesystem-synchronization maxima are 446.586 ms and 212.271791 ms. The initial
unpaced 64 KiB/four-worker collection reached each writer's configured 2 GiB byte
budget without an I/O error. It is retained as incomplete, not counted among
those valid matrices or described as disk exhaustion.

A separate eight-worker sensitivity cohort preserves the work bounds but refuses
the full-wall qualification in one of its six matrices. Its filesystem-sync
maxima are 559.688125 ms and 661.97975 ms, its CPU-control maximum is 22.469917 ms,
and its pre-load baseline maximum is 13.381042 ms. The post-load baseline with
no owned writer active reaches **1.040366792 seconds** for 1,000 sources at
request 14. Its exact COMMIT interval is 1.039272917 seconds with 0.541166 ms
thread CPU; the complete application hold uses 1.633292 ms CPU. COMMIT begins
1.088387 seconds after the last preceding owned writer ends. Active owned
writers therefore do not uniquely explain this observed tail; carryover and
uncontrolled host conditions remain undistinguished. No kernel or filesystem
cause is assigned, nor are the historical 3.141/2.135/2.074-second tails explained.

The balance is **11 of 12 full-wall matrices passing, one qualification refusal**,
despite the refusing Rust cost process exiting zero and all deterministic work
bounds passing. The pinned I/O profile is not fully qualified. The audit and retained
cohort inventory are owned by
`node:docs/audits/F01-F05-OWNER-WORK-AND-REPLAY-2026-10-20.md` and
`node:docs/evidence/local-accountability/2026-10-20-owner-work-io/README.md`.
The final ordinary frozen-image library run is not green: **2,430 passed, two
failed and 64 ignored in 747.64 seconds**, with process exit 101. All F-01–F-05
Rust tests pass. The two failures are native Sensorium cases: retained helper execution
observes zero frames instead of two, and a readiness deadline expires before
revocation. Their unique causes remain unassigned. The relevant Sensorium and
supervisor source blobs are unchanged by this slice; that does not prove the
failures predate it. This ordinary run is not a clean pinned OS-profile
qualification. Its separately evaluated F-02 trace also refuses full-wall
qualification despite the passing Rust owner-work test: full-hold maxima for
500/1,000/8,192 sources are 0.115421875/2.030558125/4.253287458 seconds. The
corresponding non-COMMIT wall maxima are 18.732041/329.495959/166.931084 ms,
and whole-hold CPU maxima are 3.022167/5.802541/15.319 ms. The latter guards
pass; the 1,000- and 8,192-source full-wall observations refuse. This ordinary
run under uncontrolled host conditions is not another paired I/O matrix and
must not be pooled with the twelve above. Raw snapshots remain retained and
the unique causes are unassigned.

The separate 2026-10-20 durable-sync follow-up corrects an experimental coverage
gap, not the owner-work contract. Installed Rust 1.98 Apple sources use
`fcntl(F_FULLFSYNC)` for both file sync methods; the preceding Python arm used
`os.fsync`. A new explicit, no-fallback full-sync arm keeps the same four-worker,
4 KiB, 2 GiB/180-second limits. Twelve further counterbalanced cost matrices
retain unchanged WAL/FULL, `fullfsync=0`, CAS and work bounds. Both full-sync
matrices refuse the unchanged one-second qualifier: the 8,192-source maxima are
4.108046291 and 5.148815791 seconds. The ordinary-fsync maximum is 452.494125 ms;
all baseline/CPU matrices pass. This establishes a new controlled long-tail
counterexample, not the unique cause of historical tails or a Sensorium OS wait.
The current audit, exact pins and private retained observations are owned by
`node:docs/audits/DURABLE-SYNC-AND-HELPER-CAPTURE-2026-10-20.md`.

P051-006 stays `todo`; lifecycle F-04/F-05 maintenance, operator
authorization, shadow parity and every D7 component remain open or false as
already recorded.

### Systemic-Repair Slice Acceptance

P051-014 qualifies a new local test-subject profile using the existing
local-accountability runner/report/qualifier ownership below. Freeze the scope
before execution; do not relabel historical review-v2 evidence. Exercise actual
commands, service persistence, host enforcement, participant inspection and S039
delivery, not injected final states. Required cases include:

- aggregate prevalence alone cannot alter a participant's restriction; repeated
  reports do not manufacture independent findings;
- a protective action proceeds while systemic repair remains pending; a missed
  repair deadline does not renew the protective effect;
- absent mandate, conflicted/unavailable owner or missing escalation destination
  produces an explicit refusal/blockage, not self-authorization;
- plan acceptance, execution evidence and outcome review remain distinct; no
  receipt means no confirmed external effect;
- safe-return correction removes only named effects while preserving unrelated
  case/operator sources and missing entry authority;
- restart, duplicate commands, delayed receipts and unavailable dependencies
  preserve ownership, deadlines, protected access and truthful pending states;
- legacy cases remain readable without invented review outcomes; unauthorized
  inspection cannot reveal private cross-case evidence;
- rising report counts, non-returners and absent follow-up cannot manufacture an
  effectiveness verdict.

The first profile may qualify manual review with explicit overdue inspection.
Scheduled reviews require P051-013's additional source-bound runtime evidence;
do not claim them from the manual profile. Keep real-participant sanctions,
independent appeal readiness and federation outside this slice. Mechanism
acceptance does not establish that a social intervention actually reduces harm.

When the tested baseline includes N/B/D, P051-014 must additionally retain repair
integration regressions for normalized persistence, revisioned effect lifecycle
and restore/compaction of unfinished repair obligations. An earlier bounded
profile must state which of these remain unimplemented; later qualification must
use fresh evidence, not promote the earlier report to the expanded scope.

## Cross-Component Acceptance: Local Accountability

P051 owns the semantic acceptance scenario and aggregate closure, not a new
protocol. Node homes exist for the bounded local profile below; the wider
P051-008 matrix remains open:

- `node:tools/acceptance/local-accountability/README.md` and its runner for
  reproducible procedures, linked from the acceptance index;
- `node:docs/evidence/local-accountability/` for revision-bound results, linked
  from the evidence index;
- a short `node:docs/integration/` guide only if the implemented flow needs one,
  linked from its index and owning service README, not another tracker.

First prove one host with separately authorized participant roles and deterministic
fixtures, not an LLM or physical multi-host dependency. Seed review-pool eligibility
explicitly and exercise the selected selection policy; report that seeded identities
prove separation of authority, not real-world human independence. Add a two-host
Artifact Delivery correction profile only after local closure. Corpus/Room-assisted
review is optional and must not become necessary to file an appeal.

| Case | Required retained evidence |
| --- | --- |
| Signal, review, decision, notice, appeal, correction | Each transition names actor, mandate, policy, target and next owner; decision and observed enforcement are separate receipts. |
| Two independent restrictions, appeal of one | Corrected case disappears from the current effect; unrelated case and newcomer defaults remain. Duplicate or reordered correction cannot resurrect it. |
| Hard hold and soft penalty expire during outage | Current checks stop both expired effects; reconciliation after restart records the transition without renewal or fabricated consent. |
| Scheduler unavailable, then resumed | Persisted review/appeal/effect deadlines remain distinct. With no access or other trigger, no proactive notice is claimed; read-only inspection exposes overdue state without mutation. Admission enforces validity; resumed reconciliation is idempotent and does not renew effects. |
| Legacy restrictions at adapter activation | Pinned record/tombstone inventory, explicit legacy sources, all-writer fencing and same-time effective-value equivalence for valid sources; malformed/ambiguous inputs retain evidence and typed refusal, not a legacy fail-open result. Restart cannot lose a source or enable premature correction. |
| Malformed expiry in recovered restriction data | Recovery/admission exposes a typed validity failure; affected privileged admission is refused, not silently unblocked. Protected inspection/appeal remains usable; corruption is not a new misconduct finding. |
| Crash or middleware detachment between decision, effect and notification | Real channel-hosted service replay/reattachment converges to the same projection; retries revalidate authority and do not duplicate effects; pending work remains inspectable without fallback to operator authority. |
| Owner revoked or leaves with an open case | Stale approval/action is refused; accepted handoff preserves the original authors and deadlines, or exposes an unassigned blockage. |
| No independent pool or insufficient appeal quorum | `AppealBlocked` preserves prior findings as history; effects follow the explicit stay/expiry policy. Council remits/arranges independent review or records continued blockage, never automatic exoneration, guilt or renewal. |
| Optional mediation refused | Direct formal appeal remains available; refusal is not guilt and mediation is not mandatory. |
| Host operator or case owner is a party | Self-adjudication and controlled alternate identities are refused; an independently authorized recipient accepts durable handoff, or the case exposes blockage and escalation. Existing deadlines and effect policy are preserved. |
| Restricted participant with Room removal and quiet notifications | Direct authorized case inspection and bounded appeal remain usable; no cross-recipient evidence disclosure. |
| Correction crosses hosts | Recipient authenticates domain authority and target, records application or refusal, and exposes delivery/retention gaps; transport acknowledgement alone does not close the case. |

The cross-host row belongs to P051-009; the other rows form the P051-008 local gate.
The local profile must exercise actual case, enforcement and notification adapters,
not merely unit reducers or manually imported synthetic final states. Reports name
real/substituted boundaries, repository revisions, commands, failures and remaining
limits. Passing it demonstrates a correction mechanism, not fairness of every
community policy or measured reduction of the Ringelmann effect. Denial fixtures
must retain M11's reason, review/expiry and appeal path, without claiming the wider
reputation-validation programme has passed.

The bounded local slice freezes `node:docs/contracts/local-accountability-report.v1.schema.json`
and its qualifier before the runner. The remaining P051-008 matrix must likewise
freeze a new explicit profile before extending runtime qualification. Reuse the scope and source-retention patterns in
`node:tools/acceptance/story-013-qmail-task-pack/README.md` and `retain_report.py`,
not their qmail-specific profile, run identifiers or assertions. This is an
acceptance artifact, not another federation protocol. At minimum:

- reports declare `profile/id`, `evidence/class`, `qualification/scope` and
  `qualification/exclusions`; CLI arguments check these claims, not promote them;
- each required case binds observed owner receipts, refusals and pending outcomes,
  rather than only asserting success booleans;
- pin the tested Node commit/tree, scenario/policy/fixture digests and qualifier
  revision; retain exact source and original report bytes/digest immutably;
- requalification preserves original execution scope: old, unit-only or local
  evidence cannot become a fresh or cross-host runtime run;
- redacted exports retain verifiable bindings for their declared scope, or state
  which qualification they cannot preserve. Do not expose private evidence merely
  to obtain a public passing report.

Qualifier fixtures must reject missing/duplicate cases, substituted bindings,
scope mismatches, mismatched source pins and historical-scope promotion. Its job
is to verify the declared evidence contract, not automate the social truth of a
judgment. Reuse existing atomic report persistence; extract genuinely shared
retention helpers only where needed rather than cloning Story 013's runner.

### Additional Alpha acceptance for private execution

Run the [joint procedure vectors](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) under P051-021.
Include a mixed U1 request, an expired X1 route with a live appeal,
substitute service, veto reuse across partial and full redraws,
the exclusive I2 deadline, correction without rerouting,
a correction after erasure and combined public releases.

- **P112 N02/N07.** Inspect eligibility, routing and standing verification.
  Eligibility sees the affected participant, operation, scope and term,
  with no nym or act supplied. Combine this view with public status
  releases under N17 to check what the office can infer. Routing sees
  only the envelope and one-use address.
  Lose the device before delivery. Recover from the private refusal
  without exposing an appeal to eligibility. Reject a reference alone,
  replay and proof substitution between two local cases.
- **P112 N07/N08 and P113 AP13.** After operational erasure, keep the act
  and report-specific remedy fixed. Vary only the private history to
  reach one, two or three eligible findings. Require identical merits
  and reporter views, including notices and retries. Verify the effects
  privately at the second node. Refuse linkage queries, mixed roles and
  identity release. With no remedy, verify neutral closure without
  `applied`. Inspect the stored projection and test its cutoff.
- **P113 AP06/AP13.** Hold one owner's local history and the total
  series size fixed. Include zero, one or two of that owner's findings,
  filling the series from other owners. Require identical views and
  no callbacks to any owner. Exclude an earlier adjudicator even after
  counting ends, key rotation, retry and reserve substitution. Withhold
  quarantine on incomplete sets, proof expiry, loss of the last eligible
  reviewer or correction of a prerequisite. Run the [AP06 comparisons](113-federation-accountability-policies-and-delegated-sanction-authority.md#draw-views)
  against public panel records and substituted position masks. With
  N13 confirm a day-29 act on day 33 under the [critical schedule](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule)
  and verify erasure on day 37. Run [AP04](113-federation-accountability-policies-and-delegated-sanction-authority.md#route-vectors)
  with ordinary urgency on either assessment. Require a warning
  committed before A for I2. Check both sides of A and equality.
  No I3 referral. A failed critical referral cannot trigger I2
  for that finding. Exercise [fresh findings](113-federation-accountability-policies-and-delegated-sanction-authority.md#episode-vectors)
  with [recovery after a zero count](113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-order)
  and the [sparse-topic checks](112-nymosium.md#time-inference).
- **P113 AP07/AP08.** Apply [J's view limits](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#redress)
  even with consent. Exercise transfer and refusal after lookup expiry.
  Run the [late corrections](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
  with and without a valid private decision proof. No replay or
  recheck may recreate an erased projection entry.
- **P112 N12/N14.** Appeal through a replacement key during issuer
  outage. Correct one finding, read back dependent withdrawals and
  preserve other limits. Check access to reasons after correction and
  verify the appellant's private readback. A correction confined to
  another case leaves the reporter's view unchanged.
- **P113 AP14.** Report an abusive request by an official. Verify
  independent handling and an auditable outcome. Check logs, receipts
  and successive statistics for links across cases and recovery of
  suppressed counts. Simulate an external demand and record a compelled
  release separately. Defer notice while prohibited and deliver it
  when the bar lifts.
- **P113 AP15.** Block disclosure during an objection. Check notice,
  an independent hearing after key loss and emergency deadlines.
  Use synthetic decision vectors only. Release no identifying data
  in Alpha.

## Trade-offs and Failure Modes

- Composition avoids parallel stores, transports and UI engines, but source-aware
  correction is still new domain work; existing timestamps and `reason/ref` do
  not supply it automatically.
- Pinned case policy supports audit; fresh authority/expiry checks prevent replay
  from granting expired power. Preserve both contexts rather than choosing one.
- Independent review costs time and available people. Bounded holds and explicit
  unresolved outcomes are safer than relaxing independence to force completion.
- Multiple identities or models can share one controller. Unknown independence is
  not plural support; scoped evidence must not become an ambient surveillance graph.
- Provisional actions can cause irreversible external harm. State the remaining
  repair obligation even after the current restriction has been removed.

## Suggested Future Artifact Families

This proposal now freezes the first small membership and surface-policy artifact
family. These are the immediate contracts:

- `membership-invitation.v1`
- `membership-sponsorship.v1`
- `membership-acceptance.v1`
- `participant-entry-profile.v1`
- `participant-effective-limits.v1`
- `surface-access-policy.v1`

The broader public adjudication and reputation family remains future work:

- `object-review-case.v1`
- `object-flag-event.v1`
- `review-round.v1`
- `review-vote.v1`
- `reputation-event.v1` or a specialization of `reputation-signal.v1`
- `reputation-mediation-request.v1`
- `reputation-mediation-outcome.v1`
- `reputation-appeal-request.v1`
- `reputation-appeal-decision.v1`
- `collusion-signal.v1`

The preferred shape is append-only facts plus read models, not mutable
"membership status" rows as the primary source of truth.

## Resolved Design Decisions

- Sponsor liability is direct and one-hop by default; further propagation is
  reserved for proven sponsor-ring behavior.
- Contact attestation unlocks contactability and anti-spam affordances only; it
  is not legal identity and not public-trust eligibility.
- Open self-enrollment is allowed only as low-trust entry with tighter limits
  and slower access to high-impact surfaces.
- Newcomer limits are entry policy. `participant-capability-limits.v1` remains
  sanction or restriction policy.
- `surface-access-policy.v1` is the policy-axis source of truth.
  `participant-entry-profile.v1` and `participant-effective-limits.v1` are
  computed read models.
- Sponsorship uses templates and ordinal liability classes instead of numeric
  pseudo-precision.
- Public-object state uses lifecycle, judgment qualifier, and withdrawal-reverts
  axes instead of one compound enum.
- The first anti-collusion baselines are sponsorship velocity, co-flagging
  coherence, and closed-loop receipt detection.
- Political, ideological, religious, and campaign content is allowed on
  explicit opt-in surfaces; non-consensual high fan-out persuasion is the abuse
  class.
- Marketplace reputation must be evidence-backed through settled interactions,
  not self-dealing or closed-loop boosting.

## Open Questions

1. What minimal diversity constraints should be required before artifact-level
   sentiment becomes author-level reputation?
2. Which implementation and audit profile should realize the remaining random
   selection mechanism? `DIA-PANEL-SEL-001` already fixes in-scope eligibility,
   recusal, uniform drawing, veto and escalation; its VRF/entropy construction
   remains a hypothesis, not a reason to redesign those settled safeguards.
3. Which contamination heuristics should remain only heuristic signals, and
   which are strong enough to trigger procedural rollback by default?
4. Which parts of membership bootstrap belong to the local node wizard, and
   which should remain explicit social actions performed outside the node?
5. Which bootstrap and dispute artifacts should be portable across communities,
   and which must remain local to the group's policy surface?
6. Which first community policy supplies a sufficiently independent appeal pool
   and an escalation destination when the local operator is a party? Until selected,
   fixtures may demonstrate the contract but cannot certify live social readiness.
   The prohibition on self-adjudication is settled; only the independent recipient
   and operational availability of that path remain open.


## Local implementation checkpoint: 2026-10-10

The bounded implementation decision is **local case → restriction → targeted
correction**, for explicitly admitted test subjects on one host. P051 owns
procedure and responsibility; P018/S040 own source composition and enforcement.
The frozen contracts and Node ownership are recorded in
`node:docs/development/LOCAL-ACCOUNTABILITY-CONTRACT.md`.

`responsibility-core` is pure. `responsibility-service` persists append-only
SQLite facts, rebuildable projections and atomic effect/notice outboxes through
S019/P080 `channel_json`. The host independently verifies signed command,
actor, mandate, policy, object and case revision, mirrors accepted procedural
facts and applies exact P018 sources under the shared writer gate. Transport
registration does not create a mandate. Review, appeal and effect validity are
separate axes; an appeal or `AppealBlocked` leaves the original effect expiry
unchanged. Acknowledgment names the exact reasons and opens at least 14 days;
without acknowledgment filing remains open, including before notification.

P018-12 settles compatibility: `participant-capability-limits.v1` remains
operator input. New `participant-restriction-source.v1` facts preserve each
case/decision/effect's operation scope and validity; hard blocks compose by
union and soft factors by minimum. v1 export refuses lossy composition, and
participant-wide DELETE refuses active or unresolved case sources. A pinned
legacy baseline preserves operator records, tombstones and unknown authorship;
malformed validity is retained and refuses affected privileged operations.

ParticipantSession UI, direct signed APIs and registered S039 actions all call
the same service. Inspection, exact reasons acknowledgment and appeal remain
available without a Room or notification. Private evidence uses a separate
sealed host table and case-bound references. Bounded history, command, source,
evidence and outbox budgets reserve work for participant rights and correction.

The retained Node runtime evidence at
`node:docs/evidence/local-accountability/2026-10-10-qualified-local/` uses the frozen `local-accountability.test-subjects.v1` report and qualifier,
with original tested source, policy, fixtures, receipts, refusals and pending
outcomes. Review corrected the reporting claim to 18 runtime cases and two
conformance bindings; the original bytes remain historical and do not qualify
the corrected implementation. P051-002/003/005 are now done for
`local-accountability.test-subjects.review-v2` after fresh source-bound gates:
18 runtime cases plus two conformance bindings, 713 checks across 15 suites and
27 qualifier tests (one positive and 26 negative). Current original report and
qualification are
`node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json`
and `qualification.json`, with report digest
`sha256:4c16aa570954c29bb2cb1c45317f837c9dad563e9d8b2871ad2dbaea96d91b72`.
Findings and unqualified attempts remain in the parent review record.
The scope is not the complete acceptance matrix below. Case effects remain disabled by default. Declared
controller groups and explicit fixture mandates prove local contract behavior;
they do not establish an independent social institution or authorize sanctions
against real participants. Proposal status and normative adoption are unchanged. The local selector takes
the first eligible independently declared actor; full DIA-PANEL-SEL-001 selection,
appeal merits dispositions and procedural deadline escalation are unmodeled
P051-006/007 work, not implied by the minimal contract.

## Implementation Direction

The earlier bootstrap-first sequence remains useful for onboarding, but the pure
policy kernel and restriction runtime now let the correction work proceed without
waiting for a complete wizard, reputation engine or anti-collusion service.

### M4/M5/V3/Q contract checkpoint — 2026-10-23

Node CP0 reserves six maintenance capability names and adds draft grant, closed-run
plan, retention-hold and v2 report/binding contracts. P066 owns future grants;
S029 projects ledger-owned work. A separate fifty-case Q profile includes v1
end-to-end availability and a ten-second full-wall gate, with unchanged CPU/work
limits. No measured passage, active operator route, authority, S039 delivery or
shadow runtime is claimed. v1 remains authoritative and all D7 components stay
false. Historical acceptance and tracker scopes below remain unchanged. See
node:docs/development/RESPONSIBILITY-MAINTENANCE-SHADOW-EXECUTION-2026-10-23.md.

M4a owner checkpoint (2026-10-23): Node now verifies typed local operator
authority against P066 grants, exact plans and scoped revocation epochs, and
refuses Agent maintenance grants/dispatch. Recoverable consent reservation is
not work acceptance or execution. Ports remain inactive until M4b; this changes
no tracker closure, v1 enforcement, D7 or runtime qualification. See
node:docs/audits/RESPONSIBILITY-MAINTENANCE-M4A-2026-10-23.md.

### Implementation Tracker

Statuses: `todo`, `partial`, `done`, `deferred`. `done` requires the named evidence
and matching Node ledger scope; contract maturity, hard-MVP inclusion and runtime
qualification remain separate. This review does not promote P051 to accepted or
expand the current release scope. Implementation tasks must update the Node ledger,
regenerate its view and reconcile `docs/MVP.md` when its covered scope changes.

`Depends on` lists necessary task gates. The recommended A–D sequence and early
N/B/D contract alignment are defined in
[Necessary Dependencies Versus Lower-Rework Sequencing](#necessary-dependencies-versus-lower-rework-sequencing);
they are not additional blanket completion prerequisites for P051-010–014.

| ID | Work / owner | Status | Depends on | Completion gate |
| --- | --- | --- | --- | --- |
| P051-001 | Membership policy baseline / membership-policy-core | partial | Existing frozen family | The pure kernel now has a separate host-admitted procurement consumer. Six source-bound runtime cases qualify local candidacy/admission/revocation/expiry and own-entry UI; signed Agora carrier import remains a fixture, not publication/subscription proof. Monetary caps and the complete operation matrix remain open. Evidence: node:docs/evidence/local-accountability/2026-10-14-admitted-entry/passage-4/report.json. Do not duplicate the kernel or promote this subset to complete entry-policy qualification. |
| P051-002 | First case/policy contract and ownership / Rust domain core boundary | done | Existing P051/S040 contracts | review-v2 freezes the scoped case/policy/mandate/command/effect contracts, three deadline axes, exact acknowledgment with 14-day floor, controller independence, retryable AppealBlocked and recipient-bound correction. New authority is domain-only; historical proof has separate host-bound narrowing/receipt transport. Canonical schemas, mirrors, Gate, negative fixtures and split P072 operations pass. Local first-eligible selection, absent merits dispositions and procedural escalation are explicitly bounded P051-006/007 work. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json. |
| P051-003 | Rust case core and durable middleware-hosted service / case domain | done | 002 | Pure responsibility-core and channel_json service with append-only SQLite facts, rebuildable projections, accepted handoff and atomic transition/intents. Ordered outboxes retain accepted narrowing through revocation, prepared evidence is preflighted and typed mirror desync fences later work without claiming success; reasons/listing survive, blocked mutations are explicit. Historical replay/transport and bound receipts have named regressions. Actual outage/restart is qualified; automatic cross-store desync repair/portable backup remain unqualified. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/passage-3/host-tests.json and report.json. |
| P051-004 | Targeted restriction and entry-policy integration / host-owned P018-S040 adapter | partial | 001, 003, P018-12, P018-13 | Targeted P018 host application/correction and independent expiry are implemented and locally qualified. A separately qualified admitted procurement subset now consumes the pure evaluator, composing with independent P018 sources. Full entry-policy admission, Agora publication/subscription and operation/value mappings still require P051-001. Evidence: node:docs/evidence/local-accountability/2026-10-14-admitted-entry/passage-4/report.json. No complete P051-004 claim. |
| P051-005 | Participant notice, case inspection and appeal actions / case service consuming P057-S039 | done | 003 | S039 recipient-bound subject/appeal/handoff notices, direct reasons/acknowledgment/appeal and ParticipantSession UI use the same service. Actual default host signer emits verified domain proofs; UI preserves owner refusal/unavailable status and only bound withdrawal receipts show retracted. A/B/C UI list and exact second-policy reasons remain available with profile disabled, subject removed and policy revoked. CSRF, stale actions, independent acknowledgment/handling, sealed evidence and protected reserves pass; no notification or Room prerequisite. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json. |
| P051-006 | Independent appeal and repair / case domain | todo | 003, 004, 005, 015 | Policy-bound pool with recusal/randomness evidence and applicable DIA-PANEL-SEL-001 safeguards; no self-review or reuse of original decision makers. Exercise AppealBlocked, explicit effect-stay policy and Council exits without a merits verdict from missing quorum; source-addressed correction survives restart. Agent/Corpus advice cannot decide sanctions. After the 2026-10-14 checkpoint-B correction, the Node checkpoint has twenty-three procedure tests (also on Rust 1.88), three signed-input tests, a complete public draw golden and an independent framing/PRNG reference for the explicitly experimental `local-panel.tai-fixtures.v1` profile; current normative PL requires ELL2. Panel size (3, 5 or 7), reserves, pool and contributor minima, the proposal limit and phase windows are admitted policy, not the fixed default 3+2. A rejected proposal never implies `Uphold`, each party has one veto for the whole selection with reserves covering every party, and seat capacity is checked before the draw. §10.3 partial redraw is absent, so recusal or inactivity can still block the appeal with a typed supplemental-draw reason. Drawing only among revealing nodes is a recorded profile deviation from §4.4.1. DIA-PANEL-SEL-001 §4.1/§4.3 now define nonce and `reveals` encoding in PL and EN. Eleven canonical draft panel/input/lifecycle contracts and historical COI mirrors have structural Gate coverage. Six case-journal and four host-input conformance tests cover atomic facts, original bytes, independent admission, replay and corruption under the existing storage/write owners. Draft lifecycle V0/V1 adds four set/request/receipt/readiness contracts, required-stay unavailability preserving accepted appeal time, host owner refusals before any write and all-false readiness tied to the current host incarnation. Unavailable-stay UI and procedure-only dispositions have owner/rendering conformance; see node:docs/audits/RESPONSIBILITY-LIFECYCLE-V0-V1-REVIEW-2026-10-14.md. V2 adds inactive version-3 migration preparation: pinned raw history/sequence/digest and incarnation, resumable copy/verify checkpoints, terminal tombstones, typed quarantine and projection rebuild. V1 sources/readers/writers/CAS/receipts remain authoritative and every D7 readiness component remains false. The storage-owner tests are conformance, not runtime suspension qualification; see node:docs/audits/RESPONSIBILITY-LIFECYCLE-V2-REVIEW-2026-10-14.md. The subsequent V2 review withdrew the absence-of-P1/P2 claim: F01 canonical numeric comparison and F06 transaction-local pin/checkpoint replies are corrected; the draft quarantine retains typed scope, stable address, original diagnostic and typed tombstones. Failed deserialization never uses raw operations to narrow. The historical V2 proposal required equality outside two adopted fail-closed identity classes (invalid-subject, source-key-mismatch), per-address reporting and qualified alerts. The accepted 2026-10-29 fresh-dataset decision supersedes that future migration gate; old prepared generations and their evidence remain detached history. The 2026-10-30 V4-prep 65-case isolated software qualification closes preparation only, with v1 authoritative and all D7 fields false (node:docs/evidence/local-accountability/2026-10-30-v4-prep/README.md). F02 admission-gate cost is addressed by the internal WAL worker, rolling roots and bounded CAS commits, with local 500/1000/8192-source conformance/performance evidence only (node:docs/audits/RESPONSIBILITY-LIFECYCLE-F02-2026-10-19.md). M2 adds internal F04 foreign-incarnation history/current-pinning conformance (node:docs/audits/RESPONSIBILITY-MAINTENANCE-M2-2026-10-20.md); M3 adds internal F05 abandonment/archival capacity recovery; M4, CP-R and M5 add disabled-by-default operator ownership, retention holds and alerts. The final Q passage now qualifies the separate named local fixture maintenance/shadow matrix (node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md). Authoritative composition, writers, cutover and suspension runtime qualification remain V4/V4s/V5 work. Panel procedure remains conformance only: the journal and host input lane are internal, while endpoint/channel integration, supplementary orchestration, sealed VRF custody, protected panel UI, lifecycle application and runtime qualification remain open, so this row is not closed. |
| P051-007 | Bounded deadlines, ownership and contamination inputs / domain jobs | todo | 003 | Persist separate review/appeal/effect deadlines; shared S020 Scheduler launches bounded case-service actions through existing dispatch, not a private timer loop; use S029 for deferred individual operations where needed. Host admission enforces current validity. Prove outage with no proactive-notice claim, read-only overdue inspection and idempotent resumed reconciliation. Unavailable owner, dropped notice or failed job never extend a hold or imply guilt. Sweep signals enter review, not direct sanctions. |
| P051-008 | Local-accountability acceptance / cross-component harness | partial | 004, 005, 006, 007, P018-14 | Node-local v2 report/qualifier qualifies exactly P051-002/003/005 and P018-12/13/14: 18 runtime cases plus two conformance bindings, 713 checks/15 suites and 27 qualifier tests (one positive, 26 negative), source/binary-bound original bytes. Historical v1 and failed review attempts remain immutable. Full acceptance including P051-001/006/007 is open; no historical scope promotion. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/passage-3/qualification.json. |
| P051-009 | Remote correction acceptance / case Artifact Delivery acceptor | deferred | 008 | Two-host authenticated decision/correction delivery, local admission, duplicate/reorder/restart and unreachable-recipient evidence; bounded P081 causal/replication primitives only where needed, no global sanction propagation. |
| P051-010 | Protection, reintegration and systemic-repair contracts / case domain | todo | 002 | Early M0 owner/interface alignment is recorded in S040 040-safe-maintenance-contracts.md (2026-10-20); full contracts remain open. Map section 27's norms to existing contracts and missing behavior; freeze separate claims, transition/authority table, applicability/deferral and legacy semantics. Record the N/B/D alignment decisions before their interface freeze, then refresh against the selected implementation baseline; this early pass alone does not complete 010. Pin schema/versioning, signature/replay compatibility, canonical schemas, mirrors and Schema Gate negative fixtures. No aggregate-to-individual authority, fixed prevalence threshold or closed repair repertoire. |
| P051-011 | Durable structured review and repair / responsibility-core and responsibility-service | todo | 010, 003, P018-13 | Implement the bounded local lifecycle using current signed commands, accepted ownership/handoff, S028 facts and outboxes. Preserve independent protection, return review and systemic repair; reuse exact host receipts and source-targeted narrowing. Outcome read model distinguishes reports/findings, duplicates, non-returners and unknown follow-up. Prove refusal, restart/idempotency, legacy replay and unrelated-source preservation; do not implement a second enforcement or workflow engine. |
| P051-012 | Repair inspection and participant actions / existing API, UI and S039 | todo | 011, 005 | Existing signed API and ParticipantSession UI expose authorized plan/acceptance/execution/outcome actions, return conditions and manual review with explicit overdue/blocked status. Notices remain minimal and recipient-bound; queueing is not acceptance. Verify mandate/COI checks, stale actions, protected access and cross-case privacy. No new UI-owned state machine. |
| P051-013 | Scheduled repair outcome reviews / existing domain jobs and S020 | todo | 007, 011, 012 | Extend the shared scheduler-owned bounded jobs, not a private timer. Freshly check action authority and separate repair review from effect expiry. Retain runtime evidence for due review, scheduler/service outage, manual fallback and idempotent resumption; overdue work cannot renew restrictions or infer guilt. A manual-only acceptance report cannot satisfy this gate. |
| P051-014 | Systemic-repair local acceptance / existing local-accountability harness | todo | 011, 012, P018-14 | Freeze a new explicit report/qualifier profile and run every Systemic-Repair Slice Acceptance case through real service, host, inspection and notice paths, including restart. Bind sources, policy, fixtures and receipts; reject incomplete/substituted evidence and historical-scope promotion. Include N/B/D repair integration regressions when present in the tested baseline; otherwise declare exclusions and required later requalification. Manual review is the first bounded scope; scheduled claims additionally require 013 evidence. No real-subject, federation or social-effectiveness qualification. |
| P051-015 | Host-state normalization / S028 and existing Responsibility-P018 owners | partial | 003, P018-13 | Normalize projections and shared immutable authority material before panel facts. Preserve exact signed facts, source CAS, receipts and pending work; replay-gate resumable migration. Prove changed-record writes and subject/operation admission costs with a new N runtime report. Three runtime cases and two conformance bindings qualify N passage 4: node:docs/evidence/local-accountability/2026-10-14-normalization/passage-4/report.json. The original N report predates the internal panel-input lane and V2 inactive lifecycle preparation, which require separate qualification; V2 only adds storage-owner conformance with unchanged v1 enforcement (node:docs/audits/RESPONSIBILITY-LIFECYCLE-V2-REVIEW-2026-10-14.md); the A report predates N and cannot close this gate. The separate fifty-case maintenance/shadow Q passage qualifies inactive lifecycle preparation, maintenance and observational comparison only (node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md); no authoritative v2 cutover or complete normalization/recovery claim follows. Early 010 alignment confers no mandate and does not implement repair. |
| P051-016 | Local maintenance, restore and retention / host and case-store owners | partial | 015, 003, 007 | The separate final Q passage qualifies local operator maintenance, source-generation and closed metadata archival/retention, reserved capacity recovery, notices and observational shadow only: node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md. Quiescent encrypted full backup, fresh-directory restore with new incarnation, exact-byte reconciliation of authoritative stores and complete case retention preserving live appeals, pending outboxes, unfinished reviews and terminal fences remain open. Synthetic incarnation inputs do not qualify restore; local point-in-time custody is not replica/backup protection. v1 is authoritative, D7 remains false and rollout is disabled by default. No distributed clone fencing or real-subject qualification. |

2026-10-20 (`P051-006`, F-02 follow-up): the
[ordinary-regression/pinned-qualification contract](#f-02-ordinary-regression-and-pinned-latency-qualification)
is implemented with 36 bounded-work cases. One of twelve valid cost matrices
refuses the pinned full-wall qualification. The ordinary frozen-image library
ends with 2,430 passed, two native Sensorium failures of unassigned cause and 64
ignored; the F-01–F-05 Rust tests pass, but its separate latency qualifier also
refuses. This does not change this tracker's statuses,
lifecycle authority or D7 readiness.

The detailed enforcement work belongs to P018-12 through P018-14, linked from S040;
P051 owns integration and social semantics. P057 and P081 are dependencies, not
duplicate backlog owners: add tasks there only if implementation exposes a missing
generic notification or causal primitive. Their existing completion claims do not
cover this new consumer. Broader onboarding, sponsor-ring detection and public
reputation projections remain separate follow-ups, not hidden acceptance prerequisites.

P051-010–014 are additive scope, not a reopening of P051-002/003/005 or P018-12–14.
The manual local slice can proceed without completing the whole entry-policy,
independent-appeal or scheduler backlog. Its dependency on existing enforcement
does not qualify missing entry-policy integration. P051-013 separately owns
proactive review scheduling; P051-014 does not close the broader P051-008 matrix.
Update the Node ledger and affected generated views during implementation, with
explicit evidence scope; this proposal-only change is not an implementation claim.

### Assessment-Round Continuation

This additive continuation does not reopen qualified case, panel-draw or
maintenance baselines and is not a prerequisite for their existing A–N–B–C–D
sequence. Panel selection entropy commitments and sealed review judgments are
different contracts.

| ID | Task | Status | Dependencies | Completion gate |
|---|---|---|---|---|
| P051-017 | Freeze the enumerated blind-review profile | todo | P026-005 round contract; P051-002/006 interfaces | Bind current case/panel authority, payload/signing domain, eligibility revision, COI/recusal, deadlines, typed outcomes and evidence disclosure to the common barrier. Specify private body/salt retention, admission receipts and AppealBlocked/fork recovery. Preserve normative panel visibility, defense and appeal rights; do not redefine selection or substantive reputation. |
| P051-018 | Host and qualify sealed review judgments | todo | 017; P026-009; existing case/panel runtime | Reuse responsibility-core/service, signed commands, S028 facts and outboxes; qualify commitment admission/closure race, replay, recusal, missing/invalid reveal, equivocation, barrier conflict, unauthorized opener, protection exception and Agent/notice exposure. Feed a separate source-pinned profile into the local-accountability harness. No effect reaches S040 without existing mandate and D7; docs or panel-draw evidence alone cannot close this row. |

### Next Actions

1. Perform the short P051-010 alignment pass before N/B/D freeze their contracts.
   Record shared ownership, revisions, compatibility and regression obligations;
   do not count this pass as the completed repair contract or implementation.
2. Prefer A → N → B → C → D for the broader follow-up: complete admission and
   runtime consumption under P051-001/004, normalize host state before panels,
   implement the local P051-006 procedure and P051-007 deadlines, then qualify
   same-host recovery. Scope N/D work separately under the existing owners.
   Local fixtures are not live sanction readiness.
3. Refresh P051-010 against the resulting baseline, then implement and qualify
   P051-011/012/014 as a separate manual slice. Earlier insertion after A/N is
   allowed under the contract-alignment and explicit-exclusion conditions above;
   it is not the default lower-rework path.
4. Add repair-specific scheduled reviews under P051-013 only with their own
   evidence. Extend P051-008's broader matrix through separate explicit profiles;
   preserve historical reports and keep P051-009 deferred. Neither sequence nor
   reuse merges these acceptance scopes.


### M4b closed-run owner checkpoint — 2026-10-23

Node now implements disabled-by-default authenticated local maintenance API/CLI,
P066 exact-plan reviews and recoverable reservations, immutable domain runs,
S029 replay and bounded S020 execution. Actual owner/handler conformance covers
checkpoint recovery and sealed archive/compaction; it does not qualify process/UI
runtime. The first acknowledged host write uses storage v4. v1 remains authoritative
and every D7 field remains false. CP-R retention, M5 delivery and final Q remain
open; no wider tracker closure changes. See
node:docs/audits/RESPONSIBILITY-MAINTENANCE-M4B-2026-10-23.md.


### CP-R retention owner checkpoint — 2026-10-23

Node adds explicit residency/retrievability facts, finite shadow/child-receipt
counters and exact verified closed metadata retirement. Approved compact plans
include specific command tuples and their own closed control history; a narrowly
approved metadata-only escape handles unallocated work without a source baseline.
Draft schemas distinguish metadata archives from source-generation indexes.
Owner conformance preserves original bytes, v1 authority and closed D7. M5 alert
integration and Q runtime remain open; no wider tracker closure changes. See
node:docs/development/RESPONSIBILITY-MAINTENANCE-RETENTION-CONTRACT.md and
node:docs/audits/RESPONSIBILITY-MAINTENANCE-RETENTION-2026-10-23.md.

### M5 recipient-bound alert owner checkpoint — 2026-10-23

Node implements immutable bounded observations/intents, independent reserved control
facts, S020 delivery and the existing S039 operator inbox with actual signed binding
checks. General aliases, counts and SSE do not disclose these notices. Exact sealed
archive/locator readback permits closed metadata reclamation without acknowledgment;
metadata format 2 preserves historical hold projections. See
`node:docs/development/RESPONSIBILITY-MAINTENANCE-ALERTS-CONTRACT.md` and
`node:docs/audits/RESPONSIBILITY-MAINTENANCE-M5-2026-10-23.md`.
This is local owner conformance, not Q runtime or operator/release readiness.
v1 remains authoritative, all five D7 fields false and rollout disabled by default.
P051-010 and P051-016 retain their tracker `todo` status; P051-015 remains
`partial`. Independent social/federated scopes remain unqualified.

### V3b shadow owner checkpoint — 2026-10-23

Node's closed host bridge performs incremental exact-byte observational comparison
using the existing history/lane/prepared epoch guard and immutable audit. Warm
corruption invalidates it; sequence and incarnation jointly determine freshness.
The candidate measurement port includes actual P066 grants, holds and M5 rather
than promoting the earlier internal-only F02 results. See
`node:docs/audits/RESPONSIBILITY-SHADOW-V3B-2026-10-23.md`.
Owner conformance is not final Q. v1 remains authoritative, all D7 fields false,
rollout disabled by default and wider P051/P018/recovery/federation scopes open.


### Final local maintenance/shadow Q passage — 2026-10-23

The separately bound Q report passes fifty named cases: 30 runtime, ten
conformance, five performance, two controlled-clock, one ordinary-wall-clock
smoke and two fixture-bound inputs. It qualifies only the local fixture
M4/M5/V3 maintenance/shadow paths, not the complete P051-008 matrix. Actual
operator grants/plan reviews, closed runs, S020 continuation, S039 inbox access,
archival capacity recovery and observational parity use their existing owners.
The twelve fixed fsync/F_FULLFSYNC windows pass without observed contamination;
ordinary/protected v1 command availability has its own runtime observations.

Evidence: `node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md`.
The original report is bound to Node
`c876f63920ec8846d6ea805ee8a2790699d4518f` and Orbidocs
`1a04ff0c1b3590ac71cbca438d7f53123acac8b6`; SHA-256 is
`cfd5128627001f67f468af49531a333d0a33d76110a452113846887d1178b77e`.
The three retained earlier formal refusals remain unqualified, including the
foreign-build-contaminated runs. Historical reports and their evidence classes
are unchanged.

P051-016 becomes partial only for this maintenance/metadata-retention subset;
portable backup/restore and broader recovery remain open. P051-015 remains partial,
P051-010 stays todo, P051-006/007 and the full P051-008 remain incomplete, and
P051-009 stays deferred. P051-002/003/005 and P018-12/13/14 keep their historical
scopes. v1 remains authoritative, all five D7 components remain false and
maintenance stays disabled by default. Draft contract maturity, hard-MVP and
release readiness are unchanged. Synthetic suspension/incarnation and the
acceptance-feature ordinary-clock smoke qualify no suspension writer, restore,
independent social judgment or federation.


## Lifecycle v2 fresh-format preparation decision (2026-10-29)

Accepted V4-prep direction: Node prepares one production-compiled lifecycle owner
on an isolated SQLite file while active v1 remains authoritative and all five D7
components remain false. The later V4s initializes a fresh Responsibility dataset
(host and case service, new epoch), detaches historical cases/outboxes/receipts,
and removes v1 restriction, export and legacy reconciliation paths. There is no
v1-to-v2 adoption/migration or equivalence gate; historical evidence is unchanged.
A source-local CAS orders changes independently of recording-clock monotonicity.
Admission never waits for durable resume materialization. Operator decisions have
content-derived identities, atomic slot replacement and durable terminal fences.
Operation identity and attempt identity are separate; recovered historical receipts
do not establish current application. Narrowing uses protected reserves and exact
authority; storage failure never becomes a successful effect.

Implementation checkpoints and qualification:
`node:docs/development/RESPONSIBILITY-V4-PREP-2026-10-29.md`. This decision does not
close V4-prep, V4s, V5 or broader P051 acceptance. M4/M5/V3/Q retain their scoped
2026-10-23 qualification, including the later lock-model qualification boundary.

### V4-prep isolated software qualification — 2026-10-30

The fresh-format preparation profile passes 65 cases: 18 runtime v1, 37
conformance v2, seven conformance v1/D7 and three orientational performance
controls. Frozen sources are Node `04afd5a4` and Orbidocs `1968960c`; original
report SHA-256 is
`8b0ac5591a4ba40c313584aaf5d681d1bafd1e2a20478215851ed2efdb676aec`.
Original and extracted report qualification agree exactly. Evidence:
`node:docs/evidence/local-accountability/2026-10-30-v4-prep/README.md`. The final Node workspace passes
9,115 tests/doctests with zero failures and 127 explicit ignores.

This closes only V4-prep CP0–CP7. The production-compiled isolated owner and
service outbox preparation do not enable a live v2 service or enforcement route.
Active v1 stays authoritative and all five D7 fields stay false. Costs on a
separate WAL do not qualify V4s contention. Fresh host/service dataset cutover,
live authority wiring, encrypted v2 source archival, restore and V5 readiness
remain open. The earlier formal contaminated campaign remains unqualified; no
historical result or acceptance scope is rewritten.

P051-004/008 and maintenance/recovery remain partial; P051-001/006/007 and the
wider acceptance matrix are not closed by this result. P051-009 remains deferred.
P051-002/003/005 and P018-12/13/14 retain their historical scopes. Contract
maturity, hard-MVP membership and release readiness are separate claims.

### V4-prep review amendments (2026-11-01)

The frozen 2026-10-30 profile remains historical. Follow-up review identified a
same-source outbox stall after semantic refusal and a missing default-closed
readiness check inside the isolated owner. Current amendments separate terminal
refusals from CAS replan and capacity backoff, bind fixture readiness to the whole
host context, reject future operator decisions, preserve the core protective
policy and recover committed cache state in writer turns. Authenticated current
observation can confirm an unchanged source after incarnation change; receipt
recovery alone cannot. No active v1 or live D7 behavior is enabled.

Source/operation indexes are finite epoch-lifetime budgets. V4s must qualify an
explicit authorized epoch rollover, including draining obligations, protected
historical inspection, archive verification and crash-safe joint host/service
publication. Exhaustion cannot silently reset identity or drop live appeals.
V4s also removes historical shadow composition/types and migration paths, alongside
active v1 and legacy reconciliation. See
`node:docs/development/RESPONSIBILITY-LIFECYCLE-CONTRACT.md#review-amendments-2026-11-01`.
The new qualification profile is `responsibility.v4-prep.fresh-format.v2`; no
new runtime/performance result is inferred from native regression tests. Broader
tracker statuses and historical P018-12/13/14 closure remain unchanged.

### Revised V4-prep qualification (2026-11-02)

`responsibility.v4-prep.fresh-format.v2` passed all 72 cases at Node `4f7ede5c`
and Orbidocs `58c492ae`: 18 runtime v1, 44 isolated conformance v2, seven
conformance v1/D7 and three orientational performance controls. Original and
extracted qualification agree exactly. The candidate passed 9,332 workspace
tests/doctests, zero failures, 128 explicit ignores, strict all-target Clippy,
fmt and check-paths; six portable qualifier controls passed. Evidence and review:
`node:docs/evidence/local-accountability/2026-11-02-v4-prep/README.md` and
`node:docs/audits/RESPONSIBILITY-V4-PREP-Q72-REVIEW-2026-11-02.md`.

This closes only the revised V4-prep profile, including same-source correction
after semantic refusal and default-closed owner readiness. Active v1 remains
authoritative and all five live D7 components false. Isolated WAL measurements
do not qualify V4s contention; fresh host/service cutover, explicit epoch rollover,
retirement of v1/shadow/migration paths, live authority wiring, archival/restore
and V5 readiness remain open. Broader P051/P018 tracker statuses, contract maturity,
hard-MVP and release readiness do not advance. Historical reports retain their
original bytes, sources and scopes.

### Participant UI integration tracker — 2026-11-06

The existing participant UI and local-accountability evidence remain scoped.
Source inspection finds Node UI's case views using ParticipantSession while the
daemon participant-context/signing bridge still selects operator_caller_binding.
This is not evidence for an arbitrary independent participant. P024 owns trusted
actor admission; Responsibility owns exact signed commands, protected rights,
case procedure, restriction effects and receipt interpretation. P098's `cases`
category is navigation, never the Responsibility case schema.

Existing protected inspection/appeal paths must survive P095 route migration.
Hiding a category or restricting unrelated operations cannot itself revoke those
rights; authority and actual temporary domain failures remain owner decisions.
An approved correction, pending outbox, uncertain application and confirmed
retraction remain distinct. These tasks neither wait for nor qualify V4/V5,
new panel merits or all systemic-repair work.

| ID | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P051-019 | todo | P024-009; P051-002; P051-005; accepted P018 protected-operation contract | Freeze independent-participant case list/detail/protected-action/result projections and signing adapter inputs. Pin policy/case/decision/effect revisions, current actor scope, protected-operation classification, bounded continuation, disclosure and authoritative receipt/readback semantics. Preserve owner-local outcome classes and typed desynchronization/unknown/refusal; no generic blocked-participant switch. Fixtures include a restricted subject retaining admitted procedural access, a pending correction and stale case/actor references. Multiple admitted policies need explicit selection or a bounded complete owner projection; never silently pick the first policy. | P051-020; optional P098-024 |
| P051-020 | todo | P051-019; P024-010; P051-005 | Replace operator-derived participant context/signing for the independent path with verifier-admitted actor input; retain an explicit legacy/local-primary adapter. Deliver bounded own-case/action/readback/activity projections over existing service facts, S039 notices and signed-command authority. Qualify P/Q isolation, protected access, policy/revision change, lost reply, desynchronization and receipt-confirmed correction. No new sanction engine, UI signature authority or automatic retry of coercive effects. | P098-024 |

### Alpha private execution tracker

| ID | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|
| P051-021 | todo | P051-002, P051-022, P112-003, P113-003 | Exercise separate execution control, keyed exclusions at finding commit, bounded measure evidence, independent selection by position mask without owner queries, X1-verified notices, refusal-based recovery before first delivery, single-use standing after key loss, role-specific receipts, neutral closure and independent oversight on synthetic fixtures. Require identical owner, merits and reporter views in the [integration scenarios](#additional-alpha-acceptance-for-private-execution), including AP06 and N02/N07. Check AP07 view limits, AP08 post-erasure correction and AP14 suppression and delayed notice under [J](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4). Exercise both veto windows independently of appeal receipt. Run the [joint vectors](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors), including AP04 warning before the act decided at the current T, fixed 44-day marker expiry even after a drop, no renewal on retry or correction, three attempts, substitute veto, advocate replacement, rehearing and correction without rerouting. | P112-007/008, P113-005/006 |
| P051-022 | done | P051-002, P112-001 revision 3, P113-001 | [Joint design review, 2026-12-16](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions) resolves F-01–F-07 for J. Review revision 3 checks [F-06 retention](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review) for P113-001 r4 against P112 r3. Check [urgency, approvals, interim protection, appeals and publication](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#hearings) and [AP04, AP06, AP08 and linked vectors](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors). No formal adoption or runtime claim. | P112-002, P113-002 The [P112-001 r4 comparison](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#next-actions) remains separate and open. |
