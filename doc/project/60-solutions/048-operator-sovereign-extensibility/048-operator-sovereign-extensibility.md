# Operator-Sovereign Extensibility

Based on:

- `doc/project/40-proposals/085-operator-sovereign-extensibility-and-experiment-packages.md`
- `doc/project/40-proposals/049-json-e-middleware-transformer-executor.md`
- `doc/project/40-proposals/069-corpus.md`
- `doc/project/40-proposals/072-capability-registry.md`
- `doc/project/40-proposals/080-multiplexed-middleware-channel-executor.md`
- `doc/project/40-proposals/081-horizontal-protocol-primitives.md`
- `doc/project/40-proposals/093-package-scoped-private-capabilities.md`
- `doc/project/60-solutions/015-host-owned-module-store/015-host-owned-module-store.md`
- `doc/project/60-solutions/019-middleware/019-middleware.md`
- `doc/project/60-solutions/037-capability-registry/037-capability-registry.md`
- `doc/project/60-solutions/038-corpus/038-corpus.md`
- `doc/project/60-solutions/044-inquirium/044-inquirium.md`
- `doc/project/60-solutions/047-agent/047-agent.md`

Related schemas:

- `limit-classification.v1`
- `enum-classification.v1`
- `dispatch-classification.v1`
- `inquirium-resource-profile.v1`
- `inquirium-federated-resource-profile.v1`
- `operator-resource-envelope.v1`
- `operator-resource-envelope-revocation.v1`
- `nse-hook-offer.v1`
- `nse-hook-decision.v1`
- `nse-policy-table.v1`
- `nse-select-turn-order-table.v1`
- `nse-middleware-evidence.v1`
- `daemon.nse-offer-resolution-trace.v1`
- `operator-experiment-package.v1`
- `operator-extension-activation.v1`
- `operator-extension-session-activation.v1`
- `operator-extension-session-deactivation.v1`
- `operator-extension-revocation.v1`
- `operator-extension-transition.v1`
- `operator-extension-conformance-report.v1`
- `operator-extension-refusal-code.v1`
- `operator-extension-refusal.v1`
- `operator-extension-inspection.v1`
- `operator-effective-policy-inspection-input.v1`
- `operator-effective-policy-inspection.v1`
- `operator-extension-loose-import.v1`
- `operator-extension-import-receipt.v1`
- `operator-extension-conformance-run.v1`
- `operator-extension-conformance-run-result.v1`
- `operator-extension-safe-mode-action.v1`
- `capability-derived.v1`
- `operator-guard-hook.v1`
- `operator-attention-budget.v1`
- `semantic-registry-binding.v1`
- `semantic-registry-inspection.v1`
- `dator-dispatch-entry.v1`
- `corpus-semantic-entry.v1`
- `arca-strategy-entry.v1`
- `agent-semantic-entry.v1`
- `inquirium-operation-descriptor.v1`
- `federated-envelope-declaration.v2`
- `node-extension-posture.v1`
- `node-extension-federation-publication.v1`
- `node-extension-posture-evaluation.v1`
- `corpus-reasoning-room-policy.v3`
- `corpus-reasoning-inference-flow-binding.v1`
- `agent.inference-flow-binding.v1`
- `agent.inference-flow-inspection.v1`
- `agent.inference-passage-input.v1`
- `agent.inference-passage-product.v1`
- `agent.inference-passage-trace.v1`
- `agent.inference-terminal-selection.v1`
- `corpus-turn-order-offer.v1`
- `corpus-turn-order-decision.v1`
- `operator-task-loop-mandate-payload.v1`
- `operator-task-loop-mandate.v1`
- `operator-task-plan-consent.v1`
- `operator-task-delegated-confirmation.v1`
- `operator-task-delegation.request.v1`
- `operator-task-delegation-preview.v1`
- `operator-task-delegation-status.v1`

## Status

Implemented post-MVP solution.

