# Nym Certificates and Renewal Baseline

Based on:
- `doc/project/20-memos/nym-layer-roadmap-and-revocable-anonymity.md`
- `doc/project/20-memos/nym-authored-payload-verification.md`
- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/007-pod-identity-and-tenancy-model.md`

## Status

Proposed (Draft)

## Date

2026-03-28

## Executive Summary

This proposal freezes the first concrete application-layer artifacts for `nym`
issuance and renewal in Orbiplex Swarm.

The v1 baseline is intentionally modest:

- `nym` stays above the networking boundary,
- transport and session establishment remain ignorant of `nym`,
- Phase 1 uses ordinary Ed25519 signatures plus council-issued certificates,
- blocking is expressed operationally through refused renewal rather than strong
  verifier-local revocation,
- and later anonymity upgrades may replace the attestation or renewal mechanics
  without changing the basic `nym:did:key:...` identifier family.

## Context

Orbiplex already froze these identity boundaries:

- infrastructure trust and routing belong to `node-id`,
- authored participation belongs to `participant-id`,
- transport MUST NOT require `nym` resolution.

What was still missing was a concrete application-layer baseline for:

- issuing a fresh `nym`,
- renewing a `nym` line,
- carrying publicly visible continuity between pseudonymous epochs when desired,
- and rejecting renewal without disclosing whether the private cause was policy,
  operator choice, or ordinary departure.

## Goals

- Freeze concrete v1 artifacts for Phase 1 `nym` issuance and renewal.
- Keep the contract fully above the encrypted node-to-node session.
- Keep the cryptographic surface small enough for an MVP implementation.
- Leave room for later batch renewal, private reset, and stronger revocable
  anonymity.

## Non-Goals

- This proposal does not define true group signatures.
- This proposal does not yet define verifier-local revocation.
- This proposal does not force every application artifact to use a `nym`.
- This proposal does not define the full council governance process behind
  issuance, blocking, or unsealing.

## Decision

Orbiplex should adopt the following Phase 1 application-layer artifact family:

1. `nym-issue-request.v1`
2. `nym-certificate.v1`
3. `nym-succession.v1`
4. `nym-renew-request.v1`
5. `nym-renew-rejected.v1`

All of them are application-layer artifacts. They are exchanged over an already
established encrypted node-to-node session or another equivalently protected
application channel.

## Artifact Semantics

### 1. `nym-issue-request.v1`

The participant asks the council to certify a fresh `nym:did:key:...`.

Required semantic elements:

- participant identity,
- requested `nym` identity,
- requested TTL,
- freshness material,
- participant signature.

The request does not require networking-layer support. It is simply a signed
application artifact sent to the issuing authority.

### 2. `nym-certificate.v1`

The council certifies that a `nym` is valid for a bounded epoch and expiry
window.

The certificate carries:

- `nym/id`,
- epoch number,
- issue and expiry timestamps,
- optional leniency window for late continuity handoff,
- issuer identity in canonical `council:did:key:...` form,
- optional predecessor identity for public continuity; succession is a separate artifact,
- council signature.

Public continuation is the default renewal mode for this baseline. Private reset is
a mode within the same contract family rather than a separate artifact family.

Receivers verify:

1. canonical council identity and whether it is present in the local trusted
   council list,
2. council signature over the certificate,
3. expiry or leniency semantics,
4. application-message signature by the `nym` key itself.

The canonical issuer form for Phase 1 is:

- `council:did:key:z...`

This keeps verification mechanical:

- parse the role-prefixed `did:key`,
- check local trust policy,
- verify the signature with the derived Ed25519 key.

The MVP trust model may start as a singleton in practice, but the configuration
shape should already admit a list so later council pluralism does not require a
format break.

Example direction:

```yaml
trust:
  councils:
    - "council:did:key:z6Mk..."
