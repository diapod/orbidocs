# Proposal 107: Guardian Powers

Status: **Proposed (Draft)**. Date: **2026-11-29**.
**2026-12-17.** [P076-049 revision 3](076-federation-identity-and-network-selector/service-evidence-baseline.md#revision-3)
retains the [service powers](#service-powers) frozen in D32 and
freezes the separate organization approval rule in D33.
P107-001 and P107-014 remain open.

Based on:

- [Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md):
  the proposed definition `const:def.16` (Key Guardians act under the root's
  custody procedure; their mandate is distinct from those of founders,
  councillors and arbiters), `const:core.2` and `const:core.3` (the core
  changes only through the entrenchment procedure) and Art. III.3–III.6
  (export, exit, fork, quiet node).
- The proposed
  [community self-government amendment](../../normative/40-constitution/en/COMMUNITY-SELF-GOVERNMENT-AMENDMENT.en.md):
  transition point 1 (no obligation based solely on using the technology),
  Test 7 (separate mandates) and Test 8 (a root pack appoints no political
  representative and proves no local adoption).
- [`DIA-ROOT-001` Root Charter](../../normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md)
  §2 (the root governs a technical trust domain), §10 (amendment path) and
  §11 (the production roster is not yet filled).
- [Role-to-IAL Matrix](../../normative/50-constitutional-ops/en/ROLE-TO-IAL-MATRIX.en.md)
  §2 rule 5 (the IAL ceiling depends on the attestation class) and the IAL5
  row, and the
  [attestation mapping](../../normative/50-constitutional-ops/en/ATTESTATION-PROVIDERS.en.md)
  §2–3 (method ceilings; a federation raises one only by a validation
  procedure).
- [P076 §6](076-federation-identity-and-network-selector.md#collective-org-action-decide-then-co-sign)
  (every class of org act gets its own custody purpose),
  [P103](103-electum-decision-and-voting-substrate.md) (Electum),
  [P104](104-post-quantum-cryptographic-migration.md),
  [P105](105-swarm-genesis-founding-ceremony.md) (continuity rule C1–C4,
  genesis ceremony), [P106](106-federation-software-sovereignty.md)
  (repository, conformance policy, emergency floors),
  [P079](079-cross-federation-alliance.md),
  [P013](013-whisper-social-signal-exchange.md) and
  [P084](084-sensorium-web-observation-connector.md).
- Source: design discussion of 2026-11-28 and 2026-11-29 with the project
  owner, who described the Guardians as a dormant circle that intervenes when
  a federation's technical or normative foundation is under threat.

## Executive Summary

Key Guardians sign a federation's root pack. This proposal lets a federation
also declare, inside that pack, a set of extraordinary powers that its
Guardians may use between packs: brakes on a malicious release or a broken
protocol surface, repairs, overlays on selected root fields and, where the
federation wants it, interventions in its own normative documents. The
circle stays dormant until a threat appears; then it decides quickly, under
thresholds that the federation chose and that every joining member saw.

The model is declarative and fail-closed:

1. `guardian/powers` in the root maps each power key to its voting rules. A
   missing effective rule means no power. Service decisions can use
   a declared default unless an exact override disables it.
2. The schema fixes a minimum for each class of power. A brake may start on a
   single key but always expires unless a majority confirms it; root fields
   need a majority of all Guardians; some fields can never be intervened in.
3. An intervention is a signed overlay on the root pack, not a new pack.
   Lasting interventions on root fields are folded into the next pack.
4. Guardians vote through Electum (P103). Each result travels as a
   self-sufficient decision bundle that any node accepts after checking the
   keys, whatever channel delivered it.
5. A ratchet flag lets a federation promise that Guardian powers can only
   narrow. An explicit accession artifact records that a member joined
   knowing the powers.
6. Community rotation of the circle, community selection and the member
   electorate are specified now and enabled in stages.

Everything here is planned; nothing is implemented. Normative amendments
follow this proposal (decision D13).

## Context and Problem Statement

1. **Fact.** The proposed `const:def.16` limits the Guardian mandate to acts
   authorized by the root's custody procedure. `DIA-ROOT-001` §2 describes the
   root as governing a technical trust domain.
2. **Fact.** Amendment Test 8: a valid root pack has technical effects only;
   it appoints no political representative and proves no local adoption.
   Transition point 1 removes force from obligations based solely on using
   the technology.
3. **Fact.** `federation-root.v1` carries custody rules, attestation roots,
   bootstrap data and `policy_ref`. It has no field for Guardian powers, and
   no artifact can change a root's effect between two packs.
4. **Fact.** P106 §5.3 already defines one time-bound emergency act: a
   restrictive floor that expires unless ratified, within 14 days in its
   original text.
5. **Fact.** As first drafted, an `electum-decision-certificate.v1` was not
   self-sufficient: step 3 of the consumer verification in P103 §10 fetched
   the specification, snapshot, closures, ballots, tally and gate outcomes.
   The 2026-11-29 revision of P103 adds self-sufficient decision bundles
   (§10.1) for this proposal.
6. **Fact.** Electum eligibility admits `ial-min` criteria (P103 §5 example),
   and the Role-to-IAL Matrix gates roles by IAL. Whoever assigns IAL
   therefore shapes electorates and role eligibility.
7. **Fact.** P105 §7 continuity: a genesis pack is signed by every Guardian,
   and every later pack meets its predecessor's threshold, which is at least
   a strict majority (C4).

**Problem.** A federation may want its founding circle to act as a reserve
against captured releases, broken protocols or constitutional loopholes. Done
naively, that conflicts with the separation of mandates (Tests 7–8) and with
community self-government: a circle that can rewrite norms by a technical
signature is a hidden sovereign. The powers must therefore be:

- declared in data, visible before joining and accepted by an explicit act;
- bounded by class minima that no federation can loosen;
- time-limited where a minority acts;
- verifiable by every node without trusting the place that published them;
- open to narrowing, and closed to silent widening when the federation says so.

## Proposed Model / Decision

### 1. Scope, layering and terms {#scope}

**This proposal owns:**

- the `guardian/*` and `provisional/*` root fields and their validation;
- the power-key vocabulary, power classes and their minima;
- the provisional-act primitive shared with P106;
- `guardian-intervention.v1` and effective-root evaluation;
- the acceptance pipeline for decision bundles that carry Guardian decisions;
- `federation-accession.v1`;
- the `electorate` custody purpose for member decisions about the circle (§10),
  staged community rotation and the `service-identity` purpose for technical
  credentials (§12);
- Guardian assurance fields.

**It does not own:**

- the threshold vocabulary and decision bundles (P103 §8.1 and §10.1)
  and the organization service rules (P076-052);
- signature suites and key derivation (P104);
- the root schema and loader (P076, P105-005);
- the release repository and conformance policy (P106);
- normative texts, which are amended after this proposal (D13).

| Layer | Component | Responsibility |
| :--- | :--- | :--- |
| L0 | Root fields | `guardian/*`, `provisional/*`, custody rules as data |
| L1 | `guardian-powers-core` (pure) | Class minima, `min-yes`, ratchet comparison, warm-up overrides, compilation of `voting/*` to Electum specs, effective-root evaluation, cooldowns, expiry |
| L1 | `decision-core` (P103) | Tally, gates, bundle verification |
| L2 | Intervention owner | Accepts bundles from any channel, records facts, notifies the operator, serves the effective root to consumers |
| L3 | Genesis UI, Node UI | Render and explain powers at genesis signing (P105 §4) and at accession |

**Terms:**

- *Power key*: a key of `guardian/powers`.
- *Intervention*: an overlay that changes a root field or triggers an action
  between packs, under a power key.
- *Provisional act*: an intervention with a brake effect that starts on a
  low threshold and expires unless confirmed.
- *Lasting effect*: an intervention effect adopted under the key's
  `voting/type`.
- *Effective root*: the active root pack with all active interventions
  applied.

### 2. Root fields {#root-fields}

The revised `federation-root.v1` (P105 D9; D15 here) carries one
`guardian/*` block and one `provisional/*` block. Names follow the hyphen-case
rule: a namespace groups at least two keys of one domain.

| Field | Type and default | Meaning |
| :--- | :--- | :--- |
| `guardian/powers` | map, default `{}` | Power key to power spec (§3–§5); no matching rule or explicit `null` means no power |
| `guardian/powers-ratchet?` | boolean, default `false` | [Ulysses pact](#accession). The circle commits itself and its successors to keeping or narrowing its powers. Once enabled, the ratchet stays on. |
| `guardian/community-rotatable?` | boolean, default `false` | Members may replace the circle (§10); refused by validators until P107-009 is implemented |
| `guardian/term` | days or `null` | Maximum term per seat, counted from the pack that seated the Guardian; expiry opens the selection procedure for that seat |
| `guardian/selection` | `"guardians"` (default), `"community"`, `"nominated-confirmed"` | Who selects new Guardians (§10); the last two are refused until P107-010 is implemented |
| `guardian/min`, `guardian/max` | integers | Bounds on the circle size |
| `guardian/open?` | boolean, default `false` | Whether seats may be added up to `guardian/max`; with `false`, seats are filled only to replace departures |
| `guardian/warm-up` | `{"until": <time>, "overrides": {...}}` or absent | Founding-period overrides of eligible Guardian settings and power specs (§10) |
| `guardian/min-ial` | `"IAL0"`–`"IAL4"` or `null` | Minimum IAL for a Guardian seat (§11) |
| `guardian/ial` | map key-id to `{"level", "method"}` | Level and attestation method the circle checked for each seat (§11) |
| `guardian/ial-class` | `"guardian-circle"` (default) or `"strong"` | Scope of that declaration (§11) |
| `guardian/ial-procedure` | document ref or `null` | Validation procedure that lets a method exceed its default IAL ceiling (§11) |
| `guardian/widening-notice` | days, default 30 | Without the ratchet, delay before a widened power takes effect (§9) |
| `provisional/max-lifetime` | days, default 14 | Cap on every provisional act, here and in P106 |
| `provisional/default-lifetime` | days, default 3 | Lifetime when a Guardian power spec names none; P106 sets 14 days for emergency floors |
| `provisional/default-cooldown` | days, default 7 | Cooldown when a power spec names none |

The two signed top-level members `guardian/root-signing-policy-ref` and
`guardian/root-signing-warm-up` belong to
[P076-044](076-federation-identity-and-network-selector.md#guardian-root-signing-policy).
The shared namespace groups Guardian settings. Neither member is an
intervention power. Read both and the referenced signing rule directly from
the authenticated pack, outside all provisional and lasting overlays.

**Speculation.** The defaults are starting values for review, not measured
optima.

### 3. Power keys {#power-keys}

Four kinds of power key exist:

1. **Root fields without a namespace:** `root/<field>`, for example
   `root/bootstrap-peers`.
2. **Root fields with a namespace:** `root.<namespace>/<name>`. A key
   addresses the root when its namespace is `root` or starts with `root.`, as
   with hierarchical namespaces in Clojure. Custody rules are addressed by
   purpose: `root.custody/software-release`. This power governs changes to
   the rule. The rule itself identifies who may sign release artifacts.
3. **Document roles** without a prefix: `constitution`, `root-charter`.
4. **Actions:**

   | Key | Target | Effect |
   | :--- | :--- | :--- |
   | `release/freeze` | channel or release digest | Updaters refuse to install the target |
   | `release/veto` | release still inside its time lock | Provisionally a hold; as a lasting effect, the release never becomes installable |
   | `release/revoke` | installed or offered release | Stage 1: updaters refuse installation, operators are notified, and the repository is expected to withdraw the target. Stage 2: updaters in automatic mode roll back to a named earlier repository release that satisfies every active floor; nodes in manual mode receive a notice |
   | `service/endorse` | One P076-049 endorsement body | Approve the named subject's issuance under a gated mandate |
   | `service/revoke` | One P076-049 withdrawal body | Approve withdrawal by the original subject under a gated mandate |
   | `service/suspend` | Lineage, node and capability | Stop official reliance across every alias and issuer until all brakes end |
   | `protocol/suspend` | one P106 §5.2 observation on named P051 surfaces | An emergency floor with the effect and limits of P106 §5.3 |

   **Member devices.** P106 invariant 1 holds: a rollback runs only through
   an updater the member left in automatic mode, and installs only an artifact
   that passed the repository's install conditions. No intervention executes
   code on a device.

Exact root-field names follow the revised root schema (P076-BRAND-001,
P105-005). Until it is frozen, the field examples here are illustrative.

#### Service decisions (P107-014) {#service-powers}

[P076-049](076-federation-identity-and-network-selector/service-evidence-baseline.md#mandates)
assigns each capability to explicit attestors. This proposal supplies
the optional Guardian decisions. Changing `root/attestation-roots` or
a directory entry is a distinct constitutive act. Neither that power
nor `service-identity` grants permission to endorse a service.

Resolve one power per action and registered capability. In
`guardian/powers` first look for `service.<capability-id>/<action>`
with the complete literal ID, then `service/<action>` only if the
specific key is **absent**. An explicit `null` disables that action,
including a broader default. No prefix, pattern or alias matching.
Reject unknown actions, duplicate keys and IDs outside the signed
pack profile's [P024 service vocabulary](024-capability-passports-and-network-ledger-delegation.md#service-scope).
Installed modules cannot change how the same pack resolves. Never
combine fields from two specs. A dot inside an ID is literal.

```json
{
  "guardian/powers": {
    "service/endorse": {
      "voting/type": "absolute-majority",
      "voting/quorum": "3/5",
      "voting/deadline": 7
    },
    "service.seed-directory/endorse": {
      "voting/type": "absolute-majority",
      "voting/quorum": 4,
      "voting/deadline": 7
    },
    "service/revoke": {
      "voting/type": "electorate-majority",
      "voting/deadline": 7
    },
    "service/suspend": {
      "voting/provisional": "single",
      "voting/provisional-lifetime": 3,
      "voting/type": "electorate-majority",
      "voting/deadline": 3
    },
    "service.agora.relay/suspend": null
  }
}
```

For five seats the default quorum is three. The Seed Directory
exception requires four participants. Three yes alone would pass
the default and fail the exception. One more abstention satisfies
the exception. A federation can instead require unanimity,
a count or another admitted §5 rule within §4 minima. A `direct`
mandate needs no Guardian approval. A `guardian` mandate requires a
supported non-null approval rule. Reject a pack that leaves a required
rule unavailable, including after a warm-up ends. Suspension is an
independent option on either kind of mandate. Without a matching
mandate row a service power has no target. Existing brakes and
withdrawals retain their effect if the row is later restored.

[P076-052](076-federation-identity-and-network-selector/organization-service-decisions.md#rules)
can require a separate org decision in either case. Reuse P103 §8.1
for both, with independent electorates and class rules. Never resolve
an absent org rule through Guardian defaults or apply an org override
to this map. The org cannot suspend a service by ballot. Only an
explicit P107 brake can do that under these powers.

Compile with P103 §8.1. Bind the verified base pack, effective mandate
digest, resolved power key, action and target in the §7 intervention.
For approval, `target/ref` is the P076-049 act ID. For suspension use
the digest of `[genesis-digest, node-id, capability-id]`. Require
the matching body or coordinates in the review material. Recompute
the target before voting and again before acceptance. Use the exact
action as `effect` (`endorse`, `revoke` or `suspend`).

Set `target/base` to the digest of the JcsV1 array
`[mandate-row, resolved-spec]` in that order, using P076-049 digest
encoding. Use the selected row and complete selected power spec
with §5 defaults applied. The intervention binds the base pack pin.
P103 `decision/target` repeats the target and base. Its `subject`
binds the §7.1 payload digest. Verify the compiled electorate, method,
quorum, deadline and gates against the trusted base. Never accept a
different voting rule supplied by the bundle for the same act.

Check authority at witnessed closure (interim receipt for a brake).
Apply §7.4 disclosure and §8 gates. Recheck at final approval and
service admission. If the base pack or applicable rule changes before
approval completes, start again. A weaker founding vote cannot mature
after its override expires.

Only a final adopted `full` bundle can approve issue or withdrawal.
A service approval permits the named subject to sign the particular
act. It does not publish an endorsement or perform a withdrawal.
Keep the approval outside the pack, verified offline via the signed
`guardian` entry of `decision-refs`. The `organization` entry, if
required, resolves a distinct P103 decision outside the intervention
log. Require a separate service signature set even if
every voter is also a custodian. A suspension acts directly as a
§6 brake. An `interim` bundle can start only that brake. Recheck all
conditions on lift. Never reverse a committed withdrawal by lifting
a suspension or by replacing a power spec.

**Implementation handoff.** P107-014 supplies the
[checked service decision](076-federation-identity-and-network-selector/service-evidence-implementation.md#decision)
and current restriction view to S006. Resolve the expected method,
quorum, adoption rule and gates from the trusted pack independently
of the offered bundle. A timely vote cannot extend the
[attestor's appointment](076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time).
S006 checks the subject at the signed act time even after successful
approval. Use the [S006 requirements](076-federation-identity-and-network-selector/service-evidence-implementation.md#requirements)
for the expected service coordinates. Supply a P107-003 target
example before the full run, including the intervention ID and
payload preimage. Return the checked intervention, compiled rule,
winning specification, gate times and underlying evidence. Repeat
SI07 with real decisions. Only isolated P076-050 tests may substitute
fixed inputs.

For [P076-051 SJ03–SJ04](076-federation-identity-and-network-selector/service-evidence-integration.md#votes)
supply the verifiable bundles, disclosure proofs, witnessed times
and gates separately from service custody. P107-004 also retains the
intervention history and authenticates [coverage for SJ07](076-federation-identity-and-network-selector/service-evidence-integration.md#freshness).
Supply the [signed intervention range](076-federation-identity-and-network-selector/service-evidence-integration.md#status-proof)
for the offline trial. Verify each pending prefix and feed the
[shared evaluation](076-federation-identity-and-network-selector/service-evidence-integration.md#evaluation)
with retained and off-feed evidence. Keep a requested intervention
range pending through restart even before its header arrives.
P107-014 resolves applicable brakes, lifts and cooldowns from those
facts. Check the directory, attestor and service independently.
A receipt for one decision never establishes an empty brake set.
Retain verified restrictions, pending authenticated heads and conflicts
through partial refresh and restart. Without complete, current coverage
withhold positive official use even for direct mandates.

For [SJ03](076-federation-identity-and-network-selector/service-evidence-integration.md#ratification)
compile the charter's nested member rule. Verify its P107-008
snapshot separately from the service org's electorate and require
the witnessed parent tally digest. Supply the P103 receipt and
resolution history for [SJ07](076-federation-identity-and-network-selector/service-evidence-integration.md#split)
and both valid Guardian specifications for SJ09. A service verifier
cannot decide an Electum dispute.

### 4. Power classes and minima {#classes}

The schema fixes a minimum for each class. A federation may set stricter
rules, never laxer ones. The criterion is the direction of effect: a brake
stops something, steering changes it.

| Class | Keys | Provisional stage | Minimum for a lasting effect |
| :--- | :--- | :--- | :--- |
| Protective | `release/freeze`, `release/veto`, `release/revoke` stage 1, `protocol/suspend` | allowed, minimum `single` | majority floor (below) |
| Service brake | `service/suspend` and exact variants | allowed, minimum `single` | majority floor |
| Service approval | `service/endorse`, `service/revoke` and exact variants | never | majority floor |
| Repair | `release/revoke` stage 2 | not allowed | majority floor (below) |
| Constitutive | `root/*` and `root.*/*` on the allowlist below | allowed only as suspension of an entry, never addition or replacement | `electorate-majority` |
| Normative | `constitution`, `root-charter` | not applicable | `single`; the federation decides (D4) |
| Reserved | listed below | none | not intervenable |

**Constitutive allowlist:** bootstrap peers, Seed Directory sources,
attestation roots, the presentation block, and the custody rules for
`software-release`, `conformance-policy`, `conformance-emergency`,
`document-index`, `rebuilders` and `service-identity`.

**Reserved:** `service-mandates`, `organization/powers`,
`federation-service-endorsement-revocations`,
`federation-id`, `genesis-ceremony-id`, `previous-pack-digest`,
the [signed `continuity` selector](105-swarm-genesis-founding-ceremony.md#continuity),
pack version, issue time, signatures and digests, the `federation-root` and
`electorate` custody rules, `rebuilders-custody?` (P106), every
`guardian/*` field, every `provisional/*` field and all four
[P076-048 policy references](076-federation-identity-and-network-selector/nymosium-policy-references.md#references).
Neither suspension nor substitution is allowed, including through a
provisional rule, a namespaced alias or an indirect target override.
Reserved fields change only by a new pack under C1–C4, subject to
the ratchet for `guardian/*` and `provisional/*`.

**`min-yes`.** Every rule reduces to the minimum number of yes votes that can
adopt it in the worst case (P103 §8.1). Validators compare class minima,
ratchet steps and accession summaries through `min-yes`, computed for the
current circle size `N`. Example for a circle of five with quorum `"3/5"`:
`single` gives 1, `absolute-majority` gives 2, `electorate-majority` gives 3,
`unanimous` gives 5. A spec with `voting/default: true` has `min-yes` 1,
whatever its `voting/type` (§5).

**Class minima as `min-yes`.** A minimum is met when the spec's `min-yes` is
at least that of a reference rule:

| Minimum | Reference rule | `min-yes` for `N` = 3, 5, 7 |
| :--- | :--- | :--- |
| `single` | `single` | 1, 1, 1 |
| majority floor | `absolute-majority` with quorum `floor(N/2)+1` | 2, 2, 3 |
| `electorate-majority` | `electorate-majority` | 2, 3, 4 |

A rule name alone is not enough: `absolute-majority` with a quorum of one
would let one Guardian make a brake permanent.

**Inference.** Normative interventions are the only class without a
majority floor. That follows the decision that a federation sets its own
normative procedure (D4); the accession summary shows it prominently (§9).

### 5. Power specs: `voting/*` {#voting}

Each power key maps to a spec:

| Field | Meaning |
| :--- | :--- |
| `voting/type` | Threshold for the lasting effect, in the P103 §8.1 vocabulary |
| `voting/quorum` | Count or fraction string of all Guardians; required for `simple-majority` and `absolute-majority` |
| `voting/deadline` | Days from opening to closure |
| `voting/default` | Outcome when the deadline passes without adoption; default `false` |
| `voting/community-gate` | `"ratify"`, `"veto"` or `null` (§8) |
| `voting/community-gate-deadline` | Days for the community gate |
| `voting/provisional` | Count-based threshold that starts a provisional act (`single`, integer, fraction, `electorate-majority`, `unanimous`); protective, service brake and constitutive keys only |
| `voting/provisional-lifetime` | Days; at most `provisional/max-lifetime` |
| `voting/cooldown` | Days before the same Guardian may start another provisional act on the same target |
| `voting/disclosure-deadline` | Days within which a decision bundle must carry a disclosure receipt (§7.4); schema default 7, cap 30 |

Rules:

1. **Defaults.** `voting/default: true` is admitted only where the class
   minimum for the lasting effect is `single`, which today means the
   normative class. It is lazy consensus, not counted silence: at the
   deadline the decision adopts when at least one `yes` (the initiator's)
   and no valid `no` were cast. It compiles to an alternative adoption
   condition `yes>=1 && no==0` (P103 §8.1).
2. **Provisional thresholds** must be evaluable on admitted ballots before
   closure, so `simple-majority`, `absolute-majority` and `plurality` are
   refused there.
3. **Confirmation time.** `voting/provisional-lifetime` is at least
   `voting/deadline`. Otherwise every brake would expire before its
   confirmation could close, and the cooldown would block a renewal.
4. **Compilation.** `guardian-powers-core` compiles each spec into an
   `electum-decision-spec.v1`: the electorate is the seated circle, secrecy is
   `open-live`, revote is forbidden, the method follows the P103 §8.1
   shorthand, and a community gate becomes an Electum gate decided by a
   nested member decision. The specification's `decision/target` binds the
   target, its base state and the intervention payload digest (§7, P103
   §10.1).

### 6. Provisional acts {#provisional}

One primitive serves P107 brakes and P106 emergency floors (P106 §5.3):

1. **Brake only.** A provisional act may stop, freeze, suspend or withhold.
   It never sets, adds or replaces anything.
2. **Start.** It takes effect at the earliest witnessed time at which its
   interim bundle (P103 §10.1) shows yes ballots meeting
   `voting/provisional`.
3. **Expiry.** It lapses `voting/provisional-lifetime` days after that start,
   unless the full decision adopts it, in which case it becomes a lasting
   effect. If the full decision concludes without adoption earlier, the act
   ends at that closure.
4. **Lifting.** Use the key's full lasting rule. Early certainty
   (P103 §10.1) can close the ballot early. It cannot waive quorum,
   disclosure or a community gate. A service lift needs a final `full`
   bundle. Keep the same service target and `effect`. Require the
   brake's specification digest in `intervention/lifts` instead of
   `null`. Use the current circle and its effective suspension rule.
   Check under §9 that its lasting rule is at least as strict as
   the original, including any member gate. In pre-signing review
   refuse to strand a known lasting brake without a valid lift.
   If a previously unknown brake arrives after a rule change, retain
   it and report any unavailable lift. Neither removing a power nor
   lifting a sibling clears a brake.
5. **Cooldowns.** After an act ends without confirmation, the Guardians
   whose ballots started it wait `voting/cooldown` days before starting
   another on the same target. After a lift by the circle, the cooldown
   applies to every Guardian on that target. Keep the service target
   stable across URL, grant, power-key and base-pack changes.
6. **Composition.** Brakes compose: several active brakes on one target never
   conflict, and the target stays braked while any of them is active.
7. **Never touched.** No provisional act and no intervention restricts
   `local-read`, quiet-node operation, export or exit.

### 7. Interventions {#interventions}

#### 7.1 Overlay artifact

```json
{
  "schema": "guardian-intervention.v1",
  "intervention/id": "meadow-int-2027-0003",
  "federation-id": "meadow-commons",
  "root/pack-digest": "sha256:...",
  "power/key": "release/revoke",
  "target/ref": "release:meadow-node@0.9.5+meadow.1",
  "target/base": "sha256:...",
  "effect": "revoke-stage-1",
  "intervention/lifts": null,
  "decision/bundle": {"schema": "electum-decision-bundle.v1", "...": "..."}
}
```

The bundle's specification binds the digest of the intervention payload,
meaning the artifact without `decision/bundle`. The authority is the bundle;
the overlay states what was decided.

#### 7.2 Effective root

The effective root is the active pack with every active intervention applied
in a deterministic order: by the witnessed closure time of the adopting
decision (for provisional acts, the witnessed interim time), then by the
digest of its specification. Consumers read root fields only through the
effective root.

Under [P076-046](076-federation-identity-and-network-selector.md#distributed-bootstrap),
each directory entry covers all its aliases. Apply the same authority
and validation to the whole group. In the later P076-047 profile this
includes routes discovered through every permitted network. Changing
the network table or initial contacts requires a new signed pack.
Suspension stops new lookups and cached route use on every path. On a
lift recheck the effective URL set, identity and expiry. A retired alias
stays unavailable. A [P110 address update](110-dns-independent-federation-bootstrap.md#distributed-endpoint-discovery)
cannot change or reinstate an entry.

#### 7.3 Continuity rule C5 {#c5}

A lasting intervention on a root field must be folded into the next pack
once it is final, meaning its community gate, if any, has concluded. That
pack either carries the intervened value or cites a decision that lifts the
intervention. A pack never folds an intervention whose gate is still open.
Folding never replaces the gates of the folded power:

- **Gate symmetry.** A pack that changes a field covered by a power key
  requires a decision bundle that satisfies that key whenever the key has a
  community gate or its `min-yes` exceeds the effective pack threshold
  under the predecessor's signing rule (C2), including any applicable
  P076-044 founding threshold. Otherwise a pack signed by a bare majority could
  change a field for which the federation demanded, say, unanimity.
- **Document anchors.** A pack that changes a document anchor cites its
  basis: the competent body's adoption record, or a lasting `constitution` or
  `root-charter` intervention.

Fields outside the map stay under the ordinary custody procedure of the
charter (C1–C4).

For [P105-016 RC05](105-swarm-genesis-founding-ceremony/root-pack-integration.md#c5)
supply the bundle as detached historical evidence. P107-003 binds the
exact change to the authenticated predecessor, field, target, previous
value and effect through §7.1. Derive the required changes from both
signed packs. Also replay §7.4 independently of the diff. Reject an
unchanged field that omits an outstanding final change. Match each
citation by its signed coordinates. Bind a lift to the decision it
ends. No final pack digest enters its own approval.
P107-004 bounds and verifies the evidence, including coverage through
the handoff. Preserve it for replay separately from current status.
Use the ordinary C2 threshold when its quorum is met. Apply the lower
threshold only on a successor relying on the verified founding receipt.
The presence of an optional receipt cannot change the gate for a pack
that already meets ordinary quorum.

For a directory change, check P076-049 before exposing official
status. No intervention on the directory or attestor can alter the
mandate, inject an unapproved service act or discard a withdrawal.
Service approvals bind individual acts. C5 never converts an approval
into a new power or a standing issuer. Preserve active service brakes
across pack changes, including changes to addresses and signers.

#### 7.4 Conflicts without a centre

Nodes receive bundles in different orders, so validity cannot depend on
arrival:

1. Every steering intervention (repair, constitutive set, normative) binds
   `target/base`, the digest of the target state it changes
   (compare-and-swap). Brakes compose instead (§6). Service approvals
   address one act. Match the exact power, `target/ref` and
   `target/base` before comparing competing approvals by rule 2.
   Different service acts under the same mandate do not compete.
   An org vote and a Guardian intervention never compete either.
   A withdrawal of the target endorsement always defeats its use.
2. Of two valid steering interventions on the same base, the one whose
   decision has the earlier witnessed closure wins; equal times fall to the
   lower specification digest. The other is void. Specification digests are
   stable, whereas a bundle's digest changes when receipts are added.
3. A bundle is void unless it carries a disclosure receipt within
   `voting/disclosure-deadline` days of its closure, or of its interim time
   for a provisional act: an inclusion proof in the federation's witnessed
   transparency log (P106 §4), which accepts decision bundles as entries, or
   receipts from
   witnesses outside the deciding circle and the Electum instance. Closure
   witnesses chosen by the initiator do not count. A certificate held back
   and revealed months later therefore changes nothing.
4. Effects run from the bundle's own witnessed times, never from receipt. A
   provisional act that reaches a node late arrives already expired.
5. Procedurally, Guardians keep one pending proposal per target. That rule
   guides honest participants; rules 1–4 decide validity.

### 8. Community gates {#gates}

`voting/community-gate` attaches a member decision to the lasting effect:

| Value | Default without action | Use |
| :--- | :--- | :--- |
| `"ratify"` | silence means not ratified; the intervention lapses | normative changes that need positive consent |
| `"veto"` | silence means no veto; the intervention stands unless members reject it with quorum | technical repairs that should not die of apathy |
| `null` | no member decision | interventions the federation entrusts to the circle alone |

During the gate window the intervention normally takes effect pending
finality. Service approvals and lifts wait for the gate to conclude in
their favor. Reject an act dated before final approval.
Use witnessed gate evidence to check finality at acceptance. A claimed
issue time cannot prove when someone signed. Provisional acts are never
gated. A gate can apply to their confirmation.

A federation may set `voting/community-gate` to `null` on every
enabled key. The circle is then sovereign within
its mapped powers, and members keep only rotation, if enabled, and exit or
fork. This is a legitimate constitution of a federation when members see it
at accession (§9).

### 9. Ratchet, accession and visibility {#accession}

**Ratchet (Ulysses pact).** Odysseus asked his crew to keep him tied to the
mast even if he later ordered them to release him. The Guardians likewise
bind their future decisions so members can rely on the limits they see today.
The signing ceremony groups the affected settings in the
[Ulysses pact review section](105-swarm-genesis-founding-ceremony.md#ulysses-pact-review).

With `guardian/powers-ratchet?: true`, every later pack may only
narrow Guardian powers, and a warm-up may only expire or shorten. A step
narrows when no power becomes easier to use, faster or longer-lasting, and no
member right shrinks. For each key that remains in the map:

- `min-yes` for the lasting effect keeps or rises, and `voting/default` does
  not turn `true`;
- a provisional stage is not added, and an existing one keeps or raises its
  `min-yes`, keeps or shortens its lifetime and keeps or lengthens its
  cooldown;
- the community gate keeps or strengthens (`null` < `"veto"` < `"ratify"`).

For services compare the **resolved** rules for every affected
capability and action, including default, exact, disabled and both
warm-up phases. A lower participation quorum widens the power even
with unchanged `min-yes`. For a method change
require every adopting ballot distribution under the new rule to
adopt under the old one for the same seats. On rotation compile both
rules for the successor's circle size. Treat an unreachable old rule
as incomparable. Do not compare raw vote counts from different sizes.
Deleting a specific restriction can expose a weaker default. Treat
that as widening, even when removing a map key. Adding a gated
capability to a previously idle default also grants influence.
Switching a Guardian-gated act to `direct` removes a Guardian check.
An org vote cannot compensate for this change in the comparison.
The Guardian ratchet does not freeze internal org rules.
If members held a gate, require their prior approval under that gate
for the switch itself. Under the ratchet refuse the loss of that
right. Compare by capability and action even when the subject changes.
A disabled service power cannot be required by a mandate. Test both
sides of each override cutoff. Without the ratchet apply §9 notice to any
permitted widening, including a new default exposed by deletion.
During notice a required approval without an effective rule blocks
the act. Never fall back to direct authority. Under the ratchet refuse
widening and incomparable changes.

Across the block:

- outside the service resolution rule above, removing a key narrows
  and adding one widens and is refused;
- `guardian/community-rotatable?` may turn `true`, never back;
- `guardian/selection` may move toward the members (`"guardians"` →
  `"nominated-confirmed"` → `"community"`), never back;
- `guardian/ial-class` may not turn `"strong"`;
- `provisional/*` caps may only fall, and `guardian/term` may only appear or
  shorten.

The ratchet flag itself cannot be turned off. Cases with no clear direction
are Open Question 5.

[P113](113-federation-accountability-policies-and-delegated-sanction-authority.md#ratchet)
proposes a separate commitment for sanction rules. This ratchet does
not cover those rules. The two commitments must hold independently.
An intervention, warm-up override or delegated revision cannot widen
the other mandate.

**Widening without the ratchet.** A pack that widens any power takes effect
for the widened keys only after the notice period of the previous pack's
`guardian/widening-notice`, counted from the new pack's issue time. Until
then the effective root evaluates those keys under the previous pack, which
the loader retains (P105 §7), and nodes show the pending change to members,
who may withdraw their accession.

**Accession.** Trust in a root is not consent. A member joins by signing:

```json
{
  "schema": "federation-accession.v1",
  "federation-id": "meadow-commons",
  "participant-id": "participant:...",
  "root/pack-digest": "sha256:...",
  "root/continuity": "verified",
  "powers/summary-digest": "sha256:...",
  "powers/summary-version": "guardian-powers-summary.v1",
  "accepted-at": "2027-02-03T10:00:00Z",
  "signature": {"suite": "mldsa87+ed448@v1", "...": "..."}
}
```

- `guardian-powers-core` renders each power in plain words with its
  voting method, participation quorum, `min-yes`, gate, lifetime and
  class. Resolve the service mandates against `guardian/*`, including
  disabled overrides and the post-warm-up rules. Show Guardian
  approval separately from any org vote and service signatures.
  A member signs the digest of the exact summary shown.
- Under the ratchet, an accession stays valid through later packs, because no
  later pack can worsen the member's position. Without the ratchet, a
  widening waits out `guardian/widening-notice` (above); members who stay
  through the notice continue under their accession.
- A signed withdrawal ends the accession. Exit never needs anyone's consent.

### 10. Circle composition and rotation {#rotation}

**Selection.** `guardian/selection` names who fills a seat: the sitting
circle (`"guardians"`, default), the members (`"community"`), or the circle
nominating and the members confirming (`"nominated-confirmed"`). The last two
need the electorate below and are refused by validators until P107-010 is
implemented.

**Term.** When a seat's `guardian/term` expires, the selection procedure
opens for that seat. The Guardian holds over until a successor pack is
installed. Re-selection of the same person is allowed unless the charter
forbids it.

**Warm-up.** `guardian/warm-up` applies its overrides until `until`, for
example a lower threshold while the circle is small. Overrides may not touch
`guardian/powers-ratchet?`, `guardian/warm-up` itself, either P076-044 signing
field, the selected `federation-root` rule or any class minimum.
Under the ratchet, the warm-up can expire or shorten, never extend.

**Electorate (stage 1).** A new custody purpose, `electorate`, signs
`electorate-snapshot.v1` for member decisions about the circle: community
gates, rotation and selection. It is required whenever a power spec names a
community gate or rotation or community selection is enabled; validators
refuse such a root without it. It may be fixed at genesis or added by a later
pack; once present, it is reserved and changes only by a pack, and, once
rotation is enabled, also by a member decision. **Inference.** Capturing this
role captures rotation; the seniority cutoff and activation delay below limit
the damage. P107-008 owns issuance and verification for this federation's
member decisions. P103-001 owns the snapshot format. The authority for an
inter-federation electorate remains open in P103, Open Question 1.

**Electorate (target).** A deterministic electorate computed from a public
log of accession artifacts, with no single signer. It needs an admission rule
that itself has an owner (Open Question 4).

**Community rotation (staged).** With `guardian/community-rotatable?: true`,
continuity rule C2 gains a second branch, C2′: a pack may replace the circle
when its continuity proof (P105 §7) is a decision bundle of a member decision
under a rotation profile. The incoming Guardians sign that pack (C1, C3).
Safeguards:

1. **Seniority cutoff:** only accessions older than a profile-defined period
   before opening count.
2. **Activation delay:** the new circle takes over after a delay.
3. **No brakes against rotation:** the outgoing circle's provisional acts do
   not apply to the rotation decision or its pack.
4. **Holdover:** the outgoing circle stays until the successor pack is
   installed.
5. **Fork backstop:** members who reject the outcome keep exit and fork.

Validators refuse `guardian/community-rotatable?: true` until community
rotation is implemented (P107-009, which needs P103-017 and P107-008). The
ratchet admits the flag later, because turning it on narrows the circle.

### 11. Guardian assurance {#assurance}

- `guardian/min-ial` sets the floor for every seat. `guardian/ial` gives each
  seat, by key-id, a `level` and the `method` the circle checked, named by its
  source class in the attestation mapping, for example
  `{"level": "IAL3", "method": "multisig-audited"}`.
- The method caps the level. Vouching by the circle alone is `multisig-basic`
  (weak, at most IAL2), or `multisig-audited` (strong, at most IAL3) when the
  circle meets that method's audit, diversity and accountability conditions.
  IAL4 needs a method whose ceiling allows it, such as `qualified_signature`,
  or `eid` with an unsealing track. A federation may exceed a default ceiling
  only by naming its validation procedure in `guardian/ial-procedure`
  (mapping §2 rule 4).
- Validators refuse IAL5, a level above its method's ceiling without a
  procedure, a seat below `guardian/min-ial`, an entry for a key outside the
  roster, and a missing entry when `guardian/min-ial` is set.
- By signing a pack that carries `guardian/ial`, each Guardian declares that
  the circle verified every listed seat at the stated level and that the
  seats are held by distinct persons.
- `guardian/ial-class: "guardian-circle"` limits the declaration to the
  Guardian-seat gate. `"strong"` lets it count for other roles as well, at the
  same level and within the same method ceiling. IAL stays a gate, never
  sufficient alone (matrix §2 rule 6). Under the ratchet, a change to
  `"strong"` widens powers and is refused.

**Inference.** A circle may keep its members' civil identities private. That
shields a dormant circle from outside pressure, not from a compromised
insider, since Guardians know each other. It also hides "one person, several
keys" (P105 failure modes), which the distinctness declaration answers. An
unsealing track fits that choice: a seat can reach IAL4 with the identity
sealed rather than published.

**IAL5 does not apply.** It describes software-anchored keys and, by its own
row, satisfies no real-world identity requirement.

### 12. Boundary: identities issued under federation authority {#identities}

[P112](112-nymosium.md#mandates) follows this separation. Guardians
can review the federation's choice of continuity provider, nym issuer
and independent reviewers. Root signing and interventions grant none
of these roles. The Alpha profile can use an independently admitted
provider without deciding P107-013.

No `guardian/powers` action adjudicates a participant. A future
[P113 ratification](113-federation-accountability-policies-and-delegated-sanction-authority.md#voting)
by Guardians needs a separate mandate and a private decision under
the applicable procedure. A pending vote has no sanction effect.
The intervention publication and provisional-action rules do not apply.

Guardians assign no IAL to other identities:

1. **People** in a federation without external providers are attested by
   methods of the attestation mapping, for example `multisig-audited`
   vouching by members. Guardians may vouch like any member, within the
   method's ceiling, but their office assigns no level. The root's attestation
   roots (`attestation_roots[]` in today's v1, P076) anchor the federation's
   own issuing authority; changing them is a constitutive act under §4.
   P076 defines no custody purpose for IAL issuance. P107-013 records the
   open question of how a federation-run provider would prove issuing authority.
2. **Technical identities** use a separate axis. A future
   `federation-service-credential.v1`, issued under the `service-identity`
   custody purpose, names an accountable operator, a service scope, an expiry
   and a revocation path, and is visibly marked. It never counts as a person:
   no ballot, no quorum unit, no IAL-gated role. **Inference.** Arbitrary IAL
   from the circle would let it mint voters, including for decisions about
   its own rotation.

Routine issuance would also contradict dormancy: the circle stays at the root
of the delegation tree, not at its leaves.

### 13. Location-independent decisions {#location}

**Principle.** A decision's validity depends on its verifiable record, not on
the place that announced it. Removing the record from any place does not
annul it; every verified copy is an announcement.

**Channels.** A node accepts a Guardian decision bundle from any of:

- Artifact Delivery or INAC from a node that may send to it;
- a message attachment from a contact who may message it;
- the update client, which queries interventions before every installation;
- Seed Directory entries carrying signed org acts (P105 §8.2);
- Sensorium Web (P084), when it finds an encoded envelope embedded in a web
  page, in the spirit of Whisper (P013).

The channel never adds authority.

**Pipeline.**

1. Parse strictly as data, within a size limit.
2. Prefilter cheaply before signature verification: the federation is one the
   node is bound to, and the ballot, snapshot-authority and certifier key-ids
   belong to sets the node can resolve.
3. Verify the bundle (P103 §10.1), with keys judged as of the decision's
   closure against the effective root at that time. The bundle is a family
   profile under the
   [P032 shared verification contract](032-key-delegation-passports.md#shared-verification-operations):
   no silent lookup, bounded work, and the expected authority comes from the
   effective root, never from the bundle itself.
4. Check disclosure, base state and conflicts (§7.4).
5. Apply the effect to the effective root, record the bundle as a fact with
   its provenance, and notify the operator once per bundle.

Key the decision by its specification digest. Merge additional receipts.
An `interim` observation must not consume the transition to `full`.
Recompute the effect on final evidence, including rejection, gate
failure or expiry. A late interim copy cannot revive a closed brake.
Replaying the same evidence produces no second effect or notification.
Forwarding a bundle to others is opt-in, because forwarding reveals
membership.

**Revocation.** A Guardian key is revoked either by a self-revocation made
with the key itself, prepared at genesis and stored offline with the backup,
or by a new pack that removes the key. A revocation takes effect from its own
witnessed time. It reaches back to an earlier `compromised-since` only when a
circle decision under the majority floor confirms that date; otherwise a
thief holding the key could void past decisions by backdating. Reaching back
voids a decision only where its outcome depends on ballots of the revoked
key: the decision is recounted without them. Revocations travel through the
same channels with priority. **Inference.** A node that never receives a
revocation accepts decisions signed with a stolen key; multiple channels and
pre-installation queries narrow that window.

**Limit.** Location independence defeats deletion, not withholding. A node cut
off from every channel cannot learn of a decision.

### 14. Guardian keys {#keys}

Every signature made with a Guardian key, on a root pack or anything else,
uses the composite suite `mldsa87+slhdsa-sha2-256s@v1` defined by P104:
ML-DSA-87 and SLH-DSA-SHA2-256s both verify over the family's signed bytes
under the composite context of [P104 §7.2](104-post-quantum-cryptographic-migration.md#72-composite-records).
One Guardian ballot therefore carries about 34 KB of raw signatures.
Custody rules declare their suite as data (`custody/suite`), and the schema
fixes the minimum: the `federation-root` rule and every rule held by Guardian
keys require this suite (P104). Each Guardian key is identified by the
`key_id` of its immutable descriptor, and the root pack carries every
authorized key's full descriptor, so it verifies without lookup (P104 §7.6).
The supported roster for a root pack is bounded by the composition that
P105 and P104-019 qualify through installation and restore. Intervention
bundles have their own admission size limit (P107-004).
The circle's mutable facts, such as seats and IAL, live in the root, never in
a descriptor.

**Cold keys and speed.** Guardian keys live in cold profiles (P105 §2). A
ballot is signed there, carried out on removable media and submitted to any
Electum instance, including one run by a Guardian's ordinary node. A brake is
therefore only as fast as the quickest Guardian can reach a cold profile. A
federation that wants brakes within hours needs single-key brakes and
Guardians able to act within hours; the charter may say so.

### 15. Example: `orbiplex-main` {#orbiplex-main}

A proposed map for the DIA federation, conservative with one normative
power. It needs the normative edits of D13 before adoption.

```json
{
  "guardian/powers": {
    "release/freeze":  {"voting/provisional": "single",
                        "voting/type": "absolute-majority",
                        "voting/quorum": "2/3", "voting/deadline": 3},
    "release/veto":    {"voting/provisional": "single",
                        "voting/type": "absolute-majority",
                        "voting/quorum": "2/3", "voting/deadline": 3},
    "release/revoke":  {"voting/provisional": "single",
                        "voting/type": "absolute-majority",
                        "voting/quorum": "2/3", "voting/deadline": 3},
    "protocol/suspend": {"voting/provisional": 2,
                         "voting/provisional-lifetime": 14,
                         "voting/type": "absolute-majority",
                         "voting/quorum": "2/3", "voting/deadline": 7},
    "root.custody/software-release":
                       {"voting/provisional": "single",
                        "voting/provisional-lifetime": 7,
                        "voting/type": "electorate-majority",
                        "voting/deadline": 7},
    "root/attestation-roots":
                       {"voting/provisional": "single",
                        "voting/provisional-lifetime": 7,
                        "voting/type": "electorate-majority",
                        "voting/deadline": 7},
    "constitution":    {"voting/type": "unanimous",
                        "voting/deadline": 14,
                        "voting/community-gate": "ratify",
                        "voting/community-gate-deadline": 60}
  },
  "guardian/powers-ratchet?": true,
  "guardian/ial-class": "guardian-circle"
}
```

Its `constitution` gate requires an `electorate` custody rule in the same
root (§10). The `constitution` power never reaches the core: `const:core.2`
reserves core changes to the entrenchment procedure
(`dia-entrenched-core.v1`, P103 §11).
Validators cannot recognize core clauses in a text, so this limit is
normative and procedural, not technical.

### 16. Relationship to existing components {#relations}

| Component | Relationship |
| :--- | :--- |
| P076 / S041 | Owns root admission and the P076-049 service mandates. Receives `guardian/*`, `provisional/*`, the `electorate` and `service-identity` purposes, `custody/suite` and P107-014 decisions. |
| P103 | Executes Guardian and member decisions; owns the threshold vocabulary, decision bundles, interim bundles and early certainty |
| P104 | Owns the Guardian suite, custody-suite minima and key derivation |
| P105 | Continuity C1–C4 gains C2′ (§10) and C5 (§7.3); the genesis UI renders powers for signing; the document index and continuity proofs |
| P106 | Shares the provisional primitive; `release/*` acts on the repository; the updater queries interventions before installation |
| P051 | Surfaces targeted by `protocol/suspend`; adjudication and appeal |
| P079 | Interventions never cross federations; an alliance may carry bundles, never authority |
| P013 / P084 | Additional carriers of encoded bundles |
| Role-to-IAL Matrix | Gains a *Key Guardian* row after this proposal (D13) |

### 17. Scenario: a malicious release in Meadow Commons {#scenario}

Meadow's circle is Alice, Bob and Carol. Its map grants `release/revoke` with
`voting/provisional: "single"`, `absolute-majority` with quorum `"2/3"` and a
three-day deadline.

```mermaid
sequenceDiagram
    participant A as Alice (Guardian)
    participant E as Electum instance
    participant W as Witness
    participant U as Member updaters
    participant B as Bob and Carol
    A->>E: spec for release/revoke + yes ballot
    E->>W: interim ballot set
    W-->>E: receipt
    E-->>A: interim bundle (1 yes, witnessed)
    A->>U: bundle via update client, AD, Seed Directory
    U->>U: verify, stop installation of 0.9.5+meadow.1
    U-->>U: notify operators
    B->>E: yes ballots
    E->>W: closure
    W-->>E: co-signature
    E-->>U: full bundle: adopted, stage 2 rollback to 0.9.4+meadow.3
    U->>U: roll back where installed, then record facts
```

1. Release `0.9.5+meadow.1` reproduces faithfully from a poisoned patch, so
   rebuilders attest it. Its time lock expires, and the first rollout cohort
   installs it.
2. Alice notices the payload's behaviour and starts a provisional
   `release/revoke`. Her single ballot and a witness receipt form an interim
   bundle.
3. Updaters of later cohorts query interventions before installing, receive
   the bundle by any channel, verify Alice's key as of that time, and refuse
   the release. Operators see why.
4. Bob and Carol confirm within the deadline. The full bundle adopts stage 2:
   first-cohort nodes in automatic mode roll back to `0.9.4+meadow.3`, which
   satisfies every active floor; nodes in manual mode receive a notice.
5. Had Bob and Carol not confirmed, the brake would have lapsed after three
   days, and Alice would wait seven days before braking the same target
   again.

**Normative variant.** A loophole in Meadow's constitution is being exploited.
The map grants `constitution` with `unanimous` and a `"ratify"` gate of 60
days. All three Guardians adopt a corrected text; it is in force at once, and
members ratify it within 60 days or it lapses. Once ratified, the next pack
folds the new anchor in, citing that bundle as its basis (C5).

## Invariants

1. Require an effective rule in `guardian/powers`. For services apply
   [exact override before default](#service-powers). A matching `null`
   always disables the action.
2. No power spec is laxer than its class minimum.
3. Reserved fields are never intervened in.
4. A provisional act only brakes, always expires unless confirmed, and lasts
   at least as long as its confirmation window.
5. No intervention restricts `local-read`, quiet-node operation, export or
   exit.
6. Interventions are overlays; a lasting root-field intervention is folded
   into the next pack, and folding never bypasses the folded power's gates.
7. Validity never depends on arrival order: compare-and-swap on the target
   base, then witnessed closure time, then specification digest; brakes
   compose.
8. A decision bundle without a timely disclosure receipt is void; effects run
   from the bundle's witnessed times, not from receipt.
9. A channel never confers authority; a verified bundle is accepted from any
   channel.
10. Under the ratchet, powers only narrow, and the ratchet cannot be removed.
11. Joining requires an explicit accession over the exact powers summary;
    without the ratchet, a widening waits out a notice period during which
    members may withdraw.
12. Guardians assign no IAL outside their own seats; technical identities
    never count as persons.
13. Every Guardian-key signature uses the mandatory composite suite.
14. A key revocation takes effect from its witnessed time and reaches back
    only to a `compromised-since` that the circle confirmed.
15. Class minima are checked as `min-yes` for the current circle, never by
    rule name.

## Trade-offs

### Decision record {#decision-record}

Status: accepted for this draft. Date: 2026-11-29. Context: the problem
statement above and the design discussion of 2026-11-28/29. D1–D23 were
decided by the project owner. D24–D31 were proposed by this draft and accepted
by the project owner on 2026-11-29, D24 in its broader variant.
D32 was proposed on 2026-12-16 and frozen for
[P076-049 revision 1](076-federation-identity-and-network-selector/service-evidence-baseline.md#revision-1)
on 2026-12-17. Revision 2 preserves D32. It applies D2 after
resolving any explicit service default and exact override. Each
federation chooses its own rules within that contract.
D33 was frozen on 2026-12-17 with P076-049 revision 3. Only a
signed successor pack can change the [organization voting rules](076-federation-identity-and-network-selector/organization-service-decisions.md#rules).
D32 remains unchanged.

| ID | Decision | Options considered | Consequences |
|---|---|---|---|
| D1 | Guardians may hold extraordinary powers declared in the root pack | technical custody only; powers in the charter text | the founding circle can act as a reserve; powers become data that nodes evaluate and members see |
| D2 | `guardian/powers` map; missing key means no power; addressing by `root/`, `root.<ns>/`, document roles and action keys | enumerated fixed powers | fail-closed and extensible; validators need an allowlist and a reserved list |
| D3 | Ratchet flag: narrowing only, irreversible | no ratchet; reversible flag | a credible promise to members; mistakes in the narrowing direction cannot be undone except by a new federation |
| D4 | Class minima fixed in the schema; normative minimum `single` | uniform majority; federation sets all minima | federations govern their own norms; brakes cannot become permanent rule by a minority |
| D5 | Interventions are overlays, folded into the next pack (C5) | every intervention a new pack; hybrid | C2 and C4 stay intact; clients evaluate an effective root |
| D6 | `voting/default: true` only where the lasting minimum is `single`, with lazy consensus | remove `true`; full freedom | silence never adopts a majority-class effect; see note below |
| D7 | Provisional limits set by the federation, with defaults and root-configurable caps | fixed in the schema; no limits | autonomy with finite brakes |
| D8 | `release/freeze`, `release/veto`, two-stage `release/revoke`, with provisional stages | brakes only; no release powers | fastest response to malware; Guardians still never sign releases |
| D9 | Community rotation C2′, specified now, enabled in stages | social commitment and fork; immediate; with Guardian veto | the semantics are fixed early; validators refuse the flag until the infrastructure exists |
| D10 | Electorate signed by a reserved `electorate` purpose first, a deterministic accession log later | the circle itself; log only | rotation is not hollow; a new role to protect |
| D11 | Explicit `federation-accession.v1` | node binding as consent; off-protocol | consistent with transition point 1; gives an electorate and proof of consent |
| D12 | `guardian/selection` with three values, default `"guardians"`, the others gated | single fixed procedure | federations choose between continuity and legitimacy |
| D13 | Normative edits follow this proposal | edit now; DIA uses no normative power | a short, visible inconsistency between this draft and Test 8 |
| D14 | `orbiplex-main` map: conservative, plus `constitution` with unanimity and a 60-day ratification gate | technical only; lower thresholds | realizes the reserve for DIA; core stays with entrenchment |
| D15 | Root fields in namespaced hyphen-case, delivered as a revision of v1 before its freeze | v2 next to v1 | one format, no dual reader; v1 freezes with the first production pack |
| D16 | Threshold shorthand compiled to Electum fields; no `"0.5"` spelling; separate proposal | replacement of Electum fields; extend P105 | one vocabulary everywhere; equivalence vectors to maintain |
| D17 | `voting/community-gate` with `"ratify"`, `"veto"` or `null`; a lift by the circle starts a target-wide cooldown | boolean approval; per-Guardian cooldown only | both consent styles available; no rotating minority brakes |
| D18 | Location-independent bundles in full and certified forms; compare-and-swap conflicts; disclosure deadline; revocation reaches back only to `compromised-since` | fetch from an official place; first received wins; no deadline; revocation voids everything | deletion cannot deny a result; nodes converge; ambush certificates fail; refined by D29 and D30 |
| D19 | `guardian/min-ial`, per-seat `guardian/ial`, `guardian/ial-class` | no IAL; fixed IAL4 | federations choose assurance and privacy; the class keeps the declaration local unless chosen otherwise; method ceilings of the attestation mapping apply |
| D20 | Technical identities on a separate axis; people through `attestation_roots[]` | Guardian power to assign IAL | no Sybil capacity in the circle; refined in §12: people are attested by methods of the attestation mapping, anchored by the attestation roots |
| D21 | Guardian suite ML-DSA-87 + SLH-DSA-SHA2-256s for every Guardian-key signature; custody suites per rule with minima | classical; ML-DSA only; one suite for all rules | hash-based hedge on the trust anchor; about 34 KB per Guardian signature |
| D22 | One pending proposal per target as a procedural rule | none | fewer conflicts among honest Guardians; validity rests on D18 |
| D23 | `rebuilders-custody?` selects how rebuilders are appointed (P106) | one fixed mode | separation of duties where a federation wants it |
| D24 | Gate symmetry for packs whenever a key has a community gate or a `min-yes` above the pack threshold; basis citation for document anchors (§7.3) | packs bypass gates; symmetry for gated keys only | closes the route of changing a gated or stricter field by an ordinary pack; the map then also constrains ordinary custody, but only where the federation wrote a stricter rule |
| D25 | Provisional stage on constitutive keys limited to suspending an entry | no provisional stage; any change | a stolen release key or attestation root can be cut off at once without letting a minority install replacements |
| D26 | Provisional start at the earliest witnessed time of an interim bundle | start at full closure | brakes act within minutes; needs interim bundles in P103 |
| D27 | Early certainty closes a decision once the outcome cannot change | always wait for the deadline | immediate lifts and confirmations in small circles |
| D28 | Class minima defined as `min-yes` against reference rules | rule names | a low quorum cannot turn a majority rule into a single-key rule |
| D29 | Disclosure receipts from the transparency log or outside witnesses, not from closure witnesses | any witness receipt | colluding closure witnesses cannot enable an ambush |
| D30 | Self-revocation of Guardian keys; reach-back only with circle confirmation and only for decisions that depend on the revoked ballots | any revocation reaches back to its declared date | a thief cannot void past decisions; a holder can cut off a lost key at once |
| D31 | Without the ratchet, widened powers wait out `guardian/widening-notice` | re-accession of every member | members get notice and an exit window that nodes can enforce |
| D32 | [Per-service powers](#service-powers), independent approval, suspension and signing | infer a vote from a custody threshold or from changing the attestor list | federations choose participation and adoption per operation. Supported mandates require separate verification in P076-049. |
| D33 | Reserve `organization/powers` to signed packs. Resolve only the Guardian part of the approval set in P107. | Merge electorates or reuse the intervention log for internal decisions | A second ballot cannot waive a community gate, supply custody or change C5. |

**Note on D6.** The decision admitted `true` in "classes whose minimum is
`single`". Once brakes need a majority to become lasting (§4), only the
normative class keeps a `single` minimum for a lasting effect. The protective
class gets its single-key speed from the provisional stage instead.

### Further trade-offs

- **Overlays.** Fast and reversible, but every consumer must read the
  effective root, and caches must expire with interventions.
- **Composite suite.** A hash-based hedge for the trust anchor costs about
  34 KB per Guardian signature and seconds of signing time.
- **Disclosure receipts.** They defeat ambush certificates and backdating, at
  the cost of depending on the transparency log or on at least one reachable
  outside witness.
- **Accession.** Real consent and a real electorate, at the cost of one more
  signed act and a summary format to keep stable.
- **Normative class.** Federation autonomy over its norms, at the cost of a
  minority being able to change norms where a federation allows it.

## Failure Modes and Mitigations

| Failure | Effect | Mitigation |
| :--- | :--- | :--- |
| One Guardian key stolen | Brakes abused | Brakes expire; cooldowns; a lift starts a target-wide cooldown; self-revocation from the offline backup |
| Thief backdates a revocation | Past decisions voided | Reach-back only with circle confirmation; recount without the revoked ballots |
| No Guardian reaches a cold profile in time | Brake delayed | Single-key brakes; several Guardians; readiness expectations in the charter |
| Closure witnesses collude in an ambush | Retroactive change | Disclosure receipts only from the log or outside witnesses |
| Minority chains brakes on one target | Prolonged blockage | Per-Guardian cooldown; target-wide cooldown after a lift; cap from `provisional/max-lifetime` |
| Circle captured | Hostile interventions | Class minima; reserved fields; community gates; rotation once enabled; exit and fork |
| Ambush certificate revealed late | Retroactive change | Disclosure deadline with a disclosure receipt; effects from the bundle's times; compare-and-swap |
| Conflicting interventions reach nodes in different orders | Divergent effective roots | Deterministic validity: base, witnessed closure time, specification digest |
| Official publication point deleted | Result denied | Self-sufficient bundles; any channel; fact log with provenance |
| Node eclipsed | Missed brake | Several channels; pre-installation query; offline import of bundles |
| Gated or stricter change routed through an ordinary pack | Gate or threshold bypassed | Gate symmetry for gated keys and keys stricter than the pack threshold; basis citation (C5) |
| Circle mints voters | Rotation captured | No IAL assignment outside seats; technical identities never count |
| `electorate` role captured | Rotation steered | Reserved, under the ratchet; seniority cutoff; activation delay; target: deterministic log |
| Junk bundles flood a node | CPU exhaustion | Size limit; prefilter before verification |
| Federation sets every gate to `null` | Members cannot review interventions | Shown at accession; ratchet; exit and fork |
| Normative intervention touches the core | Core changed outside entrenchment | `const:core.2`; profile `dia-entrenched-core.v1`; procedural review |

## Open Questions

1. **Numeric defaults.** Are 14, 3 and 7 days right for `provisional/*`, and
   7 and 30 days for the disclosure deadline? Which seniority cutoff and
   activation delay should rotation profiles use?
2. **Allowlist names.** The constitutive allowlist uses semantic categories
   until the revised root schema freezes its field names.
3. **Witness independence.** Which witnesses count for disclosure receipts:
   any node, nodes of the federation, or endorsed witnesses only?
4. **Admission rule.** Who owns the rule that admits accessions into the
   deterministic electorate log?
5. **Ambiguous ratchet steps.** Does a longer `voting/deadline`, a larger
   `guardian/max` or `guardian/open?: true` narrow or widen powers? A longer
   deadline gives the circle more time to reach a threshold and the community
   more time to notice; more seats spread power and also add keys.

## Next Actions

1. Contribute the `guardian/*` and `provisional/*` blocks, the `electorate`
   and `service-identity` purposes and the suite constraints to the shared
   P105-005 root revision. P107-001 owns their contract and fixtures.
2. Freeze the threshold shorthand, decision bundles, interim bundles and early
   certainty in P103, then build `guardian-powers-core` with class minima,
   `min-yes` and the ratchet comparator.
3. Freeze `guardian-intervention.v1` and effective-root evaluation; add the
   pre-installation query to the P106 updater.
4. Render powers in the genesis UI and in the accession flow.
5. Propose the normative package: `const:def.16`, Test 8, a reserve-power
   provision, the location-independence principle and the *Key Guardian* row
   of the Role-to-IAL Matrix.

## Implementation Tracker

All rows are planned. Documentary adoption is not runtime completion.

**P107-001 root acceptance.** Extend the common P105-005 inputs in
separate [combined fixtures](105-swarm-genesis-founding-ceremony/root-pack-integration.md#nulls).
Include both purposes in the canonical schema, Node mirror, ceremony
verifier and loader.
Apply the following cases at the layer that owns the constraint.

- Reject a second `electorate` or `service-identity` rule anywhere
  in the pack. Preserve explicit null in fields that permit it. Compare
  an omitted exact service key with a null mask in both phases. Never
  serialize resolved defaults back into the signed content.
- A pack with no community gate, rotation or community selection may omit
  both purposes. Adding a `ratify` or `veto` gate requires an `electorate`
  rule in that pack. A pack with the rule passes this check. Substituting
  `service-identity` for it fails. Until P107-009 or P107-010 implements
  its feature, the loader refuses the corresponding rotation or selection
  setting even with a valid `electorate` rule.
- A pack may carry `service-identity` on its own alongside the federation's
  root rule, or together with `electorate`. In the combined fixture, use
  different signing rosters and check that the verifier resolves the declared
  roster, threshold and suite for each purpose. Apply the §14 suite floor
  wherever Guardian keys hold a rule.
- Attempt to change the signing-policy reference, its roster or threshold,
  or the signing cutoff via a lasting power, a provisional power and general
  `guardian/warm-up` overrides. Refuse all three routes. A change to the
  attestation roster leaves the successor signing roster and quorum intact.
- For each P076-048 key refuse an intervention to add, suspend,
  replace or remove it. Repeat under a provisional rule. Compare
  the unchanged policy set against [NR03](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance).
- With [SE03–SE05](076-federation-identity-and-network-selector/service-evidence-baseline.md#acceptance)
  compare two policies differing only in the directory quorum.
  Keep the voter choices fixed. Recreate each affected pack pin,
  act, ballot and signature for its own base. Replaying a signed
  decision across those bases must fail. Reject intervention keys
  for the mandate table or the withdrawal log. Check disabled actions
  before and after the founding overrides expire.
- The power-map validator refuses `root.custody/electorate` as reserved and
  accepts `root.custody/service-identity` only under the constitutive
  constraints in §4. P107-008 and P107-012 exercise the respective signed
  artifacts once their consumers exist.

| ID | Task | Status | Depends on | Acceptance / owners |
|---|---|---|---|---|
| P107-001 | Guardian fields and custody rules in the shared root revision | todo | [P105-005 common schema](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#handoff) including the P076-BRAND-001 shape. The combined profile also requires P076-049 r3. | Deliver the root acceptance cases above for `electorate`, `service-identity` and `custody/suite`. Validate `guardian/*` and `provisional/*` against golden vectors for class minima as `min-yes`, reserved fields including all four P076-048 references, the allowlist, ratchet steps, widening notice, IAL method ceilings and `guardian/ial-procedure`. Include service keys, reserved mandates, org rules and withdrawals, missing gates, exact overrides and both warm-up phases in the combined pack inputs. Supply the singleton and null cases to RC02 and RC04. |
| P107-002 | `guardian-powers-core` | todo | P107-001; P103-016 | Pure library: `min-yes`, class checks, ratchet comparison, warm-up overrides, compilation of power specs to Electum specs, accession summary rendering; cross-language vectors |
| P107-003 | Interventions and effective root | todo | P107-002; P103-017 | `guardian-intervention.v1`; overlay evaluation order; compare-and-swap for steering effects and composition of brakes; expiry, lifts and cooldowns; disclosure receipts from the log or outside witnesses; C5 folding of final interventions only, with gate symmetry and basis citation. Publish a service target and payload digest example for SI07 independently of the full implementation. Deliver typed target and lift fixtures for [RC05](#c5) before D9. |
| P107-004 | Bundle acceptance pipeline | todo | P107-003 | Strict parsing, size limits, prefilter, as-of key verification, disclosure check, idempotent fact log with provenance, one notification per bundle; carriers AD, INAC, contact attachments, updater, Seed Directory, Sensorium Web envelope; opt-in forwarding. Supply signed intervention ranges, empty refreshes and rewritten-prefix refusals per required source for SJ07. Preserve final evidence and cooldowns on restore. Supply historical C5 coverage and measured offline bundle bounds to RC05 and RC10. |
| P107-005 | Pre-installation intervention query | todo | P107-004; P106-004 | Connect the P107-004 intervention pipeline to the P106-004 updater's final check for both fetched and offline-imported releases. Exercise late and expired bundles through installation. Refuse a target under an active freeze, veto or revocation and honour rollback instructions above active floors. |
| P107-006 | Guardian key revocation | todo | P107-004 | Self-revocation prepared at genesis and kept with the offline backup; revocation by pack; effect from the witnessed time; reach-back only after circle confirmation, voiding only decisions whose outcome depends on the revoked ballots; priority propagation; tests for backdated revocations and forgeries |
| P107-007 | Accession | todo | P107-002 | `federation-accession.v1`, summary format, withdrawal, re-accession or exit window on widening without the ratchet; Node UI flow. Resolve P076-049 r3 service gates against the actual mandates in the signed summary. Test a quorum-only change and a disabled exact override. |
| P107-008 | Electorate purpose, stage 1 | todo | P107-001; P103-001; P107-007 (accession and withdrawal contract) | For a member decision about the circle, derive eligibility from accessions and verify the decision-bound `electorate-snapshot.v1` against the federation's `electorate` rule. Exclude a membership withdrawn before the snapshot cutoff. Accept a snapshot meeting its threshold and suite. Refuse an under-threshold snapshot or one signed solely by keys authorized for a different purpose. Deliver the nine-member SJ03 control and a stale snapshot to P107-014. |
| P107-009 | Community rotation C2′ | deferred | P107-008; P103-017 | Rotation profile with seniority cutoff, activation delay, no brakes against rotation, holdover and continuity proof by decision bundle in the loader. Refuse activation without `electorate`. Own the positive D12 decision path. RC03 requires refusal while disabled. |
| P107-010 | Community and nominated selection | deferred | P107-008 | Exercise both `"community"` and `"nominated-confirmed"` selection procedures with a valid `electorate` rule and refuse each setting without it. |
| P107-011 | Normative alignment | todo | review of this proposal | Amendment drafts for `const:def.16`, Test 8, reserve powers, location independence, the *Key Guardian* matrix row; `DIA-ROOT-001` §10 path for the `orbiplex-main` map |
| P107-012 | Technical identities | deferred | P107-001 | Verify a scoped `federation-service-credential.v1` carrying the §12 operator, expiry and revocation path under the issuing federation's `service-identity` rule. Refuse issuance without that rule, signatures confined to another purpose, and use after expiry or revocation. Show that even a valid credential confers no vote, quorum unit or IAL-gated role. |
| P107-013 | Resolve federation-run IAL provider authority (§12) | deferred | P076 §6, D20 and attestation mapping | P107 and P076 document how a verifier establishes the provider's authority and method ceiling. If a new org custody purpose is needed, assign its artifact consumer and open a versioned root-schema task with signed acceptance and refusal vectors before admitting it. Until then the schema grants no IAL-issuing authority through `electorate` or `service-identity`. |
| P107-014 | Resolve [service powers](#service-powers) and verify decisions | todo | P076-049 r3, P107-001/002/003/004, P103-016/017/018, P107-008 for member gates | Deliver [verified decision facts](076-federation-identity-and-network-selector/service-evidence-implementation.md#decision) and brakes to P076-051. Repeat SI07 with real bundles, including receipt variants and the independent Guardian winner in SI10. Pair a timely approval with a service act at the exclusive appointment end and require refusal under SI04. Run [SE03–SE07](076-federation-identity-and-network-selector/service-evidence-baseline.md#acceptance) including missing quorum, changed target, stale override, null masking, ratchet, cooldown and aliased sources. Reject unsupported modes at admission. Bind the compiled spec and both target digests. Exercise interim-to-full progression, a gate spanning the cutoff and a lift short of participation quorum. Supply SJ03–SJ04 and SJ07–SJ09 with real bundles, nested ratification tied to the tally, signed ranges, contests through resolution or expiry and alternate Guardian decisions. Supply Guardian-only and dual approval fixtures to P076-052. OA05 and OA08 must reject cross-role substitution, intervention on org rules and ratchet bypass. |