The V1 authority model, package lifecycle, resource envelopes, Natural Selection
Engine (NSE) policy hooks, semantic registries, derived capabilities, guard hooks,
attention policy, inspection surfaces, federation posture, and packaged Agent and
Corpus vertical are implemented and refusal-tested. The optional WASM NSE backend
is deliberately outside this solution and is specified by Proposal 087.

## Date

2026-08-23

## Executive Summary

Operator-Sovereign Extensibility is the Node stratum through which a node operator
may install, activate, inspect, narrow, and revoke local policy extensions without
creating a second source of authority.

Many producers may propose a typed decision. Exactly one host-owned validator for
the owning hook decides whether the proposal is contained by the exact offer and
current authority. Executability, signatures, package installation, and successful
conformance are necessary evidence; none of them authorizes an effect by itself.

```text
operator intent and signed package
  -> inert installation and conformance
  -> signed activation under the current operator binding
  -> host-built offer and current authority snapshot
  -> table, Rhai, or supervised evidence producer
  -> hook-owned admission and ordinary domain validation
  -> bounded decision, refusal, or inert proposal
```

The solution is cross-cutting. It does not replace Inquirium, Corpus, Agent,
Capability Registry, Middleware, or JSON-e Flow. Each of those components keeps
its own semantics and authority. This solution supplies shared lifecycle,
selection, narrowing, inspection, and invalidation mechanics beneath their owning
boundaries.

## Context and Problem Statement

Orbiplex needs to let operators change operational policy without recompiling the
Node for every experiment. That freedom is useful only when it does not turn a
policy file, script, middleware process, or package into ambient authority.

Before this solution, the repository contained several local policy mechanisms:
compile-time Inquirium limits, Rhai-backed NSE hooks, JSON-e orchestration,
middleware packages, domain-specific registries, and operator configuration. They
were individually useful but did not share one explicit answer to these questions:

- which limits may be changed and which remain pre-policy safety boundaries;
- how extension bytes become installed, conformant, active, revoked, and recovered;
- how several decision producers compose without admitting their own output;
- how current grants, conformance, trust, sanctions, and generations fence every
  use;
- how an operator inspects the effective result without exposing prompts, model
  output, secrets, or protected payloads;
- how a peer proves extension posture without gaining access to local policy or a
  fallback implementation.

The implemented architecture answers these questions with values, append-only
facts, monotonic intersections, and one admission boundary per semantic owner.

## Proposed Model / Decision

### Authority Does Not Follow Executability

An extension package is inert after installation. Activation requires current
operator authority, exact package identity, host compatibility, passing
conformance, and a signed activation plan. Every use rechecks the current package,
operator binding, activation generation, conformance report, safe-mode state,
revocation state, dependencies, grants, and domain authority.

No extension may:

- mint a primitive capability or any other form of host authority (a
  package-scoped private capability names behaviour the package provides and is not
  a primitive; see Package-Scoped Private Capabilities below);
- widen a host-built offer;
- lower a risk floor;
- invent a Room, Corpus, Agent, Inquirium, or Sensorium transition;
- convert evidence into an effect;
- survive revocation through a cached or replayed binding;
- substitute a local implementation for a missing federated requirement.

### Limit Classes and Resource Envelopes

The limit-classification registry separates:

- normative invariants;
- boundary-safety limits enforced before policy;
- federated compatibility limits;
- operator-configurable operational limits;
- temporary unclassified limits with explicit review deadlines.

Inquirium exposes a closed 38-axis operational resource profile. Distributor
ranges define where signed envelopes may widen defaults. Unsigned local
configuration and task/session overlays remain tighten-only. Several active
envelopes intersect; lower maxima and higher minima win. Current-use permits bind
the exact profile and envelope digests and revalidate them when materialized.

### Natural Selection Engine

NSE separates three values:

1. a host-built offer containing the complete admitted decision space;
2. an untrusted producer proposal;
3. a typed decision created only by the shared hook-owned validator.

V1 implements deterministic table policy, a bounded Rhai backend, and supervised
middleware evidence. JSON-e Flow may consume an opaque admitted decision ref, but
does not execute a policy backend or construct a decision. All producers are
budgeted before execution, and required producer failure is a refusal rather than
an implicit defer.