```

A council compromise should be treated as a compromise of an infrastructural
trust anchor, not as an ordinary operational failure. In particular:

- the trapdoor may become a tool for deanonymization,
- renewal refusal may become a tool of censorship,
- and nym certificates lose their epistemic value.

Therefore the `EMERGENCY-ACTIVATION-CRITERIA` layer SHOULD classify such a case
as an infrastructural-compromise trigger requiring trapdoor freeze, rotation of
`council:did:key`, and an ad hoc audit. This direction is already stated
explicitly in `DIA-EMRG-ACT-001`.

### 3. `nym-succession.v1`

This artifact is signed by the old `nym` and declares the next public `nym`
line.

It allows a public carry-over of pseudonymous reputation without exposing the
underlying participant.

It is optional in the overall system, but required for the public-continuation
path of Phase 1 renewal.

Limitation (2026-10-27): v1 is a one-sided declaration that works after expiry
only until `leniency-until`. This remains the current schema baseline until
P015-004 closes; it is planned to be replaced by the narrow
[`nym-succession.v2`](#succession-after-expiry-and-the-narrow-successor-2026-10-27)
(`P015-004`, MVP scope).

### 4. `nym-renew-request.v1`

The participant asks the council to accept a public continuation into the next
epoch.

The request includes:

- participant identity,
- domain-separated proof of predecessor control, before successor certification,
- request freshness,
- participant signature over the whole request.

This lets the council check both:

- participant entitlement,
- and continuity of control over the old pseudonym line.

### 5. `nym-renew-rejected.v1`

The council can reject renewal through a coarse rejection artifact.

The rejection should be:

- correlated to the original request,
- attributable to a canonical `council:did:key:...` issuer,
- signed,
- and intentionally low-detail.

The baseline should prefer opaque reasons such as `policy` rather than revealing
whether denial came from explicit blocking, rate limits, custody failure, or
other internal criteria.

## Renewal and Leniency

Phase 1 supports a public continuation path with bounded grace semantics:

- while the certificate is active, the `nym` may sign ordinary application
  traffic,
- after `expires-at` but before `leniency-until`, the old `nym` is only valid
  for succession-related continuity work,
- after `leniency-until`, the old line is dead.

`leniency-until` appears only when grace semantics are granted. Absence of the field
means no leniency period; consumers must treat absence as strict mode.

This gives a simple operational way to:

- preserve pseudonymous continuity when desired,
- deny renewal without explicit public revocation,
- and avoid making every expiry look like immediate punishment.

## Blocking Semantics

In Phase 1, blocked participants are handled operationally:

- the council refuses renewal,
- the old `nym` expires naturally,
- external observers see non-renewal rather than a public linkage to the hidden
  participant.

This is intentionally weaker than true verifier-local revocation, but it keeps
the privacy boundary intact while preserving a small MVP cryptographic surface.

## Relationship to Later Phases

These v1 artifacts are a stepping stone, not the final anonymity model.

Later phases may add:

- synchronized epoch batches,
- private resets with no public predecessor link,
- non-revocation proofs,
- contextual participant nyms for Seed Directory publication, where the public
  discovery/reputation handle is not the root `participant:did:key`,
- or stronger revocable-anonymity constructions.

The stable invariant should remain:

- `nym` is an application-layer pseudonym,
- transport does not route on `nym`,
- Seed Directory should not require routine disclosure of root participant
  identity when a scoped nym can carry discovery and reputation semantics,
- and upgrading anonymity must not contaminate the networking boundary.

The later contextual-nym design should draw from multiple adjacent privacy
families: private messaging systems that minimize graph disclosure, shielded
cryptocurrency key/address hierarchies, and selective-disclosure credential
systems. The intended direction is not to make one of those systems normative,
but to preserve these properties: per-context identifiers, rotation, selective
continuity proofs, and avoidance of a globally linkable participant identity.

Later work should also split nym semantics by accountability class. Public,
reputation-bearing actions may use `accountable-nym` with a conditional
sealed-council unseal path, while private, consent-bound communication may use
`private-nym` with much stronger unlinkability and only local or group-scoped
reputation. This v1 certificate baseline does not freeze those classes, unseal
policy, or private group pseudonymity. It only keeps enough room for them by
keeping `nym` above transport and by avoiding routine disclosure of the root
participant identity.

[P112: Nymosium](112-nymosium.md#issuance) makes a separate
`accountable-nym` profile mandatory for Alpha. Reuse this issuer's
proof, renewal, reset and erasure boundaries. Split private eligibility
from redemption. Require durable execution evidence before release.
Use a fresh private binding per certificate and a distinct instruction
per authorized act. Keep participant proofs sealed from custodians,
case panels and public presentation. No identifying release in Alpha.
Eligibility enforces the [scoped effect](112-nymosium.md#admission)
across participant keys. Issuance receives slot invalidations only
for that purpose. Keep [notice and appeal](112-nymosium.md#notice-and-standing)
independent of certificate redemption and issuer availability.
The [P015-013 format decision](015-nym-certificates-and-renewal-baseline/private-exchange-families.md#gates)
precedes P112-003. Enable each writer separately and qualify the
transition before release. Keep Phase 1 retention and
qualification intact. Never repurpose its requests for late attribution.

Private-group removal has a separate unresolved requirement: a group may need to
exclude not only the current nym, but also future nyms controlled by the same
hidden subject, without learning the root participant identity. A later proposal
should define a scoped mechanism for that, such as group-local nullifiers,
issuer-side refusal, anonymous non-revocation proofs, or sealed group-local
exclusion handles. The mechanism must avoid turning private removal into a
globally linkable identifier.

## First Concrete Embedding

The first concrete nym-authored artifact should be:

- `whisper-signal.v1`

In that first artifact:

- routing and infrastructure attribution remain node-scoped,
- authored pseudonymous participation is expressed through `rumor/nym`,
- the artifact carries an attached `nym-certificate`,
- and the artifact body is signed by the `nym` key itself.

The backing `participant-id` stays on the local or issuing side of the trust
boundary and is not required on the wire for the receiving peer to validate the
rumor artifact.

## Candidate Embedding Pattern

Application artifacts that want `nym`-level authorship may later carry:

- authored payload,
- `nym/id`,
- attached or referenced `nym-certificate`,
- and a `nym` signature over the payload.

The first frozen path should use artifact-local embedding in
`whisper-signal.v1`, not a generic shared nym envelope. Different application
families may still want different provenance and replay semantics later.

Reusable receiver-side verification guidance now lives in:

- `doc/project/20-memos/nym-authored-payload-verification.md`

Messaging, contact, and Corpus application families should inherit this
artifact-local embedding pattern wherever artifacts are nym-authored. Each adoption
should remain schema-gated in its own family rather than introducing a generic shared
nym envelope prematurely.

## Contextual Whisper continuation (2026-10-25)

The accepted [contextual authorship profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)
adds private exchange, cumulative source revocation, backend-proven publication
time, lazy renewal and bounded issuer erasure. It supersedes public-continuation
as the default only for that Whisper profile; the generic baseline and historical
evidence retain their scope. Its two runtime gates remain pending.

For the planned [P013-EXT-001](013-whisper-social-signal-exchange.md#p013-ext-001)
adoption of [P085-047](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047),
the contextual author signs the reviewed extension entries in the signal body.
The definition publisher needs no identifying link to that author. Test that
substituting a value or its definition digest invalidates the signed signal.

## Succession After Expiry and the Narrow Successor (2026-10-27)

### Current State

- **Fact.** `nym-succession.v1` carries `old-nym/id`, `new-nym/id`, `epoch` and
  one signature by the old nym. Its signing preimage is not defined, and the
  example signature is a placeholder. It has no successor confirmation, scope,
  purpose, identifier, nonce, validity bound, audience or binding to the
  predecessor's certificate or records, and it allows additional properties.
- **Fact.** After `expires-at` the old nym may sign only succession work, and
  only until `leniency-until`. Without that field there is no grace at all. The
  contextual verifier bounds `leniency-until` to at most 24 hours after expiry
  and to the end of the epoch (`node:nym-core/src/status.rs`).
- **Fact.** The contextual Whisper profile publishes no succession: routine
  renewal keeps the source, and a private reset names no successor.
- **Fact.** Node validates the v1 shape in Schema Gate; no semantic succession
  verifier or renewal flow exists yet.
- **Inference.** Succession after the grace window, for example a year later,
  is impossible today, and v1 cannot express succession limited to one case.

### Decision

The planned narrow `nym-succession.v2` will replace v1 without a compatibility
path before the first release, when P015-004 closes. That single migration will
remove the v1 schema, example and acceptance, remove `line/succession` from
`nym-certificate.v1` and `succession` from `nym-renew-request.v1`, and update
all references, generated COVERAGE/schema pages and Node acceptance together.
The existing v1 artifacts and section 3 are the current baseline, not evidence
that this migration has happened.

v2 proves that the holder of an authorized predecessor key and the holder of
the successor key agree on one transition. It does not prove that one person
controls both keys: the two signatures may come from one participant or from
two people agreeing to hand over control. No v2 purpose therefore identifies
sources, and no counting authority merges two sources on the basis of a
succession. Source equivalence would need a separate attestation by the
issuer.

| Field | Meaning |
|---|---|
| `schema` | Constant schema id |
| `succession/id` | A random identifier; the replay key, and the `request/id` of a `case` succession |
| `succession/scope` | `line` (public continuation of a pseudonym line) or `case` (one matter) |
| `succession/purpose` | A closed enum: `continue-line` or `continue-case` |
| `predecessor/nym` | The predecessor nym id |
| `predecessor/certificate` | The predecessor certificate digest; required for scope `line` and forbidden for scope `case` |
| `authorization/mode` | `nym-key` or `continuity-key` |
| `authorization/public-key` | The authorizing public key; for `continuity-key` it must match the commitment in the `case/anchor` record |
| `successor/nym` | The successor nym id |
| `successor/certificate` | The digest of the successor's current certificate |
| `case/anchor` | The digest of exact signed author bytes (`author/bytes-digest` in P035), from the shared case request header of P013; required for scope `case` and forbidden for scope `line`. The order of a `case` succession comes from the case authority's acceptance, not from this artifact |
| `audience` | The named recipients; `line` successions are public by nature |
| `issued-at`, `not-after` | A short validity window |
| `signatures` | Exactly two semantic authorizations: predecessor authorization and successor acceptance; both Ed25519 in Phase 1 |

- **Suite boundary.** The first wire profile uses strict Ed25519 for both
  authorizations and the continuity key. P081 separates verification from its
  suite, but does not make this artifact algorithm-agile. No free-form `alg`
  field is admitted; another suite needs a versioned, allowlisted profile and
  new golden/refusal vectors. The two-authorization semantics stay independent
  of that choice.
- **Preimage.** Both signatures cover the same bytes: the ASCII domain
  `orbiplex.nym-succession.v2`, one NUL byte and the JCS of the artifact
  without `signatures`, following the contextual profile's signing rules and
  strict Ed25519 verification. The successor signature is also its proof of
  possession.
- **Authorization modes.** `nym-key` is valid only for scope `line` and only
  until the predecessor's `leniency-until`; it preserves Phase 1 public
  continuation. `continuity-key` uses a key committed in advance and remains
  usable after the grace window, for scope `case`
  ([P013 case-bound succession](013-whisper-social-signal-exchange/long-lived-rumors.md#case-continuity-key-and-case-bound-succession)).
- **Successor.** The successor performs a new operation, so its certificate
  must be valid now.
- **Signature uses.** The successor's signature is a proof of possession inside
  this domain-separated protocol. Only the succession verifier accepts it, with
  a currently valid certificate; it is not a publication and needs no Agora
  scope, and a publication verifier never accepts it. Any new nym publication,
  such as a Whisper correlation notice, needs its bound kind/schema/topic/scope
  tuple explicitly authorized by the post-MVP P015-005 profile
  ([P013 signature uses](013-whisper-social-signal-exchange/long-lived-rumors.md#signature-uses-and-certificate-scope)).
- **Currency.** Offline verification shows that a `case` succession is
  authentic, not that it is still the effective succession of its case. That
  requires the case status of
  [P013 case state](013-whisper-social-signal-exchange/long-lived-rumors.md#case-state-and-currency),
  whose `case/current-succession` must name this event.
- **Narrow schema.** No additional properties, closed enums and negative
  fixtures.
- **Limits.** Succession renews no certificate, does not make the
  predecessor's records valid now (historical verification is separate), never
  adds a counted source and never merges two sources.

| Predecessor state | Treatment |
|---|---|
| Certificate expired, key still controlled | `nym-key` within grace; afterwards only `continuity-key` succession |
| Key lost or deleted | No direct proof. With a retained continuity key, `case` succession still works; otherwise there is no succession, because the council keeps no mapping after its retention |
| Key compromised or authority revoked | A signature by the predecessor nym key never suffices. A separate continuity key is required, and a closed or conflicted case status blocks succession |

Disclosure is deliberate. A recipient of a succession proof learns the link
between the two nyms, and a scope limits the permitted effects, not that
knowledge. `case` successions therefore travel only to their audience over the
private exchange path.

### Succession and Scope: Implementation Recommendations

Planned refinement, 2026-10-28; implementation status is unchanged. Use the
[P013 reuse dispositions](013-whisper-social-signal-exchange.md#implementation-reuse)
and the existing `node:nym-core` owner instead of separate succession verifiers
in Whisper, Vault and relay code. The MVP verifier remains pure and does not
acquire a dependency on post-MVP case storage or delivery.

[P013-LLR-009 owns the portable case-succession presentation](013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification).
It supplies verified anchor/certificate inputs to this verifier, then checks
ordered acceptance and current case status separately. Reuse the existing nym
certificate representation and
[P032's cross-artifact verification contract](032-key-delegation-passports.md#shared-verification-operations);
P076 is one consumer precedent. Do not wrap
Whisper succession in a Messaging passport or accept its grant status as case
currency. A detached ADC manifest plus a P035 receipt can establish the anchor's
key/authority/lifetime binding under an admitted profile without disclosing the
private body; its result records reliance on that receipt signer. A missing
safe anchor proof is unresolved, not permission to fetch the private signal.
Presentation limits, safe assembly and network-denied host acceptance are
post-MVP LLR work, not additional completion conditions for P015-004.

The [Whisper family matrix](013-whisper-social-signal-exchange.md#portable-verification-profiles)
also applies that contract to signals, notices and manifest signatures through
their existing nym adapters. P015-005 freezes the minimum certificate/profile
evidence for both publication and auxiliary use, including their disclosure and
resource bounds; the common byte verifier does not turn one use into another.

Reuse `nym-core`'s canonical parsing, NFC refusal, canonical base64 decoding and
per-use signing-byte pattern, backed by `canonical-json` and
`crypto::verify_message_strict_base64url`. Add a closed succession signing-use
wrapper that removes only `signatures` and applies the prescribed domain; no
caller supplies an arbitrary domain or list of unsigned fields. Preserve the
existing certificate preimage, including its existing domain treatment. A
cleanup must not rewrite already signed artifacts or historical verifier rules.

The narrow verifier consumes the artifact, verified certificate/anchor inputs,
an admitted profile, expected audience and explicit evaluation time. In order:

1. Enforce byte/depth bounds, Schema Gate, canonical encoding, closed field
   combinations, and the scope/mode/purpose matrix.
2. Select the predecessor authorization from the verified line certificate or
   the verified anchor's continuity-key commitment; never infer it from a key
   presented in the request. Check the appropriate validity/grace bound and,
   for case scope, the verified anchor's case lifetime.
3. Resolve the successor key from its current verified certificate, check the
   artifact window and audience, and build the preimage once.
4. Verify both named signature roles over those same bytes using the closed
   Phase 1 suite. Return a typed authentic succession binding, not a publication
   permit or a statement that the case is current.

Keep three results separate: `AuthenticSuccession` (this verifier),
`AcceptedCaseSuccession` (LLR's ordered acceptance) and current authorization
(fresh LLR case status). An idempotency owner stores the verified artifact
digest under its scoped succession id: equal bytes replay, different bytes
conflict. A pure verifier alone cannot detect replay across process restarts.
P015-004 qualifies the replay decision with supplied prior state; LLR-007/008
own durable case replay. Do not put an in-memory seen-id cache inside the crypto
verifier and call it durable protection.

For P015-005, use one typed publication-use tuple and one matching operation
through issuance request, issuer narrowing, certificate and receiver checks:

```text
PublicationUse = (record_kind, schema, topic, disclosure_scope)
AuxiliaryUse = (signing_domain, declared_publication_context)
```

Match a whole admitted tuple using the owning profile's topic rules. Never
match four independent sets or infer auxiliary permission from publication
permission. The new closed profile must adapt at its boundary; the old
signal-only profile keeps its exact validation. Golden and negative fixtures
are shared by producer and consumers, including crossed tuple fields, altered
signature roles/preimages, a manifest presented as publication, wrong audience
and missing anchor proof. The two uses share cryptographic mechanics, not grants.

### Succession Tracker

`P015-004` is MVP scope: it must close before the MVP release, not as a
post-MVP follow-up.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-004 | Replace `nym-succession.v1` with the narrow v2 successor (MVP) | done | P015-001 | `nym-succession.v2` schema with the fields, closed enums and the two-signature preimage above; v1 schema, example and acceptance removed; inline references in `nym-certificate.v1` and `nym-renew-request.v1` removed. A semantic verifier in Node covers both authorization modes, the grace bound for `nym-key`, the current successor certificate, replay and the `case/anchor` rule; the successor signature is accepted only on this possession-only path. Negative fixtures: one signature only, signatures over different bytes, `nym-key` after grace, continuity-key mismatch, extra fields, expired `not-after`, a reused `succession/id` with different bytes, a `case` succession without `case/anchor`, a `line` succession with it, and a successor signature presented to a publication verifier. MVP covers `continuity-key` mode only at the verifier level: a pure decision over a given anchor commitment and revealed key, with golden vectors. Vault custody of continuity keys, case state, private delivery and the Whisper flows are post-MVP in P013-LLR-006–008. Follow the pure verifier sequence and shared byte-law fixtures in the implementation recommendations; supplied replay state remains separate from durable LLR runtime. |

### Embargo Authorship Scope Tracker

P035-019 freezes `whisper-source-profile.v2`, the extended contextual certificate
and the domain-bound manifest input as prerequisites for admission receipts.
The shared exact-use matcher and negative producer vectors exist in that slice.
The decision-v1 issuer rejects the new profile before effects. P015-005 uses
the versioned v3 exchange for the v4 exact-use profile.
The 2026-10-29 P035-019 A–E qualification covers the receiving input contract and
synthetic full/detached producer/inspection, not that issuer exchange. See
`node:docs/audits/ACCEPTANCE-P035-019-2026-10-29.md`; no P015 runtime gate is
promoted by the receipt qualification.

The [P015-005 exact-use decision](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#p015-005-exact-use-profile) defines the v4 contract for the gates below.

Post-MVP; independent of the narrow MVP verifier in P015-004. The existing
contextual profile remains restricted to `whisper-signal`/`whisper-signal.v2`.
A key's ability to sign is not permission to publish another kind.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-005 | Issue and verify explicit notice and manifest scopes | done | P015-001; P015-011 | Freeze and version a closed contextual profile with authorized **tuples** of `(record/kind, schema, topic, disclosure/scope)`, never independent lists granting their Cartesian product. Issuance requests, issuer policy, certificates and receiving verifiers preserve the same tuple. A separate domain-bound auxiliary use permits `whisper-embargo-manifest.v1`, checked against its declared publication context, key and validity at admission; it grants no Agora publication by itself. Reuse P015/P081 signature and scope verifiers. Negative fixtures substitute kind/schema/topic/scope, present a manifest signature as publication, and use an ordinary signal-only certificate for notice or manifest. Positive fixtures admit the manifest and verify an explicitly scoped notice grant with typed content refusal. Predecessor profiles retain their frozen byte laws. ADC consumes this grant; this task does not depend on ADC runtime. Use one typed tuple matcher across request, issuer and receiver, with separate auxiliary-use admission; preserve the old profile's golden/refusal vectors. Reserve notice identifiers and vocabulary. Qualify the federation-scoped publication law by read-only Agora inspection on a fixture profile. HTTP ingest is outside this gate. Report the grant verdict separately from the content refusal. ADC-007 owns production notice admission.  Formal macOS offline-consumer qualification: `node:docs/evidence/portable-admission/2026-11-22-exact-use-qualified/README.md`. |
| P015-005-ADC | Exact auxiliary issuance for ADC audience manifests (child scope of P015-005) | done | P015-001; P015-011 | Preserve the exact `(whisper-release, whisper-embargo-audience-manifest.v1, topic/key, single-audience, embargo-audience-manifest)` tuple across request, reviewed issuer policy, certificate and actual author signer. Contract/signature fixtures and actual issuer request-selection/replay component tests are implemented; signed v4 `scope/requested-uses` selects both exact manifest roles and valid issuer signatures cannot overgrant or undergrant. The actual applicant/Vault also freezes the requested tuple through signed preparation, protected-state recovery and readback, preserving the explicit recovery-current gate. The protected source owner now reserves independent openings before preview and retains all signed M_A with its source result. The explicit reference-only source-to-S026 transfer is implemented with saved source-scope replay, with its original owner and horizon. Qualify the complete real issuance plus protected S026 all-or-none M/M_A preparation, with no default/Cartesian grants or fallback to the old LLR manifest/publication scope. This child does not close the whole P015-005 or ADC runtime. See [ADC continuation](013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-execution-continuation). Qualify explicit v4 selection for both manifest uses with native issuer custody on macOS, one atomic prepared output for M and the complete M_A set, and an independently configured offline recipient. A separate formal verdict confirms actual native encrypted-media issuance, a protected complete set and network-denied inspection after local WSS/INAC delivery. See `node:docs/evidence/portable-admission/2026-11-22-exact-use-qualified/README.md`.  The ADC-001 campaign independently qualified source consent. See `node:docs/evidence/private-case-continuity/2026-11-23-adc-source-consent/README.md`. |
| P015-005-ADC-V6 | Author's detached manifest for a full-record v6 source | done | P015-005-ADC; P015-011 | Ordinary v6 issuance and host signing freeze the [approved manifest](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#auxiliary-manifest-for-detached-v6-proof) before the source signature leaves custody. Verify exact tuple, consent, restart and horizon. Refuse missing auxiliary use and mismatched case or original. Qualified on SQLite and stock Synapse with ordinary v6 issuance, exact full-record custody and an independently verified detached manifest. `node:docs/evidence/whisper-publication-revisions/2026-12-04-adc-v6/README.md`. |

The [S026 detached ADC source](013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-source-custody)
uses both the predecessor `embargo-manifest` tuple and the independently
requested `embargo-audience-manifest` tuple. Both must be present in the exact
profile and certificate for that topic. Selecting this source form grants
neither tuple. Its component scope does not complete the issuance gate.

P015-005's gate also freezes bounded certificate/profile evidence for the notice
and manifest uses under the [P032 contract](032-key-delegation-passports.md#shared-verification-operations).
Scoped fixture producers and network-denied consumers cover both uses. The
native ADC handoff uses local WSS/INAC. Issuer, profile and receipt-witness
trust come from the receiver policy.

Both tracker rows include the shared primitive/refusal fixtures and the
[milestone convergence gate](013-whisper-social-signal-exchange.md#milestone-convergence-gate),
within their own MVP or post-MVP scope.

The profile contract is owned here and detailed in the
[contextual continuation](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#notice-and-embargo-manifest-scope-extension).

## P081 Scoped-Claim Adoption

The certificate baseline now has one reusable, suite-neutral verification adapter in
Solution 043. `orbiplex.nym-ed25519-cert.v1` verifies an allowlisted council
signature, certificate validity, possession of the certified nym key, supported
predicate scope, and fresh local revocation evidence before returning scoped claim
evidence. It does not turn the certificate into a capability and does not claim zero
knowledge.

The first adapter emits only `nym/certificate-current` and, when the certificate
explicitly supports it, `nym/context-authorized`. Its durable nonce runtime binds a
presentation to request digest, audience, context, expiry, and linkability. The first
suite rejects nullifiers because this certificate profile cannot prove their domain
separation. Stronger unlinkable suites and richer verifier-local non-revocation remain
post-MVP work under P081 rather than hidden extensions of this certificate baseline.

[P112-010](112-nymosium.md#late-context-binding) explores a separate
post-Alpha profile. A node would obtain a private credential in advance
and prove the exact Whisper context at publication without contacting
either issuance office. Require [one effective source per scope](112-nymosium.md#late-context-acceptance)
across credentials, renewal and recovery. The [late-binding reset](112-nymosium.md#epoch-secret)
revokes publication credentials and withdraws the binding's existing
source weight at the holder's request, including after compromise.
[LC02](112-nymosium.md#reset-cases) tests this without a sanction.
Only the research profile defers replacement to a later epoch.
Compare [influence leases](112-nymosium.md#holder-lease) with private counting.
Suspending weight when a holder goes offline requires a new counting
profile agreed with P013. Alpha keeps the existing source lifetime.
Both on-demand and batch certification still require the exact context
at issuance. An absent context never acts as a wildcard.

## Opinion and comment credentials {#discussion-credentials}

**Post-Alpha proposal, 2026-12-29.** [P112-014](112-nymosium.md#authorship-continuity)
distinguishes the nym a reader recognizes from the right to sign one
kind of act. Keep the existing participant profiles and the Whisper
certificate unchanged. A valid Whisper credential never authorizes a
comment or rating.

Reuse S026 key custody, P015 possession checks, prepared issuance,
renewal and status handling. Use the P112 split issuer and private
reservation boundary. Keep one protected local binding for the selected
principal, federation, admitted profile, kind and exact scope. A narrow
nym uses an independent key. Do not copy a participant identity, a
private reservation or an unrelated succession chain into a public proof.

For an opinion, bind the exact [P026 primary resource](026-resource-opinions-and-discussion-surfaces.md#authorship-continuity).
Bind its shared rating epoch and cutoff independently of this
credential's lifetime. Reserve openings, advances and existing lines
[privately](112-nymosium/authorship-continuity.md#scope-retention-review)
before contacting the issuer. The independent final-ID verifier
releases the [detached advance proof](112-nymosium/authorship-continuity.md#opinions)
only for the final signed ID after a unique private commit.
The credential alone cannot advance the rating.
For a comment, bind the verified [P035 thread or one-use opening](035-agora-topic-addressed-record-relay.md#discussion-admission).
Certify the allowed operation, topic, kind, schema, audience and disclosure
together. A later P112-016 persona may provide wider public recognition.
It still needs a separate exact grant for each scope. Never infer one
from an omitted field or construct one from independent allowlists.
Within a thread a valid credential may cover several replies under
the same terms only until the verified root's common reply deadline.
Reserve one author line per holder and verified thread
across devices. A root opening consumes that author's slot on finalization.
Require current status and a distinct signed act proof for each reply.
A current credential covering the effective policy needs no issuer
round trip. Stale or insufficient evidence stops the reply. Never
reuse a consumed nonce or an opening grant.

Keep the public author line through short renewals. When a key changes,
require a verified successor proof within the same boundary. A private
reset that breaks continuity cannot claim the old line. Recovery must
reconcile the current predecessor, status and private reservation before
signing. No ticket, renewal or reset grants a second rating in the
same rating epoch. The next rating epoch permits a new first rating.
Never carry a narrow rating key across that boundary or authorize
replies after close. Retain independent historical verification.

P015-015 must bind these decisions to a reviewed proof version before
Schema Gate. Exercise the credential legs of [AU01–AU08](112-nymosium/authorship-continuity.md#acceptance)
with independent counters, scope substitution, conflicting successors,
lost replies, stale backups and restricted re-enrollment. Keep the
issuer vectors independent of P035 runtime admission.

## Publication across epochs (DOK-01 r1) {#publication-context}

[P015-012 revision 1](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#identity)
separates the grouping policy, one epoch's permission and the
exact use selected under it. A continuing case can have different
eligible sources in each epoch. Both issuer fronts must adopt
the authenticated order live, keep replay and quota decisions
across handover and prove status covers issuance before return.
The [joint design decision](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#decision)
also freezes [ADC-015](013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting).
Require current one-source assurance and at least N + 1
distinct effective sources in the selected audience in every epoch,
including e0. Do not remove the author's source. Order publication
stops by signed policy cuts. A stop alone cannot remove existing influence.
The B1a input is the design decision. Delivery,
migration and end-to-end acceptance follow separately.

### Accountable issuance timing (DOK-04 candidate) {#issuance-timing}

[P015-014 timing r1](015-nym-certificates-and-renewal-baseline/accountable-release-window.md#planning)
works backwards from each covering cut. Test consumption against
the ticket, then reserve review and effective use within the signed
result's own lease. Bound the reader's last possible use separately
from delivery of a withdrawal. The proposed
[TW01–TW08](015-nym-certificates-and-renewal-baseline/accountable-release-window.md#acceptance)
extend the diagnostic inputs to EC08. Route and format costs remain open.

### Quotas and capacity (DOK-06 candidate) {#issuance-quota}

[P015-020 r1](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#units)
uses one subject allowance q per federation and epoch across
contexts, devices, keys and issuer fronts. Prove space for each
eligible subject's full q in every context it can use and in the
shared pool. Keep the signed 2048 limit per context and epoch.
Eligibility keeps no second tally by context. In Alpha require
both [successor holds](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#replacement)
only for a fresh continuation. Cap them at 300 seconds from the
first hold. Confirm both L purposes and the separate clocks for
charges, occupancy and work under the [P112-001 r4 candidate](112-nymosium/alpha-baseline.md#r4-accounting).
Under [IQ02](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests)
open q only for a verified binding already live at budget opening.
Preserve one balance and work count across uninterrupted changes.
At the last binding's end erase those totals. Without a continuous
total, first enrollment, re-entry and enrollment after state loss
all wait until at least the next opening. Keep timely standalone
withdrawal available.
Separate first-issue rights from refunds. Exclusion on either
status axis leaves all three units unavailable through epoch
end, even if the signer later proves it never signed.

### Source withdrawal and replacement (DOK-07 candidate) {#source-withdrawal}

[P015-021 r1](015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#authority)
separates renewal, standalone withdrawal and replacement. The
issuer checks the exact predecessor under the private entitlement.
In Alpha refuse planned replacement before stopping S. Offer
standalone withdrawal followed by a separate request after
verified exclusion and drain. Promise no successor. Retain
planned replacement as an EC07 comparison only. Apply the
[same cutoff](015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#last-stop)
to both stop intents. A holder request binds at durable issuer
application. Until the outcome is proved, retry the same authorized
standalone stop in each eligible round. Resolve earlier writes first.
When no opportunity remains block new tickets and renewals without
claiming map exclusion. If only the approval expired and time
remains, the holder can authorize a fresh standalone stop.
Keep the issuance block. A retry cannot reopen expired pickup.
Keep key-loss recovery separate from authority to publish.
Cover possible signatures even after loss of the renewal result.
After a stop require [fresh authority](015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#continuation)
for any later attempt. At most one signed successor per binding
and epoch across both paths.

### Participant publication (DOK-09 candidate) {#participant-publication}

[P015-022](015-nym-certificates-and-renewal-baseline/participant-publication.md#acts) binds the act to the approved use.
Check one private owner proof at selection, applicant projection
and authorship readback. A verified certificate or an operator
grant alone cannot admit participant work. For one exact signal
tuple require a certificate covering publication, correction
and retraction together. Preserve that scope on renewal. Require
separate authority, consent and signature for each act.
Preserve both older recipient checks on older exchanges.
Review the opening witness before a first publication with P112.
Apply the two-clock rule only to admitted deferred intake.

### Shared status and epoch closure (DOK-05 candidate) {#cohort-status}

[P015-019 r1](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#coverage)
separates the private check of committed issuance from public
evidence of complete application. Verify both axes and the
scope assurance on one signed head. A late proof of application
can complete closure. A mandatory instruction that still needs
a deleted link leaves that epoch without a final. A lost pending
holder request alone does not. Require proof of the complete
issuer order and mandatory streams. Keep that distinction
in WB06 and WC05. Recover each committed publication byte for
byte. Order correction against the atomic issuer write, even
before publication. Include the visible absence of a final in
N17 before accepting the proposed schedule. Compare [V5 and the
unpublished aggregate](112-nymosium/alpha-baseline.md#r4-closure)
with the r3 limits. Both DOK-05 and DOK-06 require the
[P076-048 r2 check](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view)
before using the new profile.
On a [profile change](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-switch)
verify a grant or ordinary signed skip for every preceding r1
position of each continuing P before D1. Gate additions under
the [same rule](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change).
Use the successor's grant key only after verified startup on
the [selected file](105-swarm-genesis-founding-ceremony.md#nymosium-file).
Check the ordinary predecessor quorum under its separate r2
mandate and agreement on the raw digest before startup.
For [site statements and closures](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
use the dedicated site key pinned in the incoming issuance
target. Check every assigned duty. Refuse K1, K2 or the registry
key in that role. Require the complete comparison at every
non-Genesis r2 step, including locally skipped steps on restore.
[One excluded site](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
can complete an intermediate link only. Neither that proof nor
ordinary offline startup can activate grant signing. [F016](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
concerns pack files only. Preserve EC03 for grant conflicts.
Enforce the existing P015-012 cut interval at each effect.
For [staged grants](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-staged)
check the original signer in the authenticated order and the
entire grant under the successor. A change of signer cannot
release an ordinal. After a [failed switch](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery)
both offices require current coverage, the intervening grants
or skips and every applicable stop. Keep the outage in the trace.
In the P076-048 r2 candidate the issuance target designating
the current key must explicitly authorize [a late skip](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip).
On migration the rule starts with the epoch opening at K1's
binding end, even if the successor starts later. Verify the
[existing P015 order](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grants)
through each former signer's terminal head. Prove exclusion
for a key that never had access. On [same-key return](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return)
require an intact history, exclusive access through the writer
at signing and resolution of every command in flight.

**P076-048 r2 candidate · F009, 2027-01-02.** For decisions
signed under r2, P015 accepts the [confirmed append](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command)
as the decision point. In Alpha pin eligibility as registry
operator with a separate confirmation key and an order that
cannot roll back. Require independent control from grant signing,
including recovery. If eligibility cannot meet that condition,
pin a separate independent operator. The issuer keeps its own
copy and reports every mismatch. Confirm the exact entry at
its position under the signing mandate before release. Each
recipient requires proof. Keep it outside
G and both predecessor links. Preserve staged r1 entries and
the original P015-012 digest, stop and fork rules.

Settle each pending ID before return, handover and each late
skip, even on continuous service. Recover the confirmed entry
or prove absence and permanently close that ID against the
complete order with all competing writers fenced. Neither a
signature in memory nor a lost reply decides the outcome.
Do not sign the same command again. Missing evidence defers.
A contradictory authentic signature suspends under [EC03](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grant-orders)
even without confirmation. A copy with the same decision and
links leaves the one confirmed entry intact. Investigate any
separate release. Defer use on a copy seen before a matching
grant commits. An empty position earlier in the epoch does
not contradict a later timely entry. Check [final absence](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command)
after expiry before any late skip. A proved empty position and
an escaped grant from a closed command then suspend the order.
During registry loss require a fresh cut over the proved
unchanged order under continuous exclusive control.
Otherwise miss the cut. No new decision can commit during the
outage. An unresolved administrative stop withholds dependent
cuts across closure of its command ID.
Allow the responsible authority to resolve it without waiting
for a withheld cut. A confirmed stop stays irreversible.

Append one signed and confirmed skip
for the next fully elapsed epoch only when the complete order
proves it has no decision, whatever the cause. Refuse a fresh
grant at or after its epoch end without occupying the ordinal.
A grant recorded before then keeps its place even if delivered late.
Keep the two predecessor links. The opening cut can attest a
complete log before every ordinal has a decision. Both offices
defer use until a current cut covers the whole required chain.
In NR02/04/11 a timely cut verified at 172801 can support
ordering G3 then for use at 173100. If K2 missed cut 172800,
order G3 after cut 173100 and first use it at 173400.
Repeat EC02–03 for ordinary rollover without restart separately
from the [empty epoch](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests),
[confirmation](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-confirmation-tests)
and [return controls](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests).

### Routes for accountable issuance (DOK-03 candidate) {#whisper-routes}

For [S010-001](../60-solutions/010-anon/whisper-accountable-routes.md#purposes)
declare the logical issuer and purpose separately from the authorized
transport peer. Preserve the ticket's reply key across recovery.
Never use an incoming origin node address as the response capability
for this profile. Verify current coverage from a common status view
before return. Include both private directions, both scheduled
public transfers and the common verification point in DOK-04.
Supply the actual start and expiry of the protected return. In WR08
compare the applicant-side intermediary's observations with public
certificate times, including a single renewal. Compare selective
loss on the private path and on each public path. No redundant
fetch can authorize an older cut or a second issue. Submit the residual
inference to P112 for review before use.

## Standing persona credentials after Alpha {#persona-credentials}

[P112-018](112-nymosium/persona-proof-feasibility.md#relations) reviews
the [holder proof](112-nymosium/nym-personas-and-operation-proofs.md#holder)
for several separately revocable grants on one selected public key.
Under [G1–G6](112-nymosium/nym-personas-and-operation-proofs.md#gates)
verify holder continuity from the private entitlement through the
one-use commitment, ticket and sealed binding to the registration.
Serialize first issuance by entitlement and first registration by
key independently. Check both on renewal and succession. Joint
signatures alone cannot establish holder equality. Keep participant
consent on the private leg. Preserve one sealed binding
per certificate and one execution instruction per authorized act.

Verify positive preparation for the same request without receiving
a digest used for counting. The counter sees no clear use. In the
frozen P112-017 r2 control, eligibility checks the exact use at
issuance and the issuer checks it at redemption. In NP04 compare a
losing second author with local abandonment, including after restore.
Only a successful preparation can lead to contact with either office.

**[P112-017 profile H on r2, draft 1](112-nymosium/persona-privacy-baseline.md#h-profile).**
Pin one of the [four configurations](112-nymosium/persona-privacy-hidden-use.md#profiles)
per run. Both `r2` and `r2+hold` retain the clear eligibility leg.
For `H` and `H+hold` test the proposed
[issuance boundary](112-nymosium/persona-privacy-hidden-use.md#issuance).

1. The participant signs a fresh hiding commitment. Eligibility
   checks membership, target-independent limits and proof of
   compliance with the complete applicable P113 state. Its part
   ends at qualification. Charge the issuance quota once there.
   Give it no target index or later signal of redemption, consumption,
   issuance or use. Keep the opaque handles until the common L cutoff
   for that schedule regardless of use.
2. The issuer verifies the exact use against the opening and
   serializes single consumption across its replicas. It receives
   neither a participant identifier nor the clear effect instruction.
   Preserve the one-act custody boundary. Keep the opening and
   exact use out of the inner `sealed/binding` seen by X1.
3. Check current authority locally at consumption and before
   release. At handoff and effect admission require evidence for
   the current five-minute status round on both fresh issuance and
   reuse of a grant. Recheck after a round change. Defer on missing
   or stale evidence. Never query eligibility to resolve the outcome.

In NP02 change the use after preparation or omit a restriction
effective in the current round. Refuse either substitution. In NP09
require unused and redeemed tickets on the same public L schedule
to remain indistinguishable to eligibility in `H` and `H+hold`.
Include retries, lost answers, restore and erasure. Require
separate [NP08 withdrawal evidence](112-nymosium/persona-privacy-hidden-use.md#withdrawal).
For [P112-025](112-nymosium/hidden-use-counting-experiment.md#handles)
supply P112-027 with the expected grant and source transitions.
Compare a spent but unpublished grant, an expired grant with live
weight and a renewal on the [same source](112-nymosium/hidden-use-counting-experiment.md#continuity).
Verify the complete issuer path against independent obligations.
Several grants for one source still yield a single contribution.
Test the [qualification checkpoint](112-nymosium/hidden-use-counting-experiment.md#coverage)
before any ticket leaves eligibility. Dropping even one potential
handle or a matching issuer record must fail coverage. Preserve
ordinary P015 validity and revocation tests without reporting
individual I3 matches. Both proof and enforcement remain unqualified.

For NP03 test distinct signer contributions to identical holder
inputs at enrollment. On every renewal require proof of the same
certified secret and the same authenticated entitlement as in the
current credential. Switch issuance endpoints before, at and after
the original E in a continuous renewal chain. Refuse a copied
credential and matching secret under another entitlement. Never
recover erased signer input. An expired credential alone cannot
restart a chain.

Keep the entitlement reference and
[lineage floor](112-nymosium/persona-privacy-baseline.md#lifecycle)
private to eligibility on the issuance path. Apply the prior bound
at every use, including after renewal. Require a proved horizon for
the hidden scope at private reservation without a per-use query to
eligibility. Defer on uncertainty. In NP10 test expiry of M with
outstanding offline authority. After B test both refusal to reassign
a retired key and acceptance of a provably fresh one.

Keep the fresh-key rule for existing Whisper profiles. Version the
request, issuance, status and presentation contracts where necessary.
Test simultaneous grants, lost replies and independent withdrawal.
A valid key alone cannot extend an expired grant. Key retirement
must also stop new uses under still-current credentials. Do not
import an old context map or widen a grant on renewal.

### H source checks for a coordination decision {#h-coordination}

**P112-025 r2, 2026-12-31.** Supply the same admitted source and
status inputs to [HA01–HA04](112-nymosium/hidden-use-counting-experiment.md#action-tests).
Reuse private order for both [purpose-specific choices](013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions).
For [MS01 and MS03](112-nymosium/private-threshold-counting.md#suggestion-tests)
attest at most one source per participant, context, audience and
epoch under one issuer and profile, including reset and renewal.
Reject incompatible limits. Require N + 1 for the common
reminder decision in every admitted epoch. Include a consenting
requester's own source. Never identify requesters to P015,
make individual exclusions or join epochs. Missing continuity
evidence defers the decision.
Keep only continuously eligible originals from the cut. In
[HA02](112-nymosium/hidden-use-counting-experiment.md#action-cuts)
an I3 correction covered by the cut can restore weight. One
covered later cannot add weight to the pending decision. Check
that a second continuously eligible original preserves one
source when the first is lost. In the acceptance tick use
witnessed order. With complete coverage
exclude an original if its withdrawal could have preceded commit.
Apply exclusive expiry and deduplicate only surviving sources. Prove
complete intervening history. Do not issue the r1 pair or expose
a retraction-dependent stop for a known individual loss. Never
redeem a grant to fetch a prompt, change either permission or
learn the result. Test [HI01](112-nymosium/hidden-use-counting-experiment.md#action-issuer)
before, at and after grant expiry, including reminder-only H.
A new author publication still needs its own exact authorization.

<a id="h-release-authority"></a>

**P015-017, [review plan r1 frozen for design](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#decision), 2027-01-01.**
Review [independent release evidence](013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release)
under the ADC-014 design before the synthetic reference runs.
Check the author's power to approve the exact terms, payload
and audience, the executor's authority at commitment and the
separate binding of the verified evidence revision. A grant
for an original cannot authorize a different publication.
For [P112-027](112-nymosium/hidden-use-finite-experiment.md#references)
return the expected eligibility and grant histories independently.
Review the same E inputs independently of [P035-023](035-agora-topic-addressed-record-relay/independent-release-verification.md).
Separate [registration](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#opening)
from [current authority](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#current).
Only a completed, authorized condition can survive the issuing
lease. The executor uses its own mandate at commitment. Neither
the opening grant nor a retained preparation can substitute.
Symbolic HI01 evidence covers observable fields and ordering only.
Review new signing uses separately before [P112-029](112-nymosium/hidden-use-protected-experiment.md#routes)
measures actual presentations, including renewal and restore.
Return a distinct finding bound to the [sealed manifest](112-nymosium/hidden-use-protected-experiment.md#manifest)
and scope of the nominated artifact
to [P104-033](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#preflight).
For E identify what binds the approved issue in place of a
counting condition and the accepted publication evidence in
place of a threshold attestation. Check confirmation and prior
authorization separately. No source count remains reachable.
No existing auxiliary signing use or exact threshold proof covers
these new purposes. The pair rules below apply to r1.

**Control model only, 2026-12-31.** The [P112-025 r1 decision](112-nymosium/hidden-use-counting-experiment.md#design-review)
excludes pair emission in H and H+hold. For [P013-COORD-001](013-whisper-social-signal-exchange.md#private-coordination)
reuse the [contextual profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#source-profile-and-ordering)
as the clear reference. Keep admission distinct from current weight.
Verify the complete local inventory, authenticated publication time,
renewals, current revocation status and admitted retractions. A live
grant alone cannot supply weight. Grant expiry alone cannot take it
away. Exclude ineligible contributions before reducing to one source
per context, audience and epoch under one issuer and profile.

[P013-COORD-002 r1](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
uses a dedicated case-key command after registration. The publication
commits the same kind of key and authority for every choice. Keep
participation out of the exact grant, ticket, spend, renewal and
nym publication. No issuer call or new nym signature on a change,
even with a valid cached grant. Check [HI01](112-nymosium/hidden-use-counting-experiment.md#issuer-observations)
before, at and after expiry. Retraction and issuer revocation
remain separate.

P015 supplies protected inputs. P013 owns the participation rule,
minimum and emission authority. P112 applies I3 inside the private
comparison. Never ask an issuer for the affected group. No lookup
of a source's private eligibility, public I3 slot update or extension
of the [H retention limit](112-nymosium/persona-privacy-hidden-use.md#withdrawal)
follows. Keep ordinary issuer revocations independent.

At first emission require the current H round, a complete inventory
and status at most 300 seconds old, subject to any earlier deadline.
A collection lease alone cannot authorize emission. At atomic
acceptance sample the clock again. Verify the epoch, current cut,
authority, terms, effect and status heads. Recheck the source heads
as of that cut and prove continuous validity of every pinned source,
representative and permission through acceptance. Authenticate the
full intervening prefixes. Withhold on any effective, audience-visible
retraction in scope between evaluation and acceptance, even of an
uncounted report. A new report alone or a private withdrawal on an
uncounted original leaves the basis intact. No replacement or
recount. A policy refresh must preserve [epoch terms](013-whisper-social-signal-exchange/long-lived-rumors.md#participation-terms).
Require the [P013 order](013-whisper-social-signal-exchange/long-lived-rumors.md#participation-order)
from the counting cut through evaluation and pair acceptance.
Status freshness cannot close a gap in permission history.
A fresh preparation just before the boundary does not
cover a commit at or after it. Defer on uncertainty. Refuse a
proven substitution, rollback or fork. Preserve the durable
first-emission marker on restart and projection rebuild. Verify
later deliveries at the original point without consulting a
current source list.

For [HC01–HC08](112-nymosium/hidden-use-counting-experiment.md#coordination-acceptance)
exercise ages 299, 300 and 301 seconds with independent round checks.
At 300 the age test alone passes. A previous round still fails.
Also test a current signature over an incomplete snapshot, expiry
after preparation and an imported claim on a replica with missing
history. No case can obtain a fresh pair from stale or partial data.
The current v2 protocol and Gate B evidence keep their original scope.

## Benefit claims after key retirement {#benefit-binding}

[P114-002](114-private-reputation-and-benefits-across-nyms.md#collection)
proposes a private receipt authorized while the signing nym is live.
Bind the exact accepted act, private `share/ref`, hidden beneficiary
commitment, purpose, class, earning period and fresh award return
public key before retirement. Verify the source owner's countersignature
over the same fields. PB01 rejects a substituted share even when the
act and award amount match.
Keep that receipt separate from issuance transcripts, public succession
and renewal. PB01 must work without the old signing key. PB09 must
refuse a new binding claimed after deletion. A claim proves no right
to speak as the retired author. Existing certificates remain unchanged.

## Optional Confidential Affiliation Attestation {#confidential-affiliation-attestation}

Proposed post-MVP direction (2026-11-04); no runtime or new credential-suite
claim. P015 owns the identity binding, consent and attestation profile;
[P013-ADC-010](013-whisper-social-signal-exchange/author-disclosure-conditions.md#confidential-affiliation-review)
owns its optional use during a human disclosure decision. Neither task changes
contextual source eligibility, source counts or existing alpha/MVP completion gates.

### Decision and invariants

A consenting author may ask a locally admitted assessor to check a specified
relationship to a resource and issue a minimal signed result to explicitly
authorized recipients. The assessor may be the nym issuer, but issuance authority
does not automatically grant affiliation-assessment authority. An assessor related
to the resource must disclose that limitation to the consenting author; the
author may choose another admitted assessor or leave the check unperformed.

Keep three proofs separate: control of a participant/nym binding; evidence of a
specified affiliation; and any later interpretation of interests or intent.
A root `participant-id` is not proof of civil identity, employment, ownership or
representation. Such claims need separately admitted evidence with explicit
provenance, coverage and effective time. A model suggestion is not that evidence.
No attestation claims deception, absence of conflicts, truth of the rumor or
psychological independence.

Consent must precede identity/evidence acquisition and bind the exact assessment
scope: signal binding, resource (reuse P026 `resource-ref.v1`), relationship rule,
assessor, evidence sources, purpose, validity and retention limits. Consent to
perform the check and consent to disclose its result are distinct authorities;
both must be explicit before their respective effects. Recipients and result
granularity are fixed by the latter. No consent, refusal to consent and an
unavailable assessment confer neither suspicion nor an independence badge.
Publication, ordinary participation and protected access must remain available
on the existing rules without this optional check.

The closed semantic outcomes proposed for contract freeze are:

| Outcome | Exact claim |
|---|---|
| `relationship-confirmed` | Admitted evidence establishes the specified relationship under the pinned rule and time scope. |
| `not-found-in-scope` | No matching relationship was found in the named, bounded evidence scope; this is not a universal absence claim. |
| `indeterminate` | Evidence, identity binding, coverage or freshness is insufficient or contradictory. |

`not-assessed` is a consumer state, not a signed negative finding. A private
workflow may distinguish withdrawal, unavailability and refusal internally, but
must not expose the author's reason for not proceeding. Missing material never
becomes `not-found-in-scope`. The latter requires completion of the declared
bounded check; even then the coverage limits remain attached to the result.

The assessor learns the authorized linkage in this first profile; encryption in
transit does not hide it from that assessor. Reuse contextual P015 mapping erasure
and S026 custody boundaries, without extending issuer retention or reconstructing
erased maps. A later check needs newly volunteered binding evidence when the
original is gone. Assessment inputs, mappings, backups and private diagnostics
have an explicit bounded lifecycle; portable results must not embed them.
Withdrawal stops new acquisition and disclosure once accepted by the responsible
owner, but cannot make an already authorized recipient forget a received result.

### Implementation recommendations

Use a thin affiliation profile over existing operations, not a second identity
registry, generic deanonymization endpoint or new transport. Consult
`node:docs/development/reuse-index.v1.json` and confirm candidate contracts in
code before adding helpers:

- Reuse P015 contextual possession/binding verification and the
  [P081/S043 scoped-claim adapter](../60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md).
  Freeze an explicit, domain-separated auxiliary use; current nym publication
  permission and the adapter's existing predicates do not authorize it. Preserve
  independently admitted assessor trust, request/audience binding, nonce/replay
  checks and the distinction between historical signature validity and current use.
- Compose a pure evaluator over supplied evidence and explicit time, then a
  hosted service for consent, evidence acquisition and issuance. A pending check
  gets no output authority. Reuse existing signer/key providers and Schema Gate
  boundaries; do not introduce a second crypto implementation or algorithm selector.
- Reuse P015 private exchange and S023 AD/S017 INAC for exact recipients,
  idempotent requests and bounded recovery. Delivery admission is not consent to
  assess or disclose. Recheck live authority before acquisition and result handoff;
  timeouts and restart never turn a pending result into a successful finding.
- Apply [P032's bounded verification contract](032-key-delegation-passports.md#shared-verification-operations)
  to a private result package: carry the required assessor verification material
  within fixed byte/item/work limits, admit trust locally, and refuse missing or
  stale evidence without fetching identity data. Reuse P076's carrier lessons,
  not Messaging grant semantics. New zero-knowledge or anonymous credential suites
  remain separate P081 work, not a prerequisite or a claimed property here.

Candidate internal shapes, not new schemas created by this amendment:

```text
AssessmentScope = (request_id, protected_signal_binding, resource_ref,
                   relationship_rule_digest, evidence_scope, assessor,
                   effective_at, assessment_consent_ref)
