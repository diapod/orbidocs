# P112-018 – Feasibility of persona proofs

Status: **Design review in progress, candidate 2, 2026-12-30. Post-Alpha.**
Synthetic cases only. No suite, deployment, authority or live digest approved.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium.md`
- `doc/project/40-proposals/112-nymosium/persona-privacy-baseline.md`
- `doc/project/40-proposals/112-nymosium/persona-privacy-hidden-use.md`
- `doc/project/40-proposals/112-nymosium/nym-personas-and-operation-proofs.md`

## Executive summary

A holder wants to sign a river report, two replies and a textless
rating as Sowa. Readers can recognize Sowa. Each service still has to
check its own rule without learning which participant uses that key.
An attempt to obtain a second slot for the same pair and epoch as
Zimorodek must stop before either issuing office learns of it.

This review tests [G1–G6](nym-personas-and-operation-proofs.md#gates).
**No profile is ready for P112-019.** An eligibility office that
knows the exact use can recognize a sole possible author
of a report, rating or thread entry. All three paths fail G1 under
those conditions. A local filter also fails as a substitute for a
mandatory mute. The [hidden-use configuration (H)](#hidden-use)
is under [P112-017 review, draft 1](persona-privacy-baseline.md#h-profile).
Candidate 2 evaluates [four configurations](persona-privacy-hidden-use.md#profiles)
by purpose. For Whisper, assess the [first private count](#h-count)
under G1, G4 and G5. Test the proposed [local hold](#local-resolution)
with each issuance rule.

## Context and problem

[Article X](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.7)
limits attribution. [P112-017 r2](persona-privacy-baseline.md#revision-2)
sets access limits for 702 role and field pairs, including all 273
Alpha cells. [P112-014 r2](authorship-continuity.md#scope-retention-review)
supplies the comparison windows. Neither supplies a working proof.
Use the original role IDs and earliest applicable
[cutoffs](persona-privacy-baseline.md#clocks). For each configuration apply its
[matrix delta](persona-privacy-hidden-use.md#views) and [disclosures](persona-privacy-hidden-use.md#inference)
to the r2 inputs. Keep the Alpha comparison separate.

The [tracker](../112-nymosium.md#tracker) also requires P112-003.
Record the exact independent review, issuance, custody, status,
erasure and recovery evidence reused from it, and every difference.
An upstream result covers only the reviewed operation. While it is
missing, work on synthetic cases and record counterexamples. Keep
promotion blocked. The findings below use P112-018 numbering.
Numbered candidates denote drafts of this document. Earlier links
to the second issuance design refer to **configuration H**. Clock H
still denotes local retention. The rejected renewal variant 2 in
[P112 F-02](nym-personas-and-operation-proofs.md#holder) stays excluded.

## Proposed decision

### Review by purpose {#verdicts}

Evaluate the [public author profile](nym-personas-and-operation-proofs.md#persona)
in one federation. Review one purpose, route, proof family, controller
graph and policy revision at a time. Include direct and narrow authors
where the domain explicitly combines them. A standing key stays optional.
Every counted path must meet the same uniqueness rule. Exclude protected
intake, ballots, introductions and benefit caps. Their owners decide
independently. No P112-010 result or P114 rollout is required.
[P112-024](private-threshold-counting.md#contract) separates the
common decision from the late-binding experiment.

Expand the two tables below into separate records per configuration
before review. Key each verdict by configuration, purpose, gate,
route and review inputs. The tables compress identical **initial**
dispositions only. Never transfer an approval, trace or bound between
configurations. Compare all four with the same synthetic inputs.

**Exact use, `r2` and `r2+hold`.** Apply the three [singleton cases](#inference)
independently. The extra U rule cannot change an observation at
qualification. A combined reply inherits the rejected line in this
case. An allowance check on an existing grant or an independent
mute decision alone needs no fresh issuance.

| Purpose under review | G1 separation | G2 holder | G3 reset | G4 enforcement | G5 proof | G6 sharing | Decisive evidence still needed or counterexample |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Whisper source | reject | unresolved | unresolved | unresolved | unresolved | unresolved | [F-01](#inference), NP03, NP08–09. The only possible reporter in W1 is identifiable. |
| Opinion head and advance | reject | unresolved | unresolved | unresolved | unresolved | unresolved | [F-01](#inference), NP09. One applicant for the pair and epoch. Also test the private loser and unique head in NP02–04. |
| Thread opening and author line | reject | unresolved | unresolved | unresolved | unresolved | unresolved | [F-01](#inference), NP09. One possible opener or first contributor. Also check one root and line across succession in NP05–07. |
| Reply allowance | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | [F-05](#commit), NP05, NP09–10. No duplicate spend or visible partial success on a grant hit. |
| Binding thread mute | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | [F-02](#mute), NP05. A later authorized decision must reach the right line without the author's help. |
| Reply with line, allowance and mute | reject | unresolved | unresolved | unresolved | unresolved | unresolved | NP05, NP09. The [single eligible contributor](#inference) is identifiable even before an uncertain decision. |

**Hidden use, `H` and `H+hold`.** Repeat the five purposes and their
first combination. Test readiness and unavailable units only where
[the profile](persona-privacy-hidden-use.md#profiles) permits them.
Include a negative control under each commit-only rule. Reliable
identification also fails G1 here.

| Purpose under review | G1 separation | G2 holder | G3 reset | G4 enforcement | G5 proof | G6 sharing | Next discriminating comparison |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Whisper source outside P112-025 | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP02, NP08–NP10. Check the [hidden permission](#hidden-use) and [P112-025](#h-count) for selective I3 after grant expiry. No holder callback or matched handles at eligibility. Record each configuration separately. |
| Whisper with P112-025 r1 disclosure | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | Expected `reject` if approved. [MV1](hidden-use-counting-experiment.md#verdicts) reveals contribution from the release outcome alone. |
| Whisper with P112-025 r1 coordination | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | Expected `reject` if approved. [MV2 and HC02](hidden-use-counting-experiment.md#verdicts) reveal contribution or a choice under the stated priors. |
| Whisper with P112-025 r2 invitation | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | HA01–HA03, HA06–HA08. Test hidden permission, I3 at acceptance, silence and overlapping opportunities. |
| Whisper with P112-025 r2 reminder | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | HA01–HA02, HA04, HA06–HA08. Include private retrieval and a later independent publication. |
| Whisper with P112-025 r2 independent release | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | HA05–HA06, HA08. Test evidence origin, publication authority and joint inference. This path supplies no evidence for counting or withdrawal from a count. |
| Opinion head and advance | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP03–04, NP09–10. Compare a rare pair, an unused request and a direct first author across reset and rollover. |
| Thread opening and author line | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP02, NP05–07, NP09. Bind the hidden opening to one signed root. Compare the sole possible opener with an unused grant. |
| Reply allowance | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP04–05, NP10. Compare denial and abandonment on a grant hit. Compare [one unavailable unit](#local-resolution) in `H+hold` with no hold in `H` under lost delivery. |
| Binding thread mute | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP05, NP09. Can an authorized mute reach the existing line under the permitted views? Neither [alternative](#mute) gains authority from H. |
| Reply with line, allowance and mute | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | NP01–10. Check the joint order, three private presentations, partial delivery, full cost and composed observations. Include consent and issuer changes. |

These are initial design verdicts. For **every** cell record the
scope above, review and dependency revisions, responsible owner,
assumptions, permitted and joint views, limits set before the run,
positive and negative trace IDs, evidence reference, reviewer, date,
reason and disposition. Use synthetic traces and aggregate measurements.
Never publish private inputs or turn the comparison harness into a
production join service.

- `pass` requires reviewed evidence for the entire gate in that scope.
- `reject` records a demonstrated violation, including a failed hard
  bound. Identify the exact variant and retain the counterexample.
- `unresolved` covers missing assumptions, bounds, reviews or evidence.
  Record the next discriminating check. Missing data cannot count as zero.

Only six passes and the required upstream evidence admit a purpose to
modeling. A reply requires the line, allowance and mute together.
An independently admitted purpose cannot rescue a failed combination.
Reassess shared assumptions across the selected set. A changed scope
needs a fresh row and review. A rejection can conclude review of that
configuration without authorizing a replacement. No verdict activates a
service or qualifies a runtime.

Track the shared gaps once and cite them from each affected cell.

| Gate | Owner and outstanding evidence |
| --- | --- |
| G1 | Privacy and route owners. Bound inference in [F-01](#inference) and demonstrate denial equivalence in [F-06](#transport). |
| G2 | P015 and S026. Verify continuity at every [handoff](#relations), including original E and issuer change. |
| G3 | Domain owners. Establish first claim after B, a hidden reset horizon and one conditional effect across all contributing modes. |
| G4 | P113, register and domain owners. Test the applicable [status transitions](#activation) separately and together. |
| G5 | P104. Assess [proof A and its cost](#proof-review) per purpose and on the composed path. |
| G6 | S026 and P015. Distinguish the [loss and sharing cases](#relations) in NP02 and NP10. |

### F-01. Inference by an ordinary observer {#inference}

The exact-use configuration inherits
[eligibility × Use/context = L](../112-nymosium.md#knowledge-matrix)
under [r2](persona-privacy-baseline.md#views). A private counter
reserves the unit. Eligibility sees only successful preparations
presented for issuance and authenticates the participant and exact
use. This differs from [Alpha N17](alpha-baseline.md#reservation-views),
where eligibility itself reserves the source.

**NP09 controls.** Give eligibility complete coverage of every grant
that could authorize the observed standing act, including earlier
grants still usable and other issuance endpoints. Run the positive
identification control within L, under one authorized view. Do not
extend retention or give a real office access to another office's log.
With one possible participant and a matching public act signed by K,
the office alone can link that person to the public history of K.

- Only Ola requested issuance for W1 in the relevant epoch. A report
  appears in W1.
- Only Ola requested issuance for the rated pair and epoch. A rating
  appears, even one without text. Repeat for an advance.
- Only Ola requested a matching opening for the public topic and
  opening round W. Check the signed root afterwards. The final ID
  was unavailable at issuance. For a known root repeat with only
  one eligible applicant for a first author line.

Hold unused requests, multiple possible participants and incomplete
coverage as separate controls. A request alone proves no publication.
Count distinct possible holders, including prior authorizations,
even if only one request arrived in the current round. Reject a
profile allowing reliable identification despite the PV2 warning.
This finding leaves the Alpha procedure unchanged.

For each purpose list the public data, time resolution, side information
and allowed views of each operator, including a public reader. Repeat
with one and two holders, unused successes, sparse and busy rounds,
same and different holders, direct first authors and restored archives.
Hold intended public links fixed. Compare possible authors before
and after each observation, correct matches, false matches and abstentions
against the synthetic truth and a public-only control. Include combined
views in [F-03 of r2](persona-privacy-baseline.md#control) separately.

Reject any undeclared field or reliable identification by one role.
Require identical protocol observations on the NP04 denial pair
outside the holder and refusing counter. For statistical
inference predeclare the population, baseline, sample size, uncertainty
rule and maximum advantage per observer and purpose. Distinguish
person-to-K resolution from linking W1 to W2 without naming anyone.
Reject excess on either measure. Missing limits or insufficient coverage
leave the gate unresolved. A second applicant alone proves no safety.
If an identifiable case remains reachable, withhold that profile before
exposure. A separately reviewed alternative needs fresh consent.
Never retry privately refused work in a different identity mode.

#### Hidden-use configuration (H) {#hidden-use}

**Research hypothesis.** [Both H profiles](persona-privacy-hidden-use.md#issuance)
change `eligibility × use-context` from L to – for standing issuance.
Test these obligations against its exact views. Approval of those
ceilings alone would leave G1–G6 open.

1. Reserve at the appropriate counter first. Have the participant
   authorize a freshly randomized commitment to the exact request.
   Bind its use to the same preparation, holder, challenge and ticket.
   Exclude clear use and any recognizable substitute from the
   eligibility request, assertion, ticket and logs visible there.
2. Eligibility checks entitlement and target-independent quotas
   at qualification. Prove permission and non-membership for the
   committed use against the full applicable P113 prohibitions.
   Bind the check to the same entitlement, request, current policy
   and authoritative restriction revision. Refuse omitted rules,
   stale revisions or holder-selected inputs. End the eligibility
   exchange here. No callback, consumption flag or use-dependent
   change to quota, handle lifetime or scheduled traffic is allowed.
3. Put every target-dependent count at the corresponding private
   domain counter. Reuse [profile A](nym-personas-and-operation-proofs.md#counting).
   The holder proves the scoped digest of `PRF_s(scope)`. The raw
   tag stays local. Eligibility receives neither value and keeps no
   per-target usage state, including deterministic indices, retry
   records or logs that identify the target. An active X2 instruction
   authorizes no history of where the person tried to act.
4. Of the two offices only the issuer sees the exact use. Verify the
   opening at redemption and preserve the binding to the same act
   under [one-act custody](../112-nymosium.md#issuance). Keep the
   opening in the outer evidence for the authorized quorum. X1 sees
   the signed commitment inside `sealed/binding`, without the
   opening, clear use, K or a recognizable digest of the use.
5. Serialize the single spend at the named issuer across replicas.
   Check [current clearance](persona-privacy-hidden-use.md#rounds)
   locally at consumption and release. A final verifier requires it
   on both paths. At rollover the old proof expires even for a
   newly spent ticket. Require fresh coverage or defer. Compare
   initial issuance and a grant hit across an X2 change. A second
   office check would reveal which requests reached redemption.
6. Repeat NP08. Show that I2 still blocks covered submissions and
   I3 reaches every affected source through epoch end, including
   after grant expiry with the author offline. Give eligibility no
   context index or `source/ref`. A private uniqueness check alone
   cannot establish withdrawal.

**NP09, redemption.** Pair unused and redeemed tickets with identical
qualifications and public inputs. Vary redemption time and omit
handoff. Require identical eligibility views up to and after the
last withdrawal cutoff, including rescue after a crash. Detect a
callback, shorter handle lifetime, returned quota or selective feed
request as a failure even if its payload hides the target. Then
vary the public observations separately under PV2. A request can
narrow the candidate set without proving publication.

**NP09, target enumeration.** Give the synthetic eligibility observer
the participant, the public catalogue of topics, pairs and threads,
and its complete permitted view, including restored copies.
Seed one run with a deterministic participant/topic index. Require
the harness to identify the topic from the list and reject the
configuration. Repeat without the index. Reject any equivalent
lookup through tickets, quota changes, handles, errors or archived
state. Test whether a single possible target or issue time still
identifies the author. Apply the same G1 refusal in that case.

Repeat NP09 with the same public acts and the same controls. In a
paired run swap which of two eligible holders requested which target
while preserving the public corpus. Include inferences from the
operation, topic-specific restrictions, predicate results, issuer choice,
deadlines, traffic, retries and later corrections. Aligned starts
alone cannot establish privacy. Test substitution and omission in
NP02, denial in NP04–05 and the actual routes in NP06. Any missing
enforcement or privacy evidence keeps this alternative out of use.

#### H and the first private count {#h-count}

**Revision 2 review, 2026-12-31.** Keep [HA01–HA08](hidden-use-counting-experiment.md#action-tests)
distinct from the controls below. Run the [P112-027 plan](hidden-use-counting-experiment.md#action-run)
once per configuration. For G1 assess every observable prefix
under F-07 and the [r2 ratio limit](hidden-use-counting-experiment.md#likelihood).
Check both permission purposes in [HI01](hidden-use-counting-experiment.md#action-issuer),
including reminders alone. Two draws can still score 0.40 but
fail at 49/9. For G4 use the
atomic cut, complete eligibility and current restrictions, never
the presence or absence of one suggestion. For G5 check that
authorization, replay and offline evidence reveal no additional
fact. Do not transfer a result across the three actions, their
combinations or the r1 control.

**Research plan, 2026-12-30.** [P112-025 r1](hidden-use-counting-experiment.md#experiment)
specifies the [P112-027 trials](hidden-use-counting-experiment.md#execution)
of selective withdrawal at disclosure and at coordination's
first emission. Use [separate questions](private-threshold-counting.md#purposes)
and one shared private comparison. Start with `H` and no holds
on synthetic admitted inputs. The [clearance oracle](hidden-use-counting-experiment.md#scope)
tests when the posting bar applies. P112-017 still needs to show
how to [prove clearance privately](persona-privacy-hidden-use.md#rounds).
A separate `H+hold` run needs its own decisions and evidence.
Do not wait for a positive P112-018 verdict to look for failures.
Neither H configuration authorizes computing parties today.

| Gate | Required result for this route |
| --- | --- |
| G1 | In NP09 compare scheduled inputs, effects, retries and restored views. No per-person intersection, new redemption signal or list of sources. Apply the [observer tests](hidden-use-counting-experiment.md#inference), including the shared [HI01 at spend](hidden-use-counting-experiment.md#issuer-observations), [MV1](private-threshold-counting.md#owner-view), [MV2](private-threshold-counting.md#emission-inference), [MV3](private-threshold-counting.md#joint-inference), sparse decisions, both owners' joint view and the two offices together. State the collusion limit explicitly. |
| G4 | In NP08 match the P013 reference on W1, W2 and Z after grant expiry. Require both the threshold-changing and unchanged W2 decisions for each purpose. Test a crossing without permission to release and a release without enough participating sources. A loss of support cannot rearm first emission. A positive W2 result alone cannot show correct exclusion. Run the [six probes](hidden-use-counting-experiment.md#boundaries), timely correction, loss of coverage and historical proof at two readers. Neither issuer grouping nor a public I3 slot change is permitted. Keep the posting bar separate. Require [consumer-by-consumer evidence](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers) before closing G4, including refusal of any disabled use based on a historical pair. |
| G5 | In NP02 and NP10 verify [independent origins](hidden-use-counting-experiment.md#origins), [spend within Q](hidden-use-counting-experiment.md#issuance-clock) and all joins against complete authenticated inputs, including [qualification coverage](hidden-use-counting-experiment.md#coverage) before issuance and through L. Require [P013-ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting) and [P013-COORD-001](../013-whisper-social-signal-exchange.md#private-coordination) evidence separately. For coordination verify [both permission revisions](../013-whisper-social-signal-exchange/long-lived-rumors.md#participation-order). Reject cross-purpose proofs, substituted proposal links and evidence covering only preparation. Test one authorized check across replicas after a lost response. Verify both time bounds and the admitted schedule. Distinguish attributable aborts from unproven timeouts. Require P104 review of the actual computation, clocks, cost and retained views. |

Count HI01 once per pinned configuration in G1. Apply the
[enabled-function rule](hidden-use-counting-experiment.md#issuer-observations).
A verified disclosure-only configuration needs entitlement alone.
Otherwise require both controls even for a disclosure-only run.
Both reports for the same configuration share the result, including
failure or uncertainty. Repeating the comparison for
purpose-dependent fields adds no independent confirmation.
Review downstream observations separately. Require both references
for the joint HC02 and HC08 cases. Keep an untested combination
unresolved and disabled. Follow the [P112-027 handoff](hidden-use-counting-experiment.md#execution).

Keep G1 `unresolved` pending approval of the [P112-025 r1 limits](hidden-use-counting-experiment.md#verdicts).
If adopted, record `reject` for every r1 layout enabling either
purpose, including combined use with or without holds. All admit
pivotal histories. Even a score of 0.5 can hide a conclusive
observation. Check that rule independently of the numerical ceiling.
Keep additional exposure, G4 and G5 unresolved pending separate
evidence. Preserve these distinctions for each configuration.
A failed trial rejects the tested construction. A positive comparison
cannot qualify the full Whisper path, grant status, coordination or
any other purpose. A different construction needs its own review.

### F-02. A mute decided after publication {#mute}

[P026](../026-resource-opinions-and-discussion-surfaces.md#scoped-revisions)
can apply a reader's filter to a recognized public line within the
verified thread. Follow only authorized succession visible there.
This local choice does not affect the author's posting rights
or what other readers see. **Reject it as a substitute for G4.**

For a binding mute, identify the authorized decision owner, the evidence
available at decision time and the owner of the private comparison.
Demonstrate the transition from a specific admitted reply to the
independent mute decision while the author is absent, after Q and the
grant have ended. The counter may learn only its allowed predicate,
digest, decision and cutoff. Its mute state starts at the decision.
Under r2 there is no pre-emptive mute archive, shared line digest,
counter lookup by K, second opening or query to the author. A line
or budget receipt cannot confer the missing authority. Test correction
and early expiry independently.

Replay [AU04](authorship-continuity.md#acceptance) with a day 1 mute
and a day 3 budget reset. With fresh allowance on day 3 the same line
must succeed in the unmuted control and stop in the muted run. At
day 5 admit the line after the mute ends. At day 7 both runs stop
at thread close. Check a second device at each step.

**Two hypotheses for NP05.** Both require review of a successor
before use. Keep the r2 counter test as the control.

- **Verified author line.** Bind the moderation decision to one
  thread and K, following only its authorized public succession
  there. Test the final verifier as the enforcement point before
  attestation and before any spend. Order the check against the
  [commit decision](#commit). A prior mute blocks the reply without
  charge. A later mute blocks future replies without refunding a
  committed one. Require equivalent anchors for direct and narrow
  lines, or refuse the mixed path. Test branch conflicts, reset,
  offline copies, another thread and an early correction. This
  removes the private mute comparison only if every admitted path
  enforces the decision. Review a signed public moderation record
  with its lasting disclosure, or a private verifier view with a
  defined cutoff. Both change the verifier's purpose. A refusal
  after the verifier sees K differs from the private counter denial
  in NP04. Measure the extra observation explicitly.
- **Sealed token per reply.** At admission verify a randomized
  encryption of the correct thread mute digest for the mute owner.
  Prove the same line and scope as the admitted reply without giving
  the owner K or the post ID. Allow access only under an independent
  decision for that reply. Refuse missing, swapped, repeated or
  wrong-thread evidence. Demonstrate isolation across replies and
  erasure of opening capability by thread close, even for archived
  copies. Erase a live mute at its earlier cutoff. This requires a
  new protected field, custody rule and proof budget. X1 supplies
  no such mandate.

No admissible handoff has yet been established. Keep the binding
profile unresolved. If it requires a new field, join or longer retention,
stop and review the affected matrix. H grants neither option.
Do not silently drop mandatory moderation from a reply policy.

### F-03. Registration after erasure {#registration}

[S026](../../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md)
checks key origin. The register arbitrates first claim, succession
and retirement. Test two worlds on the same restored register after B.

1. An old K has been retired. Its original owner or a different
   entitlement presents it again. Refuse reassignment or revival.
2. A holder creates a genuinely fresh key after B with permitted
   origin. With independently authenticated proof of first use and
   complete applicable history, register it once across two replicas.

Document who can attest freshness, what distinguishes the two worlds,
and why that evidence survives the relevant failure without retaining
a key index beyond B. Possession, a client creation time, an empty
row or a search of public records cannot do this. Include an unused
retired key. With indistinguishable histories defer both attempts.
A register that always defers fails the positive control. A permanent
tombstone or new observer requires another matrix review.

**Fresh persona by construction, NP07 and NP10.** As a separate
hypothesis, distinguish the persona identifier from signing key
`pk`. Bind the identifier to the federation, profile, `pk` and a
unique authenticated, unpredictable round value. For example, use
a domain-separated digest of that tuple with a signed round nonce.
Pin canonical inputs, authority and one accepted round history.
At first registration commit reject stale, future, foreign, rolled-back
or conflicting rounds. Serialize concurrent claims for the same
identifier.

Close first claims for that round no later than B of the earliest
possible registration using it. In the fixture with a round starting
on day 0, use day 60 as the exclusive cutoff. Defer if the clock
uncertainty interval straddles it. Test one second before, at and
after the cutoff, including a request prepared before it. The round
cutoff does not retire an existing registration. A day 1 registration
still ends by day 61. After erasure the old identifier stays
inadmissible.

A fresh round with the same `pk` would create a different identifier.
It conveys no succession, past authority, fresh allowance or release
from a mute. Equal public keys still link histories under PV1. This
changes the unit of nonassignment and **fails r2's key rule**.
To preserve the original rule in this variant, test a separate
proof of fresh key generation bound to the round. Require independent
P104 review and budget for that extension. A signature over the
round by itself proves no such origin.

### F-04. Relations and checked inputs {#relations}

For each row pin the authoritative input, verifier, statement, hidden
witnesses, challenge, permitted output, retry rule and erasure event.
Bind the exact use where applicable. Enrollment and registration
remain independent of use. Reuse
[P015](../015-nym-certificates-and-renewal-baseline.md#persona-credentials)
and [P081](../081-horizontal-protocol-primitives.md#persona-proofs).
The table specifies obligations. No row defines new wire bytes.

| Step and owner | Required relation | Visible result and failure boundary |
| --- | --- | --- |
| Eligibility, enrollment | Authenticate the current entitlement and serialize one effective lineage across devices and issuers. Check independent signer input for distinct entitlements with identical holder inputs. | One private credential. No holder input index, registration or K. Refuse competing issuance. |
| Eligibility, renewal | [Variant 1](nym-personas-and-operation-proofs.md#holder) binds the fresh commitment to the same certified `s` and the same authenticated entitlement as the current credential. Preserve the prior bound on every renewal. | No new contribution to `s`. Never request the erased contribution. Refuse either mismatch, defer missing continuity. |
| Register, claim and succession | Verify control of K, the current credential and the opening relation for this registration and generation. Check origin, history and the predecessor fence independently. | A single current registration or deferral. No use, entitlement reference, secret or opening at the register. |
| Domain counter, reservation | Verify the credential, canonical hidden unit, its digest, horizon and exact hidden request together. Bind the applicable grant or request where required. | A private refusal or a preparation for that request only. No raw tag, K, clear target or common serial. |
| Eligibility, H profiles | At qualification check [F-03](persona-privacy-hidden-use.md#effects) over one hidden intent and complete current state. | One result at T. No target, per-target state, per-rule reason or later observation of spend or release. |
| Issuer and final verifier, H profiles | Issuer serializes one spend. Check [round evidence](persona-privacy-hidden-use.md#rounds) locally at spend and release. At handoff the verifier checks current clearance on both paths. | No callback or per-request lookup at eligibility. Defer on stale coverage. Recheck after rollover without repeating a spend. Refuse a proven prohibition or substitution. |
| Eligibility and issuer, issue and redeem | Bind independently randomized evidence of success to the same holder, request, ticket and sealed binding. At redemption verify the registration, key possession and fresh challenge together. | One result per ticket. Neither office receives a counter digest. Only eligibility receives participant authorization. Preserve one-act custody and release checks. |
| Final verifier and counter, finalize | Match the signed ID to the preparation. Verify one conditional advance or opening and the commit permit for that very ID on the second call. | The verifier sees the ID at T. The counter sees only a hiding relation. Only detached evidence follows the public act. |
| Producer, relay and reader, use | Bind the fresh act, grant, reviewed content, scope, status, audience and policy. Check author visibility and proof linkage separately and together. | Verify before nonce consumption. Keep private permits off public records. Recheck new effects independently of historical verification. |

**Before reservation.** Show how the holder proves `horizon` from
current private authority and the verified scope start without a
per-use call to eligibility. Only eligibility keeps `lineage-floor`
under M. For later generations require the maximum end of all prior
authority, including offline use, no later than each applicable start.
A reset after a refusal cannot make the end earlier. Use the thread
opening even after a budget rollover. Test the one-second boundaries,
unknown end and migration. A renewal can cross the original E through
a chain of current credentials. A holder returning with no such proof
uses the replacement rules. After M require independent evidence for
overlapping rights or defer. Never reconstruct a lineage from K.

**G6.** Distinguish loss of K, a registration opening, `s` or the vault.
Test partial copies, colluding signers and voluntary transfer of all
usable material separately. Record which possession and authority
checks still hold. Neither a copied secret alone nor a new enrollment
confers an old key or another slot. A full handover can be
indistinguishable from use by the holder. Reject any profile relying
on detecting it. A single-act order never authorizes recovery of a
reusable secret.

### F-05. One effect across private decisions {#commit}

**Original path.** Reuse the
[P035 admission boundary](../035-agora-topic-addressed-record-relay.md#discussion-admission)
and the [P112-014 advance](authorship-continuity.md#opinions).
Keep separate owners for line, allowance and mute. One logical
outcome for a reply does not authorize a shared transaction log.

1. The holder checks consent, origin, status and authority. Prepare
   the required comparisons through independent private presentations
   before any per-use issuance. Serialize conflicting preparations.
   A grant hit still needs a fresh budget decision or exclusive right
   and a current mute check. No issuer callback on a hit.
2. On private refusal stop before revealing the chosen author.
   Only the holder and refusing counter may learn the outcome.
   Release other preparations only on proven non-commit. Other
   counters must see the same events as abandonment after the same
   successful preparations. No reason, timing signal or capacity
   change may disclose the refusal. A partial preparation never
   counts as a posted reply. Compare later available capacity too.
3. For success name the point at which the whole action commits.
   Show how each owner verifies the **same** use, current predicates
   and its own expected state without a shared visible ID. Order a
   concurrent mute or revision against this point. If an independent
   change blocks an already prepared use, withhold release. Do not
   repeat a private comparison through an author-bearing channel.
4. For a new thread bind the one-use opening to the signed root and
   the opening author's line. For a rating advance the committed
   predecessor at most once. A signed ID can change under an unchanged
   P081 projection. A preparation cannot replace a final commit.
   Require a separate effect check for each reply. A reusable grant
   alone proves no spend.
5. On lost acknowledgment recover the same result privately within Q
   or defer. Keep committed state to its own U deadline. Erase pending
   and retry material by Q even on crash. A missing row cannot prove
   non-commit. Show how authoritative state excludes a partial spend
   after restore without retaining a cross-owner join.
6. Serialize final consent with handoff. Cancellation can stop release
   after commit. It never refunds a committed slot or makes an
   unpublished revision visible. Preserve the last visible valid
   head or line. Never cite an unpublished predecessor as visible.
   If a successor cannot prove its edge, defer through the window
   (rating epoch end or thread close), including after restore.
   Never resubmit an uncertain handoff to discover its outcome.

**Coordination hypothesis for NP05 and NP10.** Preserve the simple
one-counter commit for an opinion. For a combined reply, test the
final verifier as coordinator. Its current T view covers one signed
ID and a second check without retaining the first view. Ordering
multiple decisions is a new purpose. Review it separately, including
any persistent decision evidence. The coordinator receives no
private digests, common counter serial or participant identifier.

- Let `q` be the earliest applicable Q or other exclusive cutoff.
  Reserve a positive margin `m` for decision delivery, verification
  and clock uncertainty. The proposed commit point is one durable,
  irreversible decision covering all current preparations for the
  same act, strictly before `q − m`. Serialize it against conflicting
  approvals, mutes and policy changes. Preparation, token receipt
  and publication are distinct events.
- The verifier authorizes one independently randomized decision
  token per owner. The holder delivers them. Reject a missing token,
  a phase swap or a token for another owner or preparation as proof
  of success. Each owner checks the same decision for
  its own preparation without obtaining the other tokens. Release
  only after evidence of the full outcome. Require proof of how
  the decision survives failure without retaining the verifier's
  transient inputs. None of the four profiles grants such a store.
- Disconnect the holder after the decision reaches just one owner.
  Block handoff and reconcile through permitted evidence before Q.
  A signed statement closing a round to new decisions cannot exclude
  an earlier commit. The holder may be the only party able to supply
  evidence for a particular preparation. Require local resolution
  even if that evidence never arrives.

#### Local resolution at Q {#local-resolution}

Test [F-06](persona-privacy-hidden-use.md#local-resolution) in
`r2+hold` and `H+hold` independently. Each owner resolves only its
own scoped digest. In `r2` and `H` only a commit can retain a digest
under U. Keep [NP04](persona-privacy-baseline.md#vectors) as the
control. A hold proves no commit.

In the two hold profiles require [local readiness](persona-privacy-hidden-use.md#local-resolution)
at every writing owner. Each checks a separate proof of complete
preparation at T and records its local phase under Q. Show that
no joint decision can precede these contributions. Each writer
must know the canonical private digest and original U of its own
unit. A new line requires the actual signed root, held as a hidden
input. Defer if either input is missing. A read of an existing
line or mute must be current at commit and adds no U state.

At the exclusive Q cutoff apply the following rules atomically with
erasure of pending and retry state, including on restart and replicas.

1. A private refusal leaves nothing. An authoritative local commit
   survives to its original U even if the answer was lost. Never
   charge it again. A counter deciding alone uses its own outcome.
2. Release a preparation on proof of non-entry into the required
   joint phase. After readiness, **proven abort is an optimization**.
   Neither a timeout nor a missing token proves it. Do not wait
   for the holder beyond Q.
3. **Uncertain joint decision.** If the ready writer could
   have committed and neither outcome is established, retain only
   its `tag-digest` and the minimum local `unit-state` under U.
   Count one reply unit as unavailable exactly once. For a line or
   opinion head keep that slot occupied and defer conflicting
   changes to thread close or rating epoch end. Preserve any last
   visible committed version. Never create an act, mute, finding,
   public effect, commit permit or cross-owner reference.
4. Erase the hold at the original unit cutoff. Carry nothing
   forward if U ends at Q. A late token or retry cannot reopen Q,
   create a second debit or authorize publication. Keep other digests
   available. A replica unable to prove the local transition must
   reconcile before serving the affected state.

In NP05 use `q = 300 s` and `m = 30 s`. A decision at 269 with timely
delivery can commit. At 270 and 271 refuse a new decision. At 300
compare a lost commit token with an abort that the owner cannot
prove. Both leave the same conservative local outcome for that owner.
A proven abort frees Ola's unit. Jan's independent digest remains
usable in all three runs. Compare refusal by the last counter with
abandonment after identical preparations, including later capacity
at every other counter. Require no debit before readiness and no
new digest from read-only checks. Check both sides of Q and each U
and the exact cutoffs. Use the three-day budget variant and day 7
thread close in NP05. In NP04 compare an uncertain joint advance
with a single counter that committed and lost its reply. Repeat
with Q at the day 30 rating boundary. No hold survives that cutoff.

The feasibility issue is whether the owners can attest to one
outcome under their separate views and deadlines. Test a crash
between every pair of durable decisions. Neither holding a database
lock over a network call nor assigning all views to one coordinator
is an admissible answer.

### F-06. Transport and observer comparisons {#transport}

Compare a local abandoned draft with a privately refused reservation,
including a reply under an existing grant. In NP04 only the holder
and the refusing counter see the attempt. Compare eligibility, issuer,
register, key status, final verifier, publication relay and readers
individually and together. In NP05 hold earlier preparations fixed
as in [F-05](#commit) and include every other counter. Include route
operators, support access, shared infrastructure and restored logs
in the threat model.

| Leg | Reuse to assess | Authority to check before contact and observations to test |
| --- | --- | --- |
| Holder to private counter and back | [S010](../../60-solutions/010-anon/010-anon.md) privacy policy and S023 route selection | A separately admitted family, recipient, reply path and lifetime. Explain who sees addresses, timing, sizes, retries and denial. No identifying route at the counter. |
| Successful preparation to issuance | [P076](../076-limited-messaging-grants-decision.md#post-alpha-persona-boundaries) and P015 challenge and redemption | Separate invitation and return authority per exchange. No implicit v4 grant, public denial receipt or common handle outside its private protocol. |
| Finalization and delivery | P035, [P041](../041-agora-ingest-attestation.md), S023 and [P042](../042-inter-node-artifact-channel.md#f2f-acceptance) | Check verifier, audience, destination and author consent independently. An existing public route cannot carry private permits. No peer probe on relay-only approval. |

Record allowed observations per hop, request and response, including
discovery, queued work, packet timing, aborts, backoff and accounting.
Pin the network observer and any assumption about cover traffic.
Do not place a measurable event on a publication route on denial.
Test an otherwise idle path and ordinary load. Compare aligned starts,
retries, byte counts and operating costs. Reject any required observer
comparison the route demonstrably fails. Encryption alone supplies no
traffic guarantee. With unknown route support stop before probing.

### F-07. Independent proof review and budgets {#proof-review}

[P104](../104-post-quantum-cryptographic-migration.md#persona-review)
reviews **A only** for each purpose in the matrix. The counter learns
a scoped digest and approved predicates. Transient raw tags are also
forbidden. B belongs to the separate [P114 cap review](../114-private-reputation-and-benefits-across-nyms.md#cap-origin).

Name the proof, versions, assumptions and independent reviewers.
Check the entire [relation](#relations), including cross-issuer
renewal, status and anti-substitution. For split proofs require the
same hidden `s`, encoding, scope, request and challenge across both
parts. Test two valid but mismatched halves. Assess soundness and
long-term privacy separately under many scopes, later compromise,
collusion and archive restoration. Include public artifacts, privately
retained commitments, custody, status and local copies. No approval
follows from a precedent.

Pin hard limits and a reference workload on the least capable
supported device class before comparing designs. Include phone
and single-board computer fixtures when supported. Budget a full
reply with three separately randomized A presentations for line,
allowance and mute. Use independent challenges across recipients
and one consistent challenge within each split proof. Include all
three bridges when using split proofs. Never replay a common proof
to all three owners. Compare the verified-line mute with two A
presentations plus moderation checks, and cost the sealed token
and its correctness proof separately.
Record evidence size and transmitted bytes, peak memory, prover and
verifier time, network rounds, waiting, skip and retry rates, erasure
and archive exposure. Account for the bridge, digest computation,
transport and combined reply path. Give each figure units, processor
and load assumptions and distinguish estimates from measurements.

Use the [Q fixture](persona-privacy-baseline.md#clocks). Start at 0,
complete private preparation and issue by second 60. With issuance
at 60 and coverage at 120, signing, commit, decision delivery,
release and clock margins must fit in less than 180 seconds.
Coverage at 300 or 420 cannot save this preparation. Test all 300
start phases against aligned starts, missed rounds and a grant hit.
No budget permits a weaker proof or a clock extension.

### F-08. Mandate, status and retirement {#activation}

Use [P076](../076-federation-identity-and-network-selector.md#post-alpha-review-of-persona-policies)
and [P105](../105-swarm-genesis-founding-ceremony.md#later-persona-review)
for independent review of a future mandate. Require the complete
[r2 activation input](persona-privacy-baseline.md#activation) for
the exact-use control. Require [separate activation](persona-privacy-hidden-use.md#activation)
for all four configurations. Swap the U rule while keeping cell
codes fixed. Reject a digest that misses this distinction. Check
the controls at Genesis, install, enrollment, restore and live use.
Compare actual controllers and the disclosure shown by [P098](../098-alpha-ui.md#persona-review).
Under NR04 existing Alpha pins must refuse each configuration
even when both references agree. Assign no new power to P105-019.

| Event | Decision owner and consequence |
| --- | --- |
| Conflicting claim, suspension or retirement | The register orders claims and verifies holder authority. A competing claim alone cannot suspend K. Require an authenticated dispute for register suspension. Defer locally on uncertain evidence. Name the independent dispute authority, evidence and recourse before admitting any recovery override. Without reviewed authority defer. |
| Key succession | The key-status owner distributes scheduled current verdicts independently of act requests. Expire a verdict after one round or earlier at B. Fence all old grants and offline rights including clock error before successor activation. Recheck each new grant separately. |
| Grant withdrawal | The issuer stops only covered uses. An unaffected grant still requires current key and policy status. |
| Scoped decision | [P113](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects) and S040 enforce the named effect. I2-like refusal preserves existing source weight. I3-like withdrawal uses protected issuer input through epoch end, even after grant expiry with the holder offline. Test the [H threshold path](#h-count) without sending matches to the issuer. No sibling search. A correction lifts only its own constraint. |
| Control or policy drift | Stop dependent new uses even with unchanged signed documents. Recheck independence, mandate and consent before resumption. Keep appeal, correction, erasure and permitted historical access available. |

Use [P032 verification contexts](../032-key-delegation-passports.md#shared-verification-operations)
for the independently trusted status inputs. Use five-minute rounds
including empty rounds. Apply the original 15-minute bounds to
retirement and withdrawal separately, charging propagation,
uncertainty and batching to each. Suspend a new use when its required
key, grant or effect evidence is stale. Suspend counting when source
clearance is stale. Expiry of a grant or key verdict alone does not
end an admitted source's influence. Never wait for more traffic
beyond the original deadline.

## Trade-offs

The common public key saves readers a continuity check across names.
A single inference can expose all its signed uses. Bounded erasure
can prevent both malicious reuse and honest recovery. Private checks
can add a network round even when the author already has a grant.
Record the cost of refusing actions as well as the cost of serving them.
A per-ticket check at eligibility reveals redemption even under
a hiding commitment. Both H profiles instead require local round
coverage and withdrawal state whose lifetime is independent of
redemption. Verify this cost for unused tickets too.

In hold profiles [local resolution](#local-resolution) keeps
unrelated users active.
A holder can lose a reply or the use of a slot for the rest of its
window even when nothing was published. Disclose that cost before
preparation and measure it separately from committed actions.

## Failure modes and mitigations

| Failure | Required disposition |
| --- | --- |
| A positive case passes only because the harness supplies forbidden knowledge | Reject the configuration. Keep the synthetic oracle outside every role. |
| A negative case passes by refusing everything | Require the matched positive case before a pass. Document unavailable authority explicitly. |
| A lost decision leaves an owner uncertain | Withhold handoff. Test [local resolution](#local-resolution) under separate authority. Preserve the r2 control and every original cutoff. |
| A new purpose, field, join, authority or clock is essential | Stop. Seek a separately reviewed revision with new views, disclosure, mandate and consent as applicable. Preserve r2 and the act-time basis. |

## Open questions

Can each owner demonstrate [first claim after B](#registration),
[late mute targeting](#mute) and [one private outcome](#commit)
within r2? What loss of usable capacity can hold profiles accept
at Q? Which routes meet the [observer limits](#transport)?
Which reviewed A proof fits the combined budget? Name the resolver
of disputed recovery and the evidence its mandate permits it to inspect.
Keep each question with its affected cells in the review record.

## Acceptance and handoff {#vectors}

Extend the [profile scenarios](nym-personas-and-operation-proofs.md#acceptance)
and [frozen inputs](persona-privacy-baseline.md#vectors). Run the
[four configurations](persona-privacy-hidden-use.md#vectors) separately.
Keep all original controls. Pin initial state, owners, clocks, input order,
single changed fact, role-specific observations, decision, effect count,
erasure and independent readback for each case. Distinguish an expected
outcome from observed evidence. Use the same synthetic traces for later
model and production comparison. NP11 and NP12 stay separate.

| Trace | Discriminating run and expected result |
| --- | --- |
| NP01 | On a synthetic admitted path check three grants on one K independently at two readers. Remove one grant and refuse just its use. Under Alpha reject standing reuse. A synthetic happy path grants no exception to F-01. |
| NP02 | Race one K at two replicas. Accept one claim. For a valid preparation change one holder, entitlement, challenge, binding, ticket or proof half at a time. Reject before the next effect. Matching halves succeed once. Exact retries cannot mint a second result. For both H profiles repeat with an issuer partition and the [round boundary at 120](persona-privacy-hidden-use.md#vectors). Defer on stale coverage. Test a grant hit after release, within the original lease. Run [MI02](private-threshold-counting.md#np-map) and the [H cases MH02 and HC03](hidden-use-counting-experiment.md#np-map). Require inclusion at spend and both offices' coverage at decision time. |
| NP03 | Race enrollments. Check identical holder inputs with distinct signer contributions. Renew at another endpoint before, at and after the original E using the current credential. Refuse either mismatch, an erased input request and rollback of the prior bound. Repeat after two resets and with unknown end. Only a proved horizon passes. Preserve one Whisper source and the protected exclusion control. |
| NP04 | Race Sowa, Zimorodek and direct mode against one rating head. Compare both losing orders to abandonment, including a direct first author. Inject an issuer query and a relay receipt separately. Detect each. Lose the commit reply. Reject preparation as final evidence. A genuine retry before Q recovers one result. Separately test a joint advance under [local resolution](#local-resolution). An uncertain slot has no new rating weight. |
| NP05 | Finalize a direct root and attempt another line as a nym. Refuse. Admit two authorized replies on one grant. Separately race two devices for the last unit. Allow at most one spend. Order a mute immediately before and after commit. No new spend while muted. Compare the other counters after refusal by the last counter and matched abandonment. Decide a later mute with the author offline after Q. Test succession, reset, another thread, early correction and common close. Compare [both mute options](#mute) with the reader-only negative control. Exercise the [decision cutoff](#commit) and [local resolution](#local-resolution). Distinguish a lost allowance from a successful publication. |
| NP06 | Change one target, audience, issuer, action, policy, nonce or final ID. Refuse substitution even with a valid prior ingest receipt. Reject a v4 invitation for reservation before contact. With relay-only consent emit no peer probe. An independently permitted copy preserves detached evidence and adds no weight. |
| NP07 | Withdraw one grant, then separately retire K during renewal. Hold a valid offline verdict at one reader. Delay activation until every old use is fenced. Test the retirement limit at −1, 0 and +1 second. Keep unrelated keys live. A rival claim alone leaves current status intact. Require authenticated dispute authority. A disputed recovery request cannot authorize succession. Test the [round variant](#registration) without treating its new ID as succession. |
| NP08 | Run [HA02](hidden-use-counting-experiment.md#action-reference) on suggestions separately. Keep the following exact-result checks for r1. Compare W1 and W2 on different keys against unrelated holders and control topic Z. With the author offline after grant expiry compare I2 and I3, then correction during and after the epoch. Check the original withdrawal bound on both sides and at equality. Measure sparse and mixed rounds against the predeclared limits. Preserve appeal and unrelated effects. Repeat under both H profiles without an eligibility context index. Reject issuer-visible grouping by subject in the [PSI comparison](persona-privacy-hidden-use.md#withdrawal). Check private exclusion separately from the posting bar. Readers verify the cut at release commit or first emission without source updates. Run MI01, MI03 and MH01 with [HC01, HC02 and HC04](hidden-use-counting-experiment.md#coordination-acceptance). For coordination row two with complete coverage require all three pairs at 299 and only W2 and Z at [300, 301, 899, 900 and 901](hidden-use-counting-experiment.md#boundaries). Withhold the common mandatory cut and require `Deferred` for all three. |
| NP09 | Replay N17 and the [three exact-use cases](#inference). Detect all three G1 failures. For [both H profiles](#hidden-use) test unused versus redeemed tickets and target enumeration with and without a seeded index, including on restore. Separately vary only the effective restriction revision. Reject stale or incomplete checks. Run [HI01](hidden-use-counting-experiment.md#issuer-acceptance) once per configuration. Always test entitlement. When coordination is enabled compare the initial choice, later opt-in and withdrawal against [matched controls](hidden-use-counting-experiment.md#issuer-observations) before, at and after grant expiry. Reject any issuer-visible signal. In HC08 include shared case control, transport, timing, coalitions and a polling reader. Detect a seeded revision jump and any quota response. Run MI04 per purpose, MH03 for disclosure and HC08 for coordination. Check [availability review](private-threshold-counting.md#availability-review) for inference in sparse epochs. Reject the [joint control](private-threshold-counting.md#reference) even when the two individual answers are valid. Compare the issuer observations from HI01 with matched outcomes, threshold changes and final absence separately and together. Exercise every controller pair in r2, including restored logs. Give the counter and final verifier one administrator after enrollment without changing signed policy. Suspend new uses. Compare disclosure at Genesis and in the UI. Reject r1, missing mixed-mode approval and stale consent. Cancel after commit before handoff. No publication or refund. |
| NP10 | Exercise E, M, H, B, Q, U and P at −1, 0 and +1 second, both AU deletion orders and the full Q phase sweep. Pair retired K with a fresh registration after B. Repeat with old and fresh rounds and a reused key. Crash after partial token delivery and restore at Q. Test a proven abort, an uncertain outcome and an already committed unit. Check each local cutoff, unrelated digests and no second debit. Only the two hold profiles may keep the uncertain unit until the exclusive U cutoff. Retain nothing at or beyond U, even if Q equals U. Verify a committed but unpublished line cannot supply a visible edge. A progress statement alone never frees a slot. Verify no private retry after Q, no raw tag or private proof archive, and detection of a seeded leak. For H counting run MI05 and MH04 on both routes. Verify independent review after point erasure and the separate tally cutoff. In HC05, HC06 and HC07 check the first-emission journal, replay and read views for leaks. Repeat the G6 loss and sharing cases independently. |

## Next actions {#handoff}

1. [P112-018](../112-nymosium.md#tracker) owns this review. P015,
   P081 and P104 owners collect evidence with S026, the domain owners,
   P076, P113 and the independent privacy reviewer. Record the
   P112-003 dependency and retain rejected configurations.
2. Require the reviewed P112-017 revision for the selected views
   before promotion. Pin NP01–NP10 per configuration and control.
   Attach the [MI, MH and HC findings](#h-count) applicable to
   the selected H route. Include the joint verdict for combined
   uses and the limits of any simulation.
   Document the reason for every unexecuted comparison. Pass only admitted
   design assumptions, limits and trace expectations to
   [P112-019](nym-personas-and-operation-proofs.md#lean).
3. P112-020 replays the traces against the implementation. P112-021
   independently qualifies the selected public paths. Neither task
   can inherit a runtime result from this document.