The closed hook family covers Inquirium model and output policy, Corpus ordering,
bid, tie, and participant policy, and Agent step, fan-out, and effect-risk policy.
Each hook can only select, order, narrow, restrict, raise risk, or choose from
host-registered transforms according to its contract.

### Package Lifecycle

The daemon owns one lifecycle for executable and semantic package material:

```text
bytes staged
  -> digest and signature verified
  -> inert package committed
  -> package-specific conformance recorded
  -> durable or expiring session activation
  -> current-use validation
  -> rollback, revocation, expiry, or safe-mode deactivation
```

Installation and activation are separate transactions. Resumable staging is
bounded, verified bytes commit atomically, and failed staging is discarded. The
host, not package content, pins the conformance runner executable, working
directory, arguments, timeout, output bound, and digest. Durable activation and
revocation are signed; session activation is local, bounded, and deliberately does
not survive restart.

Safe mode is a live-operator-only path that can deactivate packages and sessions,
restore defaults, and rebuild projections without invoking package code or NSE.
Lifecycle facts and authority mutations commit together, and terminal revocation
cannot be undone by rollback.

### Semantic Registries

The shared semantic-registry core provides:

- explicit distribution, federation, policy, operator, and request ceilings;
- monotonic set intersection with no default entry fallback;
- required revision, digest, implementation, and generation fencing for replay;
- immediate invalidation after capability, trust, sanction, conformance, package,
  or generation change;
- bounded prompt-free inspection and refusal diagnostics.

Dator, Corpus, Arca, Agent, and Inquirium own their domain entries. Shared registry
mechanics do not flatten domain meaning into one universal enum. Operator packages
may bind exact semantic entries; they cannot define a new domain operation merely
by naming one.

### Derived Capabilities and Guard Hooks

A derived capability is an intersection of current primitive capabilities and
restrictions. It is never registered as a new primitive capability, advertised to
peers, or accepted as a substitute for a missing base grant.

Guard hooks attach monotonic restrictions to a closed set of host admission
anchors. They may restrict grant sets, narrow bounded budgets, or raise risk. The
ordinary owning validator still runs. Missing authority, invalid guard semantics,
stale package state, or an empty effective grant set refuses use.

### Package-Scoped Private Capabilities

Status: partially implemented under Proposal 093. The local activation and invocation
vertical exists; the peer and supervised-channel surfaces remain separate open scope.

A derived capability narrows authority and creates no callable surface. A
package-scoped private capability is the complementary case: it gives a name to
behaviour that an activated package itself provides, so grants, policy, traces, and
refusal corpora can refer to that behaviour. The two must not be merged, because
the derived-capability guarantee depends on creating nothing new.

A package capability identifier is anchored to the admitted signing key and the name
of its package, and carries its exposure scope in the namespace:

```text
review@pkg:did:key:<authority>/acme-review       package-internal
review@node-pkg:did:key:<authority>/acme-review  grantable to local components
review@peer-pkg:did:key:<authority>/acme-review  grantable to remote peers
```

This stratum owns the activation side. Solution 037 owns the identifier grammar and
its admissible uses; admission of one concrete invocation – caller evidence, the
invocation journal, outcomes, recovery, and idempotency – is specified by Proposal
093.

Activation responsibilities:

- declarations are part of the signed package and appear in the activation plan
  with their scope, recovery class, and required base capabilities;
- the anchor must equal both the key that verified the package and the name part of
  its `package_ref`, and each declared scope must equal its identifier's scope;
- each declaration refers to the provider component's `provides[]` entry and effect
  ids in `middleware-component-contract.v1`, its contract schemas compile under
  bounded, package-internal reference resolution, and a `transactional-withheld`
  capability's provider declares a read-only `reconciliation/operation`;
- required base capabilities must be a subset of those actually granted to the
  activation, not merely eligible in the registry;
- the package capability overlay is a projection of the lifecycle journal: a
  transition commits its facts and, on revocation, its tombstones in one
  transaction, and the rebuilt overlay is published before the transition releases
  its ordering gate;