DisclosureScope = (recipients, allowed_result_fields, not_after,
                   disclosure_consent_ref)
AffiliationResult = (assessment_binding, outcome, coverage,
                     evaluated_at, not_after, assessor, policy_digest)
```

Contract freeze must specify authenticated, purpose-scoped signal binding and
exact nym possession checks so a result cannot be substituted between authors,
signals, resources or recipients. A private `record/id`, root identity, reusable
cross-context handle or predictable identity digest must not escape in the result.
If an authorized recipient cannot already see the signal, use a scoped opaque
binding with authenticated resolution only inside that recipient's authorized
view; an opaque string alone is not a proof. The assessor need not receive rumor
text when the bounded check can operate without it. Reuse the existing consent
and classification owners; assessment authority must never double as permission
to retrieve other authors' protected rumors.

### Trade-offs, failures and open questions

Minimal signed results reduce disclosure to recipients, but concentrate knowledge
and trust at the assessor. Even a correct relationship flag may identify a lone
employee or expose a whistleblower. Default result access is private and narrow;
no public badge, raw proof bundle, log, notification preview or stable identity
hash may bypass the disclosure scope. Policy must refuse or reduce output when
the approved audience/granularity still creates unacceptable identification risk.

Stale, incomplete or conflicting affiliation data can mislead; bounded coverage,
expiry, explicit uncertainty and an author-visible correction/reassessment path
are required. Compromised assessors and colluding recipients remain residual
risks. An employment link may explain first-hand knowledge rather than discredit
it. Repeated resource probes could reconstruct a person's affiliations: purpose
binding, request budgets and no bulk lookup surface are required.

Before implementation, settle the first relationship vocabulary and admissible
evidence sources, assessor admission/recusal policy, numerical freshness and
retention limits, and the concrete anti-substitution binding. No universal civil
identity or affiliation database is assumed. These decisions belong to P015-007;
they do not justify retaining existing contextual mappings longer.

### Confidential affiliation tracker

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-007 | Freeze optional confidential affiliation profile | todo | P015 contextual authorship; P081/S043; P032 | Pin separate assessment/disclosure consent, explicit auxiliary scope, assessor admission, evidence coverage, closed outcomes, signal/nym/resource/recipient binding and numerical privacy/replay/retention budgets. Pure fixtures cover swapped bindings, self-supplied authority, possession mistaken for affiliation, incomplete scope, stale/conflicting evidence and consent refusal without adverse inference. Review the single-employee whistleblower and malicious-assessor cases. No new schema or runtime claim until this gate closes. |
| P015-008 | Compose private assessment and bounded verification | todo | P015-007; P015-002 | Reuse hosted service, scoped verifier, signer, consent/classification, erasable custody and AD/INAC. Prove refusal before acquisition without consent, separate result-disclosure authority, withdrawal/expiry races, restart/idempotency and correction/reassessment. Offline fixtures verify a carried result with network access denied and locally admitted trust; missing evidence fails explicitly. Canary scans cover root identity, affiliations, private signal ids, logs, backups and unintended recipients. Two-node synthetic acceptance separately qualifies private delivery; offline proof alone does not. No public badge or silent retention extension. |

## Private Issuance Delivery: Implementation Recommendations

Planned continuation (2026-10-11): issuance and renewal use
[S023 Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md)
with [S017 INAC](../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md)
as the private carrier. This refines the protected application channel above;
it does not put nym resolution in the networking handshake or replace P081
certificate/presentation verification.

The flow is `authorized applicant -> AD/INAC -> issuer acceptor -> issuer
decision -> AD/INAC -> applicant result acceptor`. Configure exactly one domain
acceptor per artifact family. Reuse existing schema/signing primitives and
hosted middleware contracts instead of adding council-specific peer listeners.
Local key custody remains with the host/Pseudonym Vault, not the issuer transport.

Freeze an exchange binding over exact request digest, applicant proof, issuer,
permitted reply recipient, purpose and expiry. A supplied reply address is not
authority to forward identity material. Bootstrap delivery authorization must
work without the not-yet-issued nym certificate, through an independently admitted
invitation/capability profile. Issuance policy remains the council's responsibility.

Recheck validity before each irreversible issuer action. Persist the domain
request/decision correlation atomically or through a replayable journal; duplicate
delivery reuses the retained decision rather than issuing another certificate.
AD acceptance only confirms delivery/admission, not certification. A private reset
must not disclose predecessor linkage; public succession requires its own explicit
publication decision, not fallback from failed private delivery. Minimize and
bound applicant-to-nym mappings in logs, ledgers, status and retained artifacts.

### Delivery Integration Tracker

These rows track the contextual continuation separately from the existing P081
verification adapter. **Closed 2026-11-04 for the bounded phase-1 profile**:
ordinary complete qualification covers A30/30, B31/31 and six separate C
conformance obligations, with exact loose/extracted and fresh two-store results.
The private AD/INAC lifecycle, protected host/Vault/UI, SQLite and admitted
Synapse paths are a reviewed composition of original source-specific captures;
no all-new single-binary recapture is claimed. The audited payload remains
operator-only and Git contains path-free controls. Evidence and precise limits:
`node:docs/evidence/matrix-opaque-envelope/2026-11-04-whisper-authorship/README.md`.
Optional stay-ready runtime, P015-004/005, other P081 consumers, global Whisper/
Agora and release readiness remain separate. The dated checkpoints below retain
their original partial/refused results; they are historical, not current status.

The 2026-11-04 primary integration and repeated software gates are recorded in
`node:docs/audits/WHISPER-INTEGRATION-2026-11-04.md`. They preserve this bounded
qualification and the separately qualified P015-004/006 scopes. They are not a
new AD/SQLite/Synapse recapture or completion of P015-005/007/008.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-001 | Freeze private issuance/renewal exchange binding | done | S023/S017 admission contracts | Existing artifacts are checked for request/reply correlation coverage; any additive or versioned schema changes and negative fixtures are explicit. Independent bootstrap authority, reply binding, expiry, replay key and privacy/retention budget are pinned before runtime exposure. |
| P015-002 | Wire issuer and applicant acceptors | done | P015-001 | Reuse hosted middleware, host signer and AD client/acceptor seams; issuance/refusal is a separately persisted domain decision. No new peer listener, issuer retry queue, implicit key export or public fallback. |
| P015-003 | Prove two-node issue/renew/reject recovery | done | P015-002 | Retain real private carrier evidence for initial issuance, renewal, private reset and refusal, duplicate request/reply, restart, lost reply, stale authority, wrong issuer/recipient and expiry. No second issuance or participant/predecessor leakage in public surfaces; delivery never displays as certificate approval. |


Checkpoint 2026-11-02: ordinary protected AD issue, real-expiry lazy renewal and
private reset now have fresh independent predicates on the corrected runtime,
including latest-lease drain and one concrete post-ACK ciphertext refusal.
A subsequent controlled private-response failure/restart case on frozen runtime
`bde3272f` and clean capture `e100b94d` has fresh independent predicates for
issue, reference readback, duplicate submission and recovery of the same reply
across A/D restart. Its original fault-injected class, deadlines and owner state
are preserved; this is not spontaneous ACK loss or retransport after AD expiry.
The clean full software gate passes 9,264/0/127. P015-001–003 remain `partial`:
these subsets do not replace the complete authority/recovery/privacy matrices,
SQLite/Synapse Gate B or qualified both-store retention. See
[the contextual checkpoint](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#qualification-checkpoint-2026-11-02)
and the Node implementation ledger.

The later native-provider subset on `7da785e9` independently verifies four
process-interruption cuts with metadata-only startup inspection before recovering
key methods. The earlier weaker shape refuses that predicate. This leaves the
remaining old-database, authority/status/privacy, backend and both-store gates
open; no tracker row advances to `done`. See the
[encrypted-provider checkpoint](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#encrypted-provider-process-interruption-subset-2026-11-02).

### Historical qualification boundary — 2026-11-03

Clean Node `c6f57910` / Orbidocs `92d0fe7b` independently verifies42/67 required
prefix obligations. Six newly composed C-class requirements bind the original
component-test receipts, concrete nonignored assertions and48 exact canonical/Node
schema byte pairs. They establish conformance, without granting runtime HTTP or
scheduled-renewal execution. The original UI/AD, source-uniqueness, both backend
reset/current-result cuts, complete selected Matrix PDU and explicit fixture
image-backup preflight keep their original heterogeneous source/tool identities.

The clean `bb060dd8` / `92d0fe7b` full software gate passes9315/0/128 with
incremental disabled, strict workspace Clippy and final paths. This does not close
A/B. Thirteen A and twelve backend B obligations remain, as do final single-candidate
qualification, optional scheduled continuation and qualified two-store retention.
Post-ACK diagnostics still require adequate owner/process composition; a recovering
key API's `KeyDestroyed` result alone proves no earlier maintenance execution.
P015-001–003 stay `partial`. See the contextual profile and Node ledger/audit for
exact source and proof scope.

## Open Questions

No unresolved questions remain for this proposal slice. The decisions below
record the approved defaults.

Resolved 2026-07-04:

1. Public continuation is the default renewal mode. Private reset remains a mode
   within the same contract family rather than a separate artifact family for
   this baseline.
2. Phase 1 certificates carry `leniency-until` only when grace semantics are
   granted. Absence of the field means no leniency period.
3. Messaging, contact, and Corpus application families should inherit the same
   nym-certificate embedding pattern where artifacts are nym-authored.

### Applicant, authorship and exchange tracker

The operator-qualified Gates A/B and P015-001–003/006 remain their recorded evidence.
[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper)
requires a separate participant caller path. P015 and S026 own actor selection,
Vault custody and retained cryptographic operations; P013 owns intake and the
reviewed candidate. P013-PA-001 supplies that input contract before P015-009 freezes
its consumption. P013 runtime then consumes P015-010, never the other way round.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P015-009 | Freeze participant certification and authorship operations | done | P024-009; P013-PA-001; P015-001 | [Private API](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#participant-certification-and-authorship). Freeze verified actor/context selection, participant-specific Vault/key/certificate custody, operation/idempotency/readback namespaces and exact candidate-to-v2-review binding. Preserve current status, first-emission, audience/consent and recovery rules; candidate/context changes invalidate review. Record canonical operation/schema/registry mappings and the independent operator adapter. No arbitrary client clock/certificate, raw signer or local-primary substitution. | P015-010; P098-010c |
| P015-010 | Deliver participant-bound applicant and authorship paths | partial | P015-009; P024-010; P015-002; P015-003; P015-006; P013-LLR-006, [P015-018 r1](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#decision) and P076-053 for the real participant parent only | The [private port](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#participant-certification-and-authorship) has per-purpose admission and a read-only certification projection in the participant partition. Node `1750558db` also binds bootstrap preparation and offered replies to the exact displayed step, with rollback before commit and recovery by readback after reply loss. Node `da2fb9ec9` checks first handoff and private readback for both prepared phases with local AD. The key request survives lost release and restart without resubmission. Tests inject recovery state and incoming offers. Node `055bb39c2` binds consent to the current INAC decision generation. The ledger rejects obsolete snapshots under its writer. Fixture tests cover guarded delegated acceptance, withdrawal and lost-response readback. Node `4d7a5f3cb` shares the scoped invitation adapter with the issuer. Node `059460d8f` reads the owner-bound historical invitation through an enrolled session after restart with an injected ledger decision. Node `810d13e4e` checks explicit participant consent for the key offer and decision against a local INAC ledger with a synthetic signed root and a provisioned, unlocked delegate. Interruption after issuance requires explicit retry, which reuses the passport for that decision. Node `952caadbd` resolves both reply digests from indexed INAC notifications in the session fixture. An ambiguous exchange cannot advance. Node `21c2cea3e` checks the committed offer and exact delegated passport when reserving an inbound transfer, including single-use replay. Node `ac33146df` adds opt-in participant AD reply reception. Both sealed phases passed with local signed fixtures and the enrolled applicant store. Node `73ec25c9f` resolves candidate-bound choices and saves the first preparing checkpoint in an enrolled partition. That fixture supplied the approval. At `c8198671d` the session fixture creates and edits a private draft, approves its candidate, then reopens the sealed decision and inspects Personal membership for both choices and preparation. It checks stale decisions, permission replacement, expiry, rollback and passive recovery by reserved reference. At `c84bd7265` the participant session checks the exact preview and final approval with a test certificate and a supplied supervisor snapshot. Coverage includes a lost response, revocation after preview and loss of authority at commit. At `122ae907f` the participant session fixture exercises S026 with an enrolled Vault and supplied recovery witness. It covers denial before key use and exact recovery after restart without another signature. At `427ae73f3` the session fixture reserves and creates a nym in the enrolled Vault. A change of authority after reservation prevents generation. After installation and a lost checkpoint, a new decision adopts the exact existing entry. Initial Vault and recovery witnesses are supplied. At `4c46dea85` the enrolled participant signs an issuance request once through S026. Reopening after reply loss preserves it. A bootstrap step based on real local AD evidence and a separate send grant lead to a single retained handoff. At `62b85b94f` the owner checks for stale recovery after restart and again before request signing, contribution signing and fresh delivery. The original AD result remains readable. The test writes a synthetic export outcome in the enrolled partition. At `24adf51e6` the first enrolled request uses verified readback of an encrypted nym-only checkpoint. The supervisor is supplied by the test. At `6a93c968b` the B07 component exercise recovers the submitted AD envelopes, passes them in process to the v4 issuer runtime and routes both encrypted replies through separate signed invitations and the enrolled receiver. A new participant session reads the issued decision before final review. The installed supervisor test at `c702292ef` binds the running node as custodian during mint. The enrolled participant reopens the head after restart and signs only after encrypted checkpoint readback. At `cfc369aab` it recovers the first local AD handoff after another restart with certification read permission alone. At `71b52edc0` the same supervisor path receives both issuer replies for a v4 profile with P and Q active. Q cannot bind P's offers, approve them or read the decision. Revoking P's permission after invitation consumption defers each reply. After P receives a fresh grant, delivering the same reply twice advances the applicant journal once. Read permission alone recovers the identical decision after restart without the issuer. Node `91a77cc33` checks the same participant's choice after restart. The decision alone cannot enable selection. A loopback fixture serves the issuer's signed status to the installed status owner. The displayed certificate anchors the preview, approval and signing require separate permissions, and result access survives loss of signing permission. Initial seed custody, supervision, grants, INAC notice and consumption are fixture inputs. The test carries retained AD envelopes in process. At `02929377d` the supervised B07 client reopens that same participant and recovers the first SQLite receipt after stopping emissions. Publication uses a separate Agora test process over loopback. The supervisor provides the verified status snapshot and relay configuration. Operational provisioning, restore, peer delivery, module dispatch and qualification remain open. Remaining work includes live actor-bound certification, Vault/review/signing, retained cryptographic result and authorized operation readback. Preserve the existing authorized publication handoff; P013-PA-003 owns integrated contribution orchestration/result projection, not a second cryptographic operation store. Participant methods take verifier-created admissions scoped to the operation (`AdmittedParticipant` for work or `AdmittedCommand` for private commands); implicit operator selection is confined to the explicit operator adapter. Prove O/P/Q separation, locked/wrong key, stale status, changed review, cross-participant operation/certificate references and lost-reply recovery without repeating effects. Preserve independent certification/signing/transport/disclosure states and operator regressions. Use typed candidate fixtures; do not depend on P013's integrated intake/UI runtime. Node `e3f37b975` exercises B27 in the enrolled owner with distinct previews of one candidate and a synthetic certificate replacement under the same application reference. Stale review attempts never reach the signing key. Each fresh review permits one signature. This test injects the replacement checkpoint and does not demonstrate ordinary renewal. Node `763d8c039` displays private local options after explicit lookup on an approved draft. Chromium shows one issue option and then an empty list after a new audience approval. The owner exercises first issuance as an option and the renderer covers four variants. Node `4309ab568` exercises the separately granted preview for an existing v4 certificate after reopening the participant installation. The same passive read returns the saved document twice without another operation or signature. Node `1a3799e21` checks the option controls and document presentation separately. At Node `310b160cf`, supervised Chromium reopens the fixture, selects an existing v4 certificate and checks the same unsigned v2 document and digest twice after a lost redirect. The status endpoint receives no connection. At Node `c2cb05e1a` the supervised local SQLite clients recover signed work after restart from the full page and a separate result grant. The presenter withholds changed selections. Publication, retry, observation and memory reconciliation retain separate admission checks. This covers the command port only. At Node `10280559e`, supervised Chromium exercises a local send of a pre-signed fixture and a stop in a fresh locked session. The result card and document show the stop independently of admission. A separate observation grant recovers the original SQLite receipt or keeps admission unknown after a dropped POST. Both results survive restart offline. At Node `02308da99`, the supervised B07 browser and the SQLite service exercise credential rotation on the first send. One refresh can deliver the same bytes once. A second 401 or a stop during refresh leaves no receipt. Reopening rejects the stale form even with fresh CSRF. In a separate B07 development run at Node `85a79b754`, a new retry login after two refusals checked absence at review and again at execution. The explicit retry kept the original signed bytes and binding. SQLite retained one exact receipt across restart. The control without that command still had no commit. Node `0fb38d9b9` separately checks loss of the grant, the consent cutoff and actor replacement during refresh with a controlled HTTP peer. Node `ac26f07b9` bounds the supervised result and local submission views by the P015 buffer deadline. In the B20 development run, keeping an unsettled result open across expiry removed the signed document and form without a POST. The stale form was refused. Only the timely choice completed before expiry produced a private link. Node `a23bea75e` adds a B14 development check of Back after opening the signed document. A live session fetched the exact document again and refused the old form. Offline return showed no document. Logout and Vault lease replacement each returned HTTP 403. Neither browser restored the private page from its back/forward cache. With an existing certificate, Node `aa13c76dd` and `37c47f192` exercise a separate signing grant after final approval. The supervised owner checks the current Vault head and the reviewed document again at signing. Approval alone authorizes neither a signature nor publication. Node `42fe66c09` reconnects that exact signature to a separately approved local submission after response loss. Qualify [BM01–BM08](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#acceptance) before claiming WA02–WA04 for ordinary v3 replies. Issuance from this screen and the complete deployed path remain open. ADC/LLR succession stays under its own gates. | P013-PA-003; P098-006 |
| P015-012 | [Context identity across publication windows](#publication-context) | in-progress | P015-003; P015-005 | [Design r1 frozen with P013-ADC-015](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#decision) on 2027-01-01. Qualify [EC01–EC08](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#acceptance), live transitions, stop cuts and forks, later-epoch targets, ADC at N and N + 1 with and without the author in e0 and later epochs, refreshed confirmations, the full window and legacy reset. Design alone cannot close execution. | P013-DFR-004; P013-ADC-004/015; P015-014 |
| P015-013 | Separate private exchange format from authority and identity before release | in-progress | P015-003; P013-PEX-001 | Review [DOK-02 r1](015-nym-certificates-and-renewal-baseline/private-exchange-families.md#decision) with P013-PEX, S023 and the bootstrap owner. Freeze FORMAT before P112-003 and the next inner revision or PEX offer. Apply [DOK-01](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#migration), explicit bootstrap admission and the [ADC namespace gate](013-whisper-social-signal-exchange/author-disclosure-conditions.md#executor-and-accountable-abandonment). Require cohort selection, both readers, private hop views and receiver exclusion across old and new slots before WRITE. Verify [XF01–XF08](015-nym-certificates-and-renewal-baseline/private-exchange-families.md#acceptance), including ordinary issuance, joining Gate B and four ADC cells at WB09 before release. | P013-DFR-004; P013-ADC-005; P013-ADC-006 |
| P015-014 | Limit status correlation in the accountable profile | todo | For delivery, P112-003 and P015-013 format freeze | Review the [DOK-04 timing candidate](#issuance-timing) with DOK-02/03 costs and [DOK-05 coverage](#cohort-status) before shared formats. Then deliver issuer vectors for short leases, renewal only on current clearance, scheduled effect and status batches, urgent withdrawal within the original bound, sparse topics and restarts. Keep source withdrawal available until final influence. | P112-005 issuance and P112-008 end-to-end N09/N17 |
| P015-015 | Bind narrow opinion and comment credentials after Alpha | deferred | P112-014, P112-005, P015-013 | Qualify [discussion credentials](#discussion-credentials) against AU01–AU08 issuer fixtures. Prove exact-use isolation, idempotent reservation and renewal, shared rating and thread cutoffs with timely erasure, refusal on missing continuity and verified succession without a cross-scope handle. | P035-021, P026-018, P112-015 |
| P015-016 | Certify exact grants for a standing nym after Alpha | deferred | P112-019, P015-015, P015-013 | Replay the [P112-018 traces](112-nymosium/persona-proof-feasibility.md#vectors) for NP01–NP04 and NP07–NP10 across two issuers or counters sharing authoritative enrollment and registration decisions. Qualify [holder and key checks](#persona-credentials) across E, M and B. For each admitted configuration replay its [separate vectors](112-nymosium/persona-privacy-hidden-use.md#vectors) against the frozen r2 control. For hidden use race two redemptions, cross a status boundary and check that eligibility sees no outcome. Preserve the old issuer's refusal on reuse. At integration replay the [H coordination checks](#h-coordination) separately from disclosure when enabled. Verify P013-COORD-002 r1 changes require no new P015 use. For r2 test MS01 and MS03 independently of the r1 pair, including resets, the common N + 1 minimum, continuous eligibility across correction at the cut and withdrawal at acceptance. Test the disabled path separately. The P112-027 synthetic run does not depend on this implementation. | P112-020, P035-022 |
| P015-017 | Review [H release authority](#h-release-authority) after Alpha | todo | [ADC-014 design](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order), ADC-004, ADC-011, P015-005-ADC as prior work, P112-025 r2 HA05 | [Frozen plan r1, ER01–ER08](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#acceptance). Return the independent synthetic signing, custody, status and grant histories for HF01–HF02 before E runs. Check both modes, expiry, authorization loss, withdrawal order, evidence substitution and applicable HI01. Separately assess the nominated signing and custody paths against the sealed P112-029 manifest before P104 preflight. Track [both returns](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews) by scope. Keep HP04, HP07 and HR06 evidence separate. | P013-ADC-014, P112-027, P104-033, P112-029 |
| P015-018 | [Participant bootstrap mandate](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md) (DOK-11) | done | P015-009, P024-009, P007-LP-001, P076 limited grants and P076-037 | [Revision 1](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#decision) frozen for design on 2027-01-01 with P076, P007, P024, P072, S026 and S031. BM01–BM08 cover v1 pair authorization, local provenance, custody, terminal non-signing, unused child expiry, [exact withdrawal](076-limited-messaging-grants-decision.md#mandate-withdrawal) and retry closure through restart and restore. P015-010 requires P076-053 before real export and registration. No installed route or qualification follows. | P015-010, P013-PA-003, P098-006 |
| P015-019 | [Cohort status and epoch closure](#cohort-status) (DOK-05) | in-progress | P015-006, P015-012 r1, P113-001 r4, proposed P112-001 r4 and P076-048 r2 | Review [SC01–SC08](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#acceptance) before B1. Establish complete application, both slot axes, recovery and the late instruction boundary without extending L. Check the SC05 write boundary with P018 and P112. In SC06 distinguish a lost holder request, lost receipt and missing mandatory mapping. Check the stronger missing-final inference with P112 under SC07 and N17. Under proposed P076-048 r2 check the prior r1 positions and replay the [grant cut cases](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests) separately from cohort status. Keep a pending administrative stop distinct from a holder request. | C1 and P112-003 design inputs, then P015-014 and P081-022 vectors |
| P015-020 | [Issuance quotas and capacity](#issuance-quota) (DOK-06) | in-progress | P015-012 r1, proposed P112-001 r4 and P076-048 r2 | Review [IQ01–IQ08](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#acceptance) before B1a sizing. Replay IQ02 for first enrollment, uninterrupted change, a gap and loss of state. Check current cuts at migration under NR11. Verify the selected digest across offices, independent order confirmation and issuer comparison in both registry arrangements. Neither restoring a different assembly nor missing a cut can reset credit. Show full q coverage per context under the signed 2048 limit. Confirm both L holds, accounting and work limits with P112. After erasure check the result of earlier partial compensation. Test the 300-second bound from the first hold, private settlement and service limits. Exercise shared fronts, renewal, loss, replacement, restore and fair service under measured load separately. | P112-002 models, P112-003 policy, then P112-004/005 and WB10 |
| P015-021 | [Source withdrawal and replacement](#source-withdrawal) (DOK-07) | in-progress | P015-005, P015-012 r1, proposed P112-001 r4 and P076-048 r2 for pending requests and continuation holds | Review [SW01–SW08](015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#acceptance) and the DOK-04–06 interfaces before B1. Require authenticated holder classification with P112 and P113. Check the last cut with DOK-05 and separate Alpha continuation with DOK-06. Exercise both fronts, missed rounds, early expiry, fresh withdrawal and lost receipts in SW02, withdrawal after expiry, uncertain renewal, drain and one fresh continuation after a stop. | B1a N06 model, P112-003, then WB05/10 and WC11 |
| P015-022 | [Participant publication](#participant-publication) (DOK-09) | in-progress | P015-005, P015-012 r1, P013-DFR-004 and P013-DFR-004-REVISE, P024-009, P035-001, P035-019-DEFER for witnessed intake, proposed P112-001 r4 and P076-048 r2 for the local opening fact | Before B1 review [PP01–PP08](015-nym-certificates-and-renewal-baseline/participant-publication.md#acceptance) for the uniform signal scope with P013, P024, P035, P041 and P112. Check the opening fact and office views under N17. Align return, routes, status, quota and continuation with DOK-02/03/05/06/07. Prove activation, bounded owner evidence, replay and readback through all three ports. | P015-010 accountable path, P081-022, P112-006, C0/C1 and WC03/10/11 |

## Next Actions

1. Document `public-continuation` as the default renewal mode in `nym-certificate.v1`
   schema docs; `private-reset` remains a mode within the same contract family.
2. Add the `leniency-until` schema invariant: field presence implies grace, field
   absence implies no leniency.
3. Apply the artifact-local embedding pattern to messaging, contact, and Corpus
   nym-authored artifact families as separate schema-gate tasks.

The clean Node `b212be6a` continuation freshly verifies43/67 obligations in
composition613 (103 native calls). Its new original post-ACK predicate derives all
73 explicit retained key references and19 old ciphertext buffers, verifies the
signed closing status and local ACK deadline, and checks native key-file absence
before recovering provider open. Capture and later qualifier have distinct source
pins. Twelve A and12 backend B obligations, final single-candidate execution,
privacy and retained-store equivalence remain open; P015-001–003 remain partial.
Implementation review:
`node:docs/audits/WHISPER-AUTHORSHIP-RESUMPTION-2026-10-29.md#complete-original-retirement-inventory-review-2026-11-03`.