- local consumers gain reach only through a requirement edge – consumer activation,
  capability id, and contract digest – approved in the consumer's activation plan,
  and removal of the provider is a dependency lifecycle transition for them.

Lifecycle separates suspension from retirement. Removal from the current overlay –
a new activation that no longer declares the capability, safe mode, session expiry –
suspends it: grants stay valid and resolve again when the capability returns. A
rebuild that keeps the contract digest keeps grants; a contract change makes them
stop resolving without voiding them. Only terminal revocation retires a capability,
writing a tombstone whose watermark voids earlier grants.

A package capability never carries host authority. Its implementation reaches host
resources only through base capabilities granted at activation, so the checked-in
registry remains the sole origin of authority.

The 2026-10-07 local recovery checkpoint freezes the declared recovery operation for
each effect in the admitted invocation. For the exact host-owned JSON-e Flow executor,
`package-capability.reconcile` reads a metadata-only whole-Flow completion receipt
retained before the original call returns. The Scheduler never re-executes the Flow:
it rechecks current operator, approving use, package generation, source and expiry,
then binds every receipt field before conditionally resolving `unknown`. Completion
without retained validated output reports the result unavailable; missing evidence
is not absence of effects. Eight restart-stable attempts with bounded backoff lead
to P085-gated operator attention. Ordinary status queries remain read-only and never
invoke recovery.

This checkpoint does not recover partial effects through their individual owners,
reconstruct output, authorize compensation, or implement channel/peer recovery.
P093-036/037 remain partial. Canonical reconciliation evidence and Node mirror are
schema-tested; local runtime tests use scripted ports and do not claim deployed
provider or multi-host acceptance.

### Operator Attention

Signed attention budgets make operator focus an explicit bounded resource.
Availability windows, rolling prompt and group caps, repeat suppression, quiet
windows, and overflow policy may defer or deny ordinary questions. A separate
security lane never auto-approves. Equivalent questions retain independent facts
while sharing a host-derived semantic group identity that caller wording,
idempotency keys, and per-attempt refs cannot fragment.

### Federation Posture

A node publishes a signed projection of the exact extension registry posture it is
willing to disclose. Peer evaluation requires exact agreement on the complete
required entry set: every required ref, revision, implementation, and digest must
match current local policy. Missing, modified, revoked, substituted, or untrusted
entries refuse the federated operation. There is no fallback to a similarly named
local implementation.

Corpus Room policy V3 binds the exact publication and registry requirement set into
signed invitations. Federated Inquirium use additionally binds the authenticated
peer, posture, envelope and profile digests, operation registry entry, runtime,
operation, and host-selected experiment class at admission and use.

### Agent and Corpus Experiment Flow

The implemented multi-pass vertical lets an operator package provide a bounded
Agent inference Flow and a Corpus turn-order producer. Corpus owns Room membership,
role, overlay, policy-generation, visibility, classification, and expiry authority.
Agent owns passage lifecycle, budget, product lineage, and terminal selection.
Inquirium owns prompt framing, runtime admission, inference, and usage evidence.

Room prose remains inert. A passage input, product, trace, and terminal-selection
fact are separate values. Current Corpus authority is revalidated at passage
admission, invocation, product commit, and terminal selection. Products remain
unpublished until the owning consumer performs its own transition.

## Persistent Facts and Projections

The durable source of truth is append-only lifecycle, authority, refusal, decision,
and passage evidence. Rebuildable projections provide bounded operational reads.
The principal projections are:

- installed, conformant, active, session-active, revoked, and safe-mode package
  state;
- effective resource envelopes with per-axis provenance;
- current semantic registry entries and generation fences;
- current derived capability and guard decisions;
- rolling operator-attention usage;
- signed local and federated posture;
- effective-policy inspection, explanation, and graph views;
- Agent Flow and Corpus-bound passage state.

Projection reads never repair authority implicitly. Startup reconciliation either
rebuilds recognized state, retires stale generations, or marks a source unavailable.
An unavailable owner is not rendered as an empty permissive policy.

## Inspection and Diagnostics