## Independently verified source replay checkpoint (2026-11-03)

Clean Node `b7b2cf49` composition627 freshly verifies **45/67** obligations through
111 native inspections. Actual Matrix619 and SQLite622 restart after loss of only
the derived contextual cache and perform real owner replay. Original source,
admission, nonce, receipt, first-emission and history tables remain unchanged.
A separate ended-epoch/no-cache verifier checks the actual current readback; it
neither weakens fresh-view assertions nor supplies fresh active-epoch evidence.
Original fresh-only refusal624 remains preserved.

Twelve A authority/status/privacy and five B cases per backend remain. Runtime,
capture and verifier pins differ explicitly. The heterogeneous prefix inventory
does not close final single-candidate A/B or loose/extracted/fresh two-store
qualification. P015-001–003 and complete contextual authorship remain partial.
See `node:docs/audits/WHISPER-AUTHORSHIP-RESUMPTION-2026-10-29.md#independent-original-backend-replay-qualification-2026-11-03`.


The subsequent original631 controlled AD receiver cases observe rejection of
four encrypted invalid private requests, with no prepared decision or new target
context. Clean Node `e75dd92a` independently reinspects their valid baselines,
council offers and isolated faults in633. The temporary local source adapter is
explicit fault injection and is restored after D stops; it proves no INAC/network
authority. An expired anonymous first leg remains a separate narrower witness.
Process/input/effect qualification and recomposition are still required, so
coverage remains45/67 and both complete gates remain partial.


## Independently qualified private receiver refusal checkpoint (2026-11-03)

Clean Node `f270f62a` composition636 freshly verifies **49/67** obligations through
115 native inspections. Four original631 full-request refusals now have complete
process, exact input, AD receipt, offer/outbox/recipient and no-effect predicates.
No decision is prepared and no new issuer context appears. The temporary local
fault adapter is restored after D stops; this does not prove INAC authority.
The expired anonymous first leg remains separate from full-request expiry.

Eight A and five B cases per backend remain. Capture, runtime, fixture client,
native verifier and profile revisions are independently pinned. Final
single-candidate A/B, privacy and retained two-store equivalence remain open;
P015-001–003 and complete contextual authorship stay partial. Review:
`node:docs/audits/WHISPER-AUTHORSHIP-RESUMPTION-2026-10-29.md#independent-original-private-ad-refusal-qualification-2026-11-03`.


### Independent original full private-request expiry checkpoint (2026-11-03)

Clean Node `8d590a16` independently qualifies original638: a full, unchanged
private request and signed council key offer were valid when frozen; after the
original 30-second deadline, actual D runtime `103c8fae` permanently rejected
that exact sealed buffer with `expires/at: expired`. No decision or new target
context was created. Owned cleanup and temporary local adapter restoration
completed. Capture, client and native verifier are pinned to clean `153932f9`;
this controlled local AD refusal is distinct from INAC transport authority and
from the earlier narrower expired anonymous first leg.