The operator surface is intentionally prompt-free. It exposes refs, digests,
generations, status, bounded counts, decisive restrictions, source attribution,
nearest expiry, cache/store occupancy, and typed refusal provenance. It does not
return prompts, private reasoning, model output, signatures, secrets, or protected
artifact bytes.

The default view foregrounds material `requested -> effective` differences rather
than dumping every axis and registry entry. `inspect`, `explain`, and bounded
Mermaid `graph` views are projections of the same accepted value and must identify
the same deciding fact.

The navigation index holds up to 256 links. The deciding fact and its
source take priority over other references. Reaching the limit leaves
the owner view and source coverage intact. On overflow, the JSON field
`drilldown/omitted` gives the number of omitted links. The text, graph
and panel views report that count separately from display limits.
Check the owner view for additional decisions. In the live daemon,
a failure to compose or project the host's facts returns HTTP 503.
Only the host log contains the diagnostic reason.

## Concrete Sequence

```text
operator signs package and activation plan
  -> daemon imports package as inert bytes
  -> host-owned conformance runner records an exact report
  -> lifecycle service commits activation generation
  -> domain host builds an offer from current authority
  -> configured producers return proposals or bounded evidence
  -> shared hook validator admits or refuses
  -> owning domain validator performs the ordinary transition
  -> prompt-free decision and lifecycle facts are retained
  -> revocation or policy change invalidates later use immediately
```

For a packaged Corpus/Agent run:

```text
package activation
  -> package Flow and turn-order producer become current
  -> Corpus builds the eligible-participant offer
  -> NSE returns contained order
  -> Agent admits bounded passages under current Corpus authority
  -> Inquirium produces content-addressed products
  -> Corpus or another consumer explicitly selects and publishes
  -> restart fences stale process authority
  -> package revocation refuses Flow and producer reuse
```

## Trade-offs

- The architecture has more explicit facts, digests, and generations than a
  conventional plugin API. That cost buys deterministic refusal, replay safety,
  and operator-visible causality.
- Exact federation agreement is less available than best-effort intersection. It
  prevents silent semantic substitution and makes incompatibility explicit.
- Current-use revalidation adds bounded read cost. Immutable projections and
  content-addressed identities keep the hot path predictable.
- A closed decision vocabulary evolves more slowly than arbitrary scripts. It also
  keeps decisions reviewable and prevents scripts from becoming hidden effects.
- Session activation is useful for experiments but is intentionally discarded on
  restart. Durable behavior requires the full signed lifecycle.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
| :--- | :--- |
| Package bytes change after review | Content-addressed staging, exact package digest, pinned conformance inputs, and current-use identity checks. |
| A producer returns a wider or malformed decision | Shared hook validator refuses before the owning domain transition. |
| Cached authority survives revocation | Generation, package, conformance, grant, and operator-binding fences are checked on use. |
| One producer times out or fails | Required producer failure is typed refusal; advisory omission is explicit and bounded. |
| A package attempts to invent a capability | Derived sets only intersect registered primitive capabilities; no new dispatch identity is created. A package may name its own behaviour only as a P093 package capability, which is admitted by the activation overlay, never by the registry, and cannot carry host authority. |
| An operator is flooded with equivalent questions | Host-derived semantic grouping, rolling caps, quiet windows, and bounded durable accounting. |
| A peer advertises a compatible-looking substitute | Exact required-entry agreement and signed posture; no name-based fallback. |
| Restart interrupts activation or a passage | Append-only facts, transactional authority mutations, generation journaling, and bounded recovery. |
| Inspection source is absent | Explicit `unavailable` source status rather than a permissive empty projection. |
| Extension behavior becomes unsafe | Live-operator safe mode deactivates authority without invoking extension code. |

## Security and Privacy

- Package signature is provenance, not effect authority.
- Conformance is evidence for one exact package and runner profile, not a permanent
  trust grant.
- Policy decisions are offer-contained and then revalidated by the owning domain.
- Loose-file import is disabled by default, root-confined, signed, and inert.
- Executable conformance inputs are host-owned, permission checked, and digest
  pinned.