Fresh composition641 covers **50/67** obligations through 116 native calls.
Seven A authority/status/privacy obligations and five B obligations per backend
remain open. The remaining B scope is late first receipt, collection/emission
freshness, public privacy, retired acceptance environment and UI refusals.
273 Python profile tests, 24 native inspector tests, five negative-client tests
and strict all-target Clippy for both affected crates pass without incremental
compilation. Scoped headers and the light gate pass; a broader header migration
audit separately refuses an existing unrelated Sensorium inventory mismatch,
which this work leaves untouched. Final single-candidate A/B and fresh two-store
retention remain unqualified. P015-001–003, full Whisper and global readiness
retain their partial/bounded scopes; historical runtime evidence is unchanged.


### Independently qualified status-HWM checkpoint (2026-11-03)

Complete qualification653 at clean Node `bc480a7a` binds original648's actual
A/D processes, S020 proxy response bytes, scoped HTTP reads and immutable source
images. It verifies signed revision4→5 progression, refusal of older still-valid
bytes and the higher retained HWM/API after A restart. Native42 independently
checks original signature/time/cursor semantics. Original652's discriminator
refusal is preserved; the correction requires canonical integer `schema/v = 1`.
The final cached forward read remains distinct from a completed healing fetch.

Fresh composition654 covers **52/67** obligations in 118 native calls. Five A
cases and five B cases per backend remain open, along with final single-candidate
A/B and fresh retention from both adopted stores. Tests: 282 Python profile and
25 native inspector cases, affected all-target Clippy, scoped headers and light
gate pass without incremental compilation. No full historical runtime cohort
is renewed. P015-001–003, full Whisper and global readiness retain partial/bounded
scope. Owned A/D and proxy stopped and original A adoption was restored.


### Independently qualified private-minimum checkpoint (2026-11-03)

At clean Node `9e2c4dcb`, independent665 verifies original664: ordinary renew
retains public floor1 while the local private minimum13 refuses still-valid
signed status12. Actual preview returns the typed status-revision-unavailable
503 and readback has no authoring result. After actual status15 arrives, the same
certificate signs the reviewed confidence0.5 document through the ordinary host;
readback preserves the exact signed record. Four native checks verify certificate,
both statuses and reviewed record. Exact source/process/HTTP/proxy pins, original
time windows and cleanup/restoration bind the controlled runtime. No private
decision plaintext is reconstructed. Earlier producer failures remain unchanged.

Fresh composition666 covers **53/67** obligations in 122 native calls. Four A
cases remain: wrong exchange digest, revoked bootstrap authority, status
equivocation and private AD/tombstone privacy. Five B cases per backend, final
single-candidate A/B and fresh retention from both adopted stores remain open.
All 297 Python profile tests and scoped headers/light gate pass. Runtime source
`103c8fae` is unchanged; no full historical runtime or software gate is renewed.
P015-001–003, full Whisper and global readiness retain partial/bounded scope.
Owned A/D and proxy stopped; original A adoption restored. No merge/push.


### Independently qualified withdrawn-bootstrap checkpoint (2026-11-03)

Clean Node `b8dbfd76` inspection673 independently verifies original669: exact
valid INAC offer, signed active-to-revoked bootstrap authority, unlocked but
blocked issuer, actual403 before and after owned restart and absent issuer
reply/applicant certificate. Two native owner calls preserve the independently
adopted root and original times. The reason-only HTTP projection is retained
exactly and bound to separate captured coarse owner results; it is not expanded
into a claim of raw HTTP preservation. Original668 and672 coordinator failures
retain their original outcomes. Withdrawal is permanent, without reimport or
automatic authority replacement.

Fresh composition674 covers **54/67** obligations in 124 native calls over
8,446 logical reads/322,724,216 bytes; result SHA-256 is
`0319cbfc5bc6d6796bc6540516f3440425ee778d3054ca6fd202367c456c10b7`.
Three A cases remain (wrong exchange digest, status equivocation and private
AD/tombstone privacy), plus five B cases per backend, final single-candidate
qualification and fresh two-store retention. All310 Python profile tests pass;
the28 native and affected strict Clippy/paths evidence retains its stated source.
Native43 uses clean `85b8c9e3`, without incremental; runtime `103c8fae` is unchanged.
This does not renew the complete software/transport qualification or close
P015-001–003, either full gate, Whisper or release readiness. No merge/push.


### Independently qualified status-equivocation checkpoint (2026-11-03)

Clean Node `d14a3c89` inspection682 binds original681 actual host S020, exact
proxy response bodies, owner/control/process identities and four immutable
source images. Two correctly signed statuses have the same revision4 and
different canonical digests. The owner refuses the conflict before and after
A restart, preserving the original status, durable cursor and actual API view.
Three fresh native calls verify the certificate and both original-time conflict
transitions. Fixture-only operator signing and proxy adoption are restored;
no council key is exported. Native44 uses clean `107b436b`, separately from
runtime `103c8fae` and the later inspection source.

Fresh composition683 covers **55/67** obligations in127 native calls over
8,502 logical reads/323,488,096 bytes, with result SHA-256
`bde6f2270965e6f786f96e7e8524fc17b9ec1994d50b296a17f4d156ad06d181`.
The324 profile Python and29 native example tests, affected strict Clippy/paths,
scoped headers and light gate pass. At that checkpoint, two A cases remained
(wrong exchange digest and private AD/tombstone privacy), five B cases per backend, final single-candidate
qualification and fresh two-store retention. P015-001–003 and both full gates
retain their partial scope; no new full transport, software or release claim.

Original680 completes ordinary protected AD issue with two explicit recovery
exports. Original679 expiry and684 missing-decision outcomes remain failures.
For684, the correlated receiver row says `expires/at: expired`, while its AD
admission timestamp is5.274067 seconds before the original deadline. Exact
subsequent owner verification time is unknown. The earlier diagnostic's
arrival-after-expiry assumption is explicitly refused; the corrected source
snapshot/row correlation is retained separately. This does not qualify a
wrong-digest refusal or justify extending the signed deadline. Owned actors
are stopped, protected originals retained, and no merge/push occurs.


### Independently qualified private-decision binding (2026-11-03)

Clean Node039b46ec inspection697 now qualifies `A/wrong-exchange-digest` from
original694. The profile binds actual owned A/D processes, authenticated controlled
AD submission, the exact INAC offer/notification/consent and sealed reply, the
stored typed applicant refusal, and unchanged absent decision/certificate after
restart. Later read-only source snapshots696 verify the exact original A/D
admissions without pretending to have been captured at the original admission
time. Native45 (cleanbe2781d6) freshly checks both council signatures, the anonymous
proof at original time and exact sealed public-recipient binding. It never
reconstructs the private request, decrypts, signs or creates admission.

Fresh composition698 verifies **56/67** obligations through128 native calls over
8,635 logical reads/344,823,251 bytes; result SHA-256
`16a18e3144219707ee004bfa0368e7c9599c520f072a012f4537a2da9e33e2a8`.
The339 profile conformance tests include corrupt/missing sources, rebound causes,
foreign owners, nonunique source identities and incomplete INAC/restart witnesses.
One A privacy obligation, five B obligations per backend, final current-candidate
qualification and identical fresh retained-store qualification remain.
P015-001--003 and both full gates stay partial; global Agora, full Whisper and
release readiness are unchanged. Earlier failed attempts and prefix-only claims
remain historical. No merge or push occurs.


### Independently audited private storage (2026-11-04)