- Federation discloses a bounded posture projection, not local policy contents.
- Traces and operator views are metadata-only and prompt-free.
- Safe mode and non-delegable operations require fresh local-control authority.
- Package revocation, trust loss, sanction, conformance loss, generation change,
  and grant loss fail closed.

## Acceptance Evidence

The guided P094 path separates execution admission from downstream signed
decision validity (operator clarification, 2026-10-08). Agent/Flow deadlines
still bound production; proposal/review validity narrows to current role,
membership, Room and parent-document lifetimes. Expired signatures are never
renewed in place. The owner publishes a decision-window observation for thin
clients; admission independently rechecks authority. The actual UI completed
two independent HIL-approved Agent passages and cleanup, but the older review
expired before Chair approval. Corrected-path task/VM acceptance remains open;
this is not a new native or release-qualification claim.

The later 2026-10-08 b48 round completed the bounded real UI observation path:
separate MLX participants and HIL, exact Chair approval, separate admission,
native read-only VM observation, verification, destruction and signed execution
publication. The result remains `verification-failed`, not a successful repair.
The Node audit `docs/audits/P094-2026-10-08-GUIDED-OBSERVATION.md` records exact
owner evidence and the development-worktree limit. Run-level refusal and cleanup
are separate UI observations; neither substitutes for verification. Full
operator-path acceptance, clean-source qualification and release promotion
remain open.

The solution is supported by unit, property, schema, dependency-direction,
process-level, multi-daemon, and hardware-VM evidence. The principal retained
vertical is the 2026-08-23 Story 012 macOS arm64 report. Its closed 31-check
validator proves:

- activation of the exact operator package before deliberation;
- use of the package-owned four-passage Flow and turn-order producer;
- separate solver and reviewer execution through real local model runtimes;
- content-addressed CandidatePlan and terminal-product lineage;
- ordinary HIL and Sensorium Interactive Interfaces claim/invoke/release;
- restart retirement of stale Flow and producer process authority;
- terminal package revocation and stale-authority refusal without fallback;
- no effect derived directly from Room prose;
- bounded prompt-free authority and product evidence.

Cross-domain tests cover Dator, Corpus, Arca, Agent, and Inquirium semantic
registries. A three-daemon suite covers signed posture publication, peer-side exact
agreement, modified-posture refusal, federation binding, restart, revocation, and
absence of local substitution.

The P094 composition's 2026-10-07 checkpoint adds a bounded owner-refusal gate
and the complete EN/PL task-pack HOWTO, not a second lifecycle or authority.
Thirteen Story 013 cases/twenty-six variants require exact executable proofs;
native pause/interruption and physical MLX market reports retain their original
source and evidence classes. All three runs predate P094-006b and do not qualify
native pause or market readiness through the new P091 binding store; repository
tests qualify that owner separately. Exact post-assertion variant markers and
the closed outcome vocabulary distinguish observed cases from declared mappings.
Working-source hashes distinguish current tests from historical acceptance.
P094 as a whole remains partial pending its explicit
adoption/scope decision; shared Node journal capacity and unsupported relay
migration recovery are not hidden by this checkpoint. See
[P094](../../40-proposals/094-operator-task-packs-for-bounded-problem-solving.md)
and the [operator HOWTO](../../../ops/howto/operator-task-packs-howto.en.md).

### Bounded-loop delegation checkpoint

P094-012c7 adds a draft opt-in delegation boundary for one already-open bounded
loop, including future contained plans. The existing operator locally unlocks
the signer and approves the exact host-derived scope; unlock alone is not
consent. Domain-separated operator signatures pin opening/binding/package and
Agent profile commitments, bounds, expiry and explicit actions. Owners recheck
current authority and durable revocation; each future plan and required step
gets an exact retained receipt before its effect. Whole-plan consent cannot
relax each-step/per-mutation profile floors or override a human denial.
Delegated confirmations identify the actual executor and human issuer and do
not qualify independent human HIL. No publication, configuration, identity,
widening or Room renewal authority is conveyed. Cleanup is independent of
continued consent. Component/owner implementation is not composed operator-path
acceptance; bounded retention has no archival yet. The 2026-10-10 c7 development
UI checkpoint qualifies delegated observation/repair through four real passages
and two native executions, but clean-source c5/market qualification stays open.
See P094's dated delegation decision and the Node operator guide.

The 2026-10-11 P094 recovery/adoption/publication implementation preserves owner
boundaries: Workbench validates each retained instance and its exact host plan;
Dator projects bounded order pages without private inputs; the UI binds reviewed
owner snapshots before passages rather than installing its own configuration.
The immutable order origin survives communication epochs. Signed recipe bytes
carry their verified epoch/adoption chain and exact execution, while publication
requires the current activated head and Chair authority. Neutral Agent manifests
are retained before dispatch and compared with Corpus references in the adoption
process proof. The separate clean-source native full Workbench restart report
pins Node `c673942a` and Orbidocs `a16d958b`; exact instance/plan/VMM recovery,
retired terminal authority, confirmed destruction and quota release close
P094-018a's approved scope. This does not promote pending clean-source guided
market qualification, formal P094 adoption, relay migration, or general
retention readiness.

The 2026-10-12 clean-source composed UI attempt passed all pre-run gates but
failed qualification: four real MLX passages and one failed observation
experiment preserved exact adoption, manifests, charges, DAGs and destruction;
the intended repair repeated observation-only content despite retained failed
execution evidence. There was no signed recipe delivery or buyer result replay.
The loop expired, the order is blocked, and the one-run authorization is consumed.
Post-run owner/UI regressions correct fresh generation after historical rejection
across communication epochs and keep mandate revocation independent of task
position. These repairs are not evidence from the pinned native run. Exact
withdrawal and prepared-root cleanup were retained separately; automatic test
confirmations name their real delegate, not a human HIL respondent. See P094's
dated follow-up and `node:docs/audits/P094-2026-10-12-GUIDED-RECOVERY-FAILURE.md`.
Pending guided qualification and formal adoption remain unchanged.

A separate bounded MLX-only calibration on 2026-10-12 also failed: eight calls
and one short probe preserved valid document shapes, but complete failed-verifier
inputs still produced observation-only candidates and accepting reviews. It
invoked no Agent/Room, VM, order or signing operation. Prompt/overlay corrections
are package-local development work, not measured native success; neither this
consumed calibration approval nor model-content checks renew full-run authority.
The separately approved second attempt failed at configuration parsing before
any probe or inference. Corrected module eligibility and complete preflight
are non-inference regression evidence, not model success or permission to retry.
The third separately approved attempt measured those corrected configuration
and required/exact role layers with the neutral review template. Eight calls
and one probe in 44,638 ms still failed the same four content checks despite
valid documents and unchanged accepted role layers. Its separate metadata
report preserves the failure; supervised stop and scoped process inspection
confirm cleanup. Corrections were insufficient, and that approval is consumed
without renewing native qualification or allowing an automatic model retry.
See `node:docs/audits/P094-2026-10-12-OBSERVATION-REPAIR-CALIBRATION.md`.

The 2026-10-13 offline review rules out silent developer omission for that
exact Qwen3-Coder template, not for all OpenAI-compatible runtimes. Historical
usage changed with evidence/overlays; output caps were 2048 and not exhausted.
Both retained Solver sources are input-insensitive. New managed admission
requires an immutable, pinned offline role-render proof; historical catalogs
remain explicitly unverified, and GGUF new activation refuses until an exact
renderer exists. Raw post-mapping capture requires existing private Content
authority; public summaries contain commitments/counts only.

The package owns a bounded phase rule; the host verifies exact latest logical
execution, verifier and same-instance observation facts. Revision-2 Corpus
evidence binds that phase and required sources, with aliases/source summaries
and current candidate separated from historical verdicts. Flow chooses phase
templates; host shape refusals reject repeated observation or premature repair
before publication. Corpus remains domain-neutral. These draft contracts and
component tests do not turn failed calibration into native success, renew
approval, or promote guided P094/readiness completion.