Clean Node73dc0288 composition703 verifies **57/67** obligations, including all30
A predicates, through128 fresh native calls. This remains an original-prefix
composition; the final current-candidate cohort and qualified retained retrieval
are not inferred. Five B obligations per backend remain. P015-001--003 and both
full gates stay partial. See the [profile closeout](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#independently-audited-private-storage-2026-11-04)
for private INAC authorization disclosure, source boundaries and exact results.

The final source-boundary review rejects hidden/generated columns and user tables
resembling SQLite internals; fresh703 repeats the full57-predicate closure under
that guard. The earlier702 source-bound result remains historical and unchanged.


2026-11-04 later SQLite receipt checkpoint: clean Node61b27ba8 composition719
verifies58/67 obligations, now including real first receipt after certificate
expiry plus skew with the original signed publication time. Nine B predicates,
final current-candidate cohort and two-store retained qualification remain open.
P015-001--003 and both complete gates stay partial. See the
[contextual checkpoint](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#actual-late-first-sqlite-reception-2026-11-04).


2026-11-04 later Matrix receipt checkpoint: clean Nodebf607f06 composition727
verifies59/67 obligations. Actual late first reception is now covered on SQLite
and Matrix, with exact original bytes and full Matrix PDU acceptance. Eight B
predicates, final current-candidate cohort and two-store qualification remain open;
P015-001--003 and both complete gates stay partial. See the
[contextual checkpoint](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#actual-late-matrix-reception-2026-11-04).
## V2 status lifecycle and portable epoch closure (2026-10-30)

The bounded runtime acceptance below passed. P015-006 is independent of
P015-005 certificate exchange. Lifecycle configuration admits profiles v1 and v2;
decision-v1 exchange admits only v1 and refuses v2 before effects. V2 certificate
fixtures remain synthetic until P015-005 independently qualifies issuance.

`nym-epoch-closure.v1` binds issuer, immutable profile, context, epoch bounds,
final status digest/revision and `closed/at >= epoch/end`. Its dedicated signing
operation and domain cannot be reached through generic status signing. The owner
freezes status mutations before preparing closure and durably preserves identical
closure bytes across recovery. A closed revision store rejects subsequent domain
mutations. Retention transitions remain separate from status mutation authority.
The final status must match both digest and revision. Any authentic higher status
revision or conflicting closure is evidence of conflict, not a replacement head.
Closure proves the issuer's terminal statement; it creates no post-epoch lease.
Ordinary status expiry at epoch end and an unsigned local Closed fact are not
portable closure. Missing retained terminal state cannot be reconstructed by guess.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-006 | V2 status and epoch-closure lifecycle | done | P015 contextual status; P035-019 | Real issuer v2 lifecycle, typed decision-v1 refusal before effects, dedicated closure signing, terminal revision fence, exact replay/recovery, conflicting closure/higher revision refusals. V2 certificate issuance remains outside this gate. |

The operator may initialize a v2 status scope through
`POST /v1/identity/nym-issuer/status-scope` with its authorized topic use and
similarity inputs. The issuer derives the context and current epoch from its
configured immutable profile and fenced clock. This provisions status lifecycle
only, without a certificate, source member or decision-v1 exchange. Closure is
read through the separate public epoch-closure projection.

### Known closure liveness boundary

`recover_closing` publishes the preserved closure before reaching `Closed`.
Persistent publisher failure therefore delays close confirmation and destruction
of identifying keys, as with final-status publication. The revision fence still
refuses domain mutation. Decoupling publication retry from key retirement requires
a separately reviewed durable outbox transition; the current acceptance does not
claim publisher-independent retirement.

### Bounded acceptance, 2026-10-30

P015-006 passed its independent gate at Node `db1153640f234cfa3e8c049e3e55ddbc5d93bc5f`
and Orbidocs `d7a0eaaa3a5fb6e07ad4a849d994600842a6d938`. The joint run passed
543 Rust component tests (one pre-existing ignored), four cold custody processes
and five historical-store cases under measured OS network denial, separate
HTTP/current-presenter checks, scoped Clippy and 14 qualifier mutations. Extracted
replay and two-store retrieval agreed for bundle `8c2f6a078c6232997c0a66d365ad19119beedf2a2783b4ca106b258c52bfbd9c`.
Evidence: `node:docs/evidence/portable-admission/2026-10-30-custody-qualified/README.md`; audit: `node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-2026-10-30.md`.
V2 certificates remain synthetic; P015-005 certificate exchange, P036 parent
tasks, LLR-009, remote-human presentation, external-backup erasure, simultaneous
journal/provider rollback, media sanitization and release readiness remain separate.

### Custody boundary requalification (2026-10-30)

Boundary review requalification at clean Node febf8b33 / Orbidocs 6eb1f6b6 passed 593
component tests, one existing ignored case, four cold custody consumers and six isolated
historical cases, scoped Clippy and 16 mutation refusals. Extracted replay and
both-store retrieval agree for bundle
4c2dba4a43c2d6670f3c9397aa5164955d5b216931a96057f9932bc8f1a19600. Dedicated checkpoints,
explicit provider replacement, current operator disclosure/private read, bounded local
observations and independent historical sequences are covered. P036-005b full backup and
publisher/key-destruction liveness remain separate. See
`node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-REVIEW-2026-10-30.md`.

The prior dated qualification remains unchanged. This follow-up preserves the
bounded claim and does not close parent P036, P015-005 or LLR-009.


### Adopted Narrow Succession Contract (2026-11-02)

Status: accepted design; implementation and acceptance remain separately tracked.
This amendment supersedes conflicting draft wording above.

The closed family table is `line/predecessor -> general nym-certificate.v1`,
`line/successor -> general nym-certificate.v1`, and `case/successor -> contextual
whisper-source-certificate.v1 or v2`. Case predecessor certificates are forbidden.
A contextual document must never fall back to the open general schema: that
adapter rejects `whisper/*`, `privacy/*` and `scope/authorized-uses`. Verified
certificate values are minted only by family adapters; family is not another
on-wire field. Case successors preserve the anchor federation and context,
with the same profile digest and issuer. The v1/v2 choice follows the anchor profile.
Their status must be usable for Collection at the evaluation time, meet the
certificate floor and preserve supplied negative/high-water knowledge.

`authorization/public-key` is canonical Ed25519 multibase (multicodec plus 32 raw
key bytes); weak keys refuse. Continuity commitments are
`sha256:` plus unpadded base64url of SHA-256 over
`orbiplex.whisper-case-continuity-key.v1`, NUL, and the raw 32-byte Ed25519 key.
The two signatures are unpadded base64url strings in the closed object roles
`predecessor` and `successor`. Both cover `orbiplex.nym-succession.v2`, NUL, then
JCS with only `signatures` removed. Audience is absent for public line scope;
case audience has 1..16 canonical principals, bytewise sorted and unique, and
includes the committed case authority. An audience principal may be a `nym:did:key`
reader: this proves possession for audience reads, not status-authority or issuer
admission. Authority and issuer kind checks remain separate and exclude nym.
Signed input is never silently sorted.
The pre-release schema expansion explicitly admits nym audience members, matching
registration and status-read contracts. Earlier validators may reject that new
form; historical schema pins and signed artifacts are not rewritten. The maximum
canonical size is unchanged because nym principals are shorter than the existing
longest allowed kind.
Succession IDs are canonical random UUIDv4. Canonical UTC, byte/depth limits and
closed field combinations precede signature work. The schema-derived canonical
upper bound is 2026 bytes, under the independent 8192-byte ingress ceiling.

Renewal is two-phase. The request binds the predecessor certificate, proposed
successor nym, council, random request identity and bounded time window. The
predecessor signs the renewal domain `orbiplex.nym-renew-control.v1`, NUL, and
JCS of the request without `signature` and `predecessor/control-proof`; the
participant then signs the request including that proof. This is not succession.
After certification, both nym keys sign succession during predecessor grace.
There is no embedded succession in either certificate or renewal request; those
legacy fields are explicitly forbidden even by otherwise open schemas. Certificate
signing bytes do not change. Frozen historical `source.json` pins are not rewritten.

Evaluation time is typed: an observed owner clock, or independently verified
acceptance bound to the exact succession digest. Historical case time comes from
the admitted case authority; historical line time comes from admitted P035
publication. Neither `issued-at` nor anchor publication time proves succession
acceptance time. `not-after` bounds signing and acceptance, not later historical
verification. The host bounds requests by profile request TTL and the relevant
certificate/grace/case horizon; general line policy defaults to at most 900 s.
Historical certificate/status checks use admitted acceptance time. Current effects
still require current certificate, source status and case currency at actual now.
No runtime case acceptance verifier is claimed before LLR-008.

P015-004 closes independently after pure-contract gate A, succession budgets E
and Schema Gate/regression F. Network-denied host/custody gates B-D are LLR-006,
not MVP conditions. The pure verifier owns no I/O, clocks, persistence or replay
cache. Supplied replay state distinguishes identical bytes from conflicting reuse.
It returns AuthenticSuccession, never AcceptedCaseSuccession or current authority.


Adopted context decision (2026-11-02): retain the existing P015 context derivation
and strict equality of anchor/successor context, federation and profile. A changed
profile or issuer changes the counting and status domain. Different contexts
under different profiles refuse `ContextTransitionUnsupported`; different contexts
under the same profile refuse binding mismatch. A forged equal context under a
different profile also refuses binding mismatch. There is no profile/context
migration in P015-004. P013-LLR-010 owns the separate case-context transition
contract and does not block same-context LLR-008/009 completion.

Case succession remains available only while the anchor's context remains issuable.
A profile revision or issuer rotation ends succession for open cases until case
context transition is specified; the author may open a new, unlinked case.
Operators must consider open cases before revising profile policy or rotating its
issuer. TTL, retention and limit edits also change the complete profile digest.
The wire succession artifact gains no context field; no signed derivation changes.


### Independent P015-004 acceptance (2026-11-02)

Pure gates A, E-succession and F-MVP passed on Node `92b780bf011f59710d8bbec21c266281f779672c`
and Orbidocs `bdfac821e953d4f02ebf867c0535835d455c5892`: 276 Rust tests, scoped Clippy, 22 ledger
and 10 schema-sync checks, exact changed examples and six repaired-inventory
mutations. Loose/extracted results agree for archive `b09c9502c5de8c8d715ea3052d6cb5cb2a52ba6439996d539a7a2be4bca40d16`.
Evidence: `node:docs/evidence/portable-admission/2026-11-02-succession-pure-qualified/README.md`.
P015-004 is done independently; LLR-006 host custody/recovery and network-denied
composition remain open. No accepted history, current-case or release claim follows.


### Succession boundary review (2026-11-02)

P015-004 rejects self-succession (equal predecessor/successor nym, and for line,
equal certificates). A successor line certificate's optional predecessor declaration
must match the signed transition. Case anchor claims include the verified author nym.
`AuthenticSuccession.predecessor_binding` distinguishes `certificate`, `anchor-author`
and `case-history-required`. The latter authenticates the signed claim only: LLR-008
must compare-and-swap against its current successor. Initial acceptance requires the
anchor author; a stale predecessor refuses with retry condition `evidence-change`.
A subsequent B->C is authentic without pretending B authored the anchor.

The pre-release signal widening and recovery accounting decision are recorded in
P013/LLR and S026. Historical source manifests and evidence are not rewritten.


### Corrected boundary qualification (2026-11-02)

P015-004 independently passed its own gate after the boundary review on clean
Node `57c4026384a5024839117ca64fbabb72e0df216e` / Orbidocs `ce27aa027bc74a87bf22010ae0c61c41b0142bf8`:
278 scoped Rust tests, required regressions and qualifier mutations. The
ordinary qualifier returns the same result on loose and extracted bytes;
archive SHA-256 `3e53184bda3608b00c90aa9d81770ae113925563528c625a0fc4c8b6bb0a4c8a`. See
`node:docs/audits/ACCEPTANCE-SUCCESSION-CUSTODY-REVIEW-2026-11-02.md` for exact
inputs, times, limitations and the preserved unqualified first pure attempt.
The original capsules are unchanged; current authority, LLR-007–010, P015-005,
transport and release readiness are not implied.


## Protected authoring prepared-output retention follow-up, 2026-11-07

The historical S026 certified-authoring journal predates the ordered-case
workflow. `node:daemon/src/identity_host/nym_authorship.rs` sealed the preview and
signed output under the recoverable operational Vault key without finite expiry.
Its completion marker supported exact readback after case-key erasure.
P015-011 addresses that finite-retention implementation gap below; legacy remains
unknown. A recoverable-root buffer is not a cryptographic-erasure guarantee.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P015-011 | Bound protected authoring prepared-output retention | done | P015-003; P036 retention; S026 | Before nonsynthetic private-case rollout or production P015-005 activation, bind a finite original horizon to protected authoring prepared output; do not renew it on read/import/restart. Preserve exact completion/readback within that horizon, make the Memarium handoff and local references explicit, and return a typed unavailable outcome after expiry. Preserve unknown legacy rows pending reviewed migration. Qualify expiry/replay/recovery and state the recoverable-root, filesystem-copy and erasure boundary; a recoverable operational key alone cannot prove crypto-erasure. |
| P015-011-LOOKUP | Recover retained author operations | done | P015-011 | [Lookup](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#retained-operation-lookup) requires verified paging under concurrent writes, exact recovery after restart, bounded stop without Vault, protected upgrade and proof of expiry. The Node ledger entry `whisper-alpha-return` records component progress. The A05 component test at Node `47a92ef4f` covers scheduled recovery across two batches and a Vault relock. One destination can have proven non-delivery while another remains unresolved after restart. The 2026-12-27 technical U2 run includes A05 in its 36 component checks. The combined A01–A15 predicate passed on Node `981a9abd6` and Orbidocs `2d451df8`. Both admitted stores reproduced `P013-DFR-004-RETURN/20261227-01` on 2026-12-28. An isolated secondary process obtained the same result. See the operator return report linked by the Node ledger. This lookup scope stays separate from the original finite buffer qualification. |

The [finite-output contract](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md)
freezes P015-011 full-record scope, dependency selection and reference lifetime.
The fresh formal result at Node `c15ec3e13` / Orbidocs `b3d63b30` qualifies 13
runtime groups, 996 component outcomes and all 47 named witnesses. Loose,
extracted and fresh DEV/BIGBOY qualifications agree. The owner-adopted typed
replica exception preserves isolated integrity/extraction for the exact new set,
full ordinary two-store qualification and a code-enforced primary hold; see the
finite-output contract. P015-011 is `done` for full-record case/non-case scope
after final software gates, review and cleanup on 2026-11-17. The nested-sandbox
refusal is not isolated domain qualification; P035-020 and private detached
readback remain separate. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-11-16-authoring-retention/README.md`.

The LLR-007 synthetic-v2 transport/consumer gate does not discharge this dependency.
The original 2026-11-07 note did not authorize implementation or retroactive
cleanup. The accepted 2026-11-16 contract authorizes the new finite lifecycle;
legacy cleanup still requires a separate reviewed migration.

### Tracker identity reconciliation (2026-11-07)

Integration exposed two independently allocated `P015-009` identifiers. The
participant-certification contract keeps `P015-009`; participant delivery keeps
`P015-010`. Protected authoring prepared-output retention is now `P015-011`, and
P015-005 depends on that retention gate. This is an identifier correction, not a
change to either completion gate or production readiness. Historical case-continuity
audits and capsules that name P015-009 for authoring-journal retention retain their
exact bytes; that historical use resolves to P015-011. References from participant
UI and P013-PA-001 continue to mean the distinct P015-009 contract.