Offer recovery separates host/signer availability from Dator's explicit policy
refusal. The host retains the original automatic-withdrawal reason independently
of current readiness; older intents preserve their identity and disclose that
the trigger is unknown. Missing prior destination history refuses target
reconstruction. Restored availability cannot erase withdrawal or substitute for
a separately approved new draft. Component regression coverage strengthens the
draft inspection boundary, not pending guided market acceptance.

## Open Questions

No V1 questions remain open. Portable WASM decision production is intentionally
specified and tracked by Proposal 087; it is not required for this solution's
implemented status.

## Next Actions

1. Preserve the closed refusal vocabularies, schema-family completeness gates,
   semantic-inventory checks, and dependency-direction guards as blocking CI.
2. Preserve the packaged Story 012 report as the combined package, Flow, Corpus,
   Agent, Inquirium, restart, and revocation regression boundary.
3. Keep effective-policy inspection cognitively bounded as additional domains and
   extension sources are added.
4. Implement Proposal 087 only through the existing offer, lifecycle, conformance,
   and hook-owned admission boundaries.
5. Continue Proposal 093 from its implemented local activation/invocation and
   whole-Flow recovery checkpoint through the same fences. Keep partial-effect,
   supervised-channel and peer recovery distinct from local completion receipts.

## Must Implement

- host-owned inert package installation, conformance, activation, rollback,
  revocation, session expiry, safe mode, and recovery;
- typed NSE offers, untrusted proposals, and hook-owned admitted decisions;
- monotonic resource envelopes, derived capabilities, guard hooks, and semantic
  registries;
- current-use fencing for operator, grant, conformance, generation, trust,
  sanction, posture, and package state;
- bounded prompt-free inspection and refusal diagnostics;
- exact federated posture agreement without semantic fallback;
- packaged Agent and Corpus multi-pass orchestration under ordinary domain
  authority.

All items above are implemented.

## May Implement

- additional closed policy hooks whose owning domain and admission validator are
  explicit;
- additional deterministic table predicates and host-registered transform
  profiles;
- new domain semantic registries built on the shared mechanics;
- additional supervised evidence producers;
- the WASM backend specified by Proposal 087;
- package-scoped private capabilities specified by Proposal 093.

## Out of Scope

- extension-defined primitive capabilities, host authority, or unscoped host calls
  (package-scoped behaviour names are governed by Proposal 093);
- package-owned admission, publication, Room, Agent, Inquirium, or Sensorium
  authority;
- implicit package discovery, installation, activation, or fallback;
- general-purpose WASI, ambient filesystem, network, clock, randomness, process,
  thread, or device access for decision modules;
- unbounded operator views or prompt-bearing audit traces;
- interpreting peer posture as trust in arbitrary peer policy.

## Consumes

- fresh node-operator bindings and local-control authority;
- signed package, envelope, policy, and posture values;
- Capability Registry primitive eligibility;
- current grants, trust, sanctions, conformance, lifecycle, and domain facts;
- domain-owned offers from Inquirium, Corpus, Agent, Dator, and Arca;
- host-owned clocks, stores, runners, and bounded execution substrates.

## Produces

- inert installed package and conformance state;
- generation-fenced durable or session activation authority;
- admitted NSE decisions or typed refusals;
- effective resource profiles and semantic registry selections;
- derived capability and monotonic guard decisions;
- bounded operator-attention projections;
- signed local and federated extension posture;
- prompt-free effective-policy, explanation, graph, and authority traces;
- packaged Agent Flow and Corpus turn-order evidence.

## Related Capability Data

The machine-readable capability projection is maintained in:

- `doc/project/60-solutions/048-operator-sovereign-extensibility/048-operator-sovereign-extensibility-caps.edn`

## Implementation Recommendations

The complete rationale, resolved decisions, implementation guidance, phased
tracker, refusal criteria, and detailed evidence remain in Proposal 085. Treat that
proposal as the implementation record for this solution. New extension mechanisms
must add a typed contract and owning admission boundary rather than weakening a
V1 invariant or adding a hidden fallback.
