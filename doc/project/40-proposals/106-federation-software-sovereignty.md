# Proposal 106: Federation Software Sovereignty

Status: **Proposed (Draft)**. Date: **2026-11-28**.

Based on:

- [Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
  Art. III.1 (members control their tools and working environments), III.2
  (local-first, offline and self-hosted operation), III.4 (exit), III.5 (fork),
  III.6 (quiet node) and III.7 (consent for data leaving the node).
- [Node Rights Card](../../normative/50-constitutional-ops/en/NODE-RIGHTS-CARD.en.md):
  agentic subsidiarity. Any restriction needs an explicit basis,
  proportionality, a trace, appeal and the right to exit.
- [P051 §1](051-swarm-membership-and-reputation-bootstrap.md#1-membership-bootstrap-is-relational):
  membership is evaluated per influence surface, not as one admission bit; its
  adjudication and appeal paths.
- [P076 §6](076-federation-identity-and-network-selector.md#collective-org-action-decide-then-co-sign):
  every class of org act gets its own custody purpose.
- [P085](085-operator-sovereign-extensibility-and-experiment-packages.md):
  federated peers negotiate compatibility without surrendering local
  sovereignty.
- [P102](102-community-brand-and-naming-layers.md),
  [P103](103-electum-decision-and-voting-substrate.md),
  [P104](104-post-quantum-cryptographic-migration.md),
  [P105](105-swarm-genesis-founding-ceremony.md),
  [P025](025-seed-directory-as-capability-catalog.md),
  [P079](079-cross-federation-alliance.md)
- Node `TRADEMARKS.md`, `LICENSING.md` (AGPL-3.0-only by default) and
  `docs/release/README.md` (upstream release readiness).
- [The Update Framework specification](https://theupdateframework.github.io/specification/latest/)
  and [Reproducible Builds](https://reproducible-builds.org/).
- Source: design discussion of 2026-11-28. The project owner asked that a
  federation have more say over the client its members run.

## Executive Summary

A federation becomes sovereign over its software the way a GNU/Linux
distribution is: it keeps its own repository. In it, the federation adopts
unmodified upstream releases by digest or builds the client from published
source with its own patches and security backports, and signs releases with
its own keys. Upstream changes reach members only after the federation adopts
them; upstream is a source, never an authority. Members' devices install
these releases automatically unless they opt out at installation.

The federation does not govern devices. It governs its shared space. A signed
conformance policy defines observable protocol floors (contract versions,
algorithm ids, transports, required features). Meeting those floors is a
condition of membership, evaluated per influence surface. A member whose
client falls below a floor loses the surfaces where the weakness could harm
others, after a stated grace period, with a trace and an appeal. That member
keeps local use, export and exit. Any conforming client counts, including
forks; the federation's distribution is the easy path, not a requirement.

Updates use The Update Framework's threshold roles. An update activates only
after three checks pass: independent rebuilders reproduce it, it appears in a
witnessed transparency log, and a time lock expires. The federation root pack
carries only authority, as three new custody purposes. It carries no
locations, so an ordinary release never touches the root.

Apart from the brand permission, which Node `TRADEMARKS.md` version 1.1
records, everything here is planned; nothing is implemented.

## Context and Problem Statement

1. **Fact.** No update mechanism exists. Node has no updater; the only signed
   release tooling covers Inquirium model packages
   (`node:inquirium-model-release-tool`). Bundled middleware ships inside the
   Node distribution.
2. **Fact.** `federation-root.v1` has no software or update locators. Trust
   flows the other way: the software embeds the `orbiplex-main` fixture, and
   IAL5 keys are pinned by the software release process (Root Identity and
   Nyms §7).
3. **Fact.** A federation cannot learn which binary a peer runs.
   `node-advertisement.v1` carries `schema/v`, `key/alg` and
   `transports/supported`, but no client identity. A self-reported version
   would prove nothing, and hardware remote attestation would make device
   vendors the arbiters of admission. That breaks Art. III.2 and III.5.
4. **Fact.** Peers can observe protocol behaviour: artifact schema versions,
   algorithm ids, transports and capabilities.
5. **Fact.** Node is AGPL-3.0-only by default. Distributing a modified build
   requires publishing its corresponding source.
6. **Fact.** The trademark policy allows redistribution of unchanged official
   releases and rebuilds of unchanged official source with the supplied
   branding, provided the builder identifies itself. A publicly distributed
   *modified* product needs a distinct name and icon unless written
   permission exists; "based on Orbiplex" stays permitted. Official releases
   are designated by the rights holder. On 2026-11-28 the rights holder
   granted a standing permission for federation builds (D10), recorded in
   `TRADEMARKS.md` version 1.1 together with the logo files.
7. **Fact.** P051 evaluates membership per influence surface (`routing`,
   `broadcast`, `custody`, `public-publishing` and others), not as one global
   admission bit.

**Problem.** A federation carries collective risk from its members' clients.
One weak protocol version can harm everyone. It also depends on an upstream
whose changes it does not control. It needs four things:

- its own release path;
- fast and safe security rollout;
- a membership rule that excludes harmful protocol behaviour;
- members' constitutional control over their devices, preserved.

## Proposed Model / Decision

### 1. Principle and layering {#principle}

**The federation is sovereign over its shared space and its distribution;
members are sovereign over their devices.** Every mechanism below acts on one
of three planes:

| Plane | Owner | Acts on | Never acts on |
| :--- | :--- | :--- | :--- |
| Distribution | Federation release maintainers | What the federation builds, signs and offers | What a member chooses to install |
| Policy | Federation, by charter procedure | Which observable protocol behaviour is admitted on which surface | Binary identity, local operation, data |
| Enforcement | Every conforming peer and official service | Whether to serve a peer on a surface | The peer's device |

**What this proposal owns:**

- the federation repository contract;
- the conformance policy artifact and its evaluation;
- the update security model;
- the two custody purposes;
- the membership consequences of non-conformance.

**What it does not own:**

- upstream release designation (the rights holder);
- brand permissions (`TRADEMARKS.md`);
- P051 adjudication itself;
- platform stores.

### 2. Federation repository {#repository}

The federation runs a repository in the GNU/Linux distribution sense:

- **Source.** A channel carries two kinds of artifact. An unmodified upstream
  release is adopted by digest from the upstream repository, without
  rebuilding (D12, §4). A federation build is an upstream official release
  plus a published federation patch series: security backports, defaults,
  the bundled federation root, branding.
- **Version.** Federation builds use `<upstream-version>+<federation-tag>.<n>`,
  for example `0.9.3+meadow.2`; the federation bumps `<n>` for its own
  patches. Adopted upstream artifacts keep the upstream version.
- **Channels.** `stable`, `security` and `testing`. A member follows one
  channel; `security` carries only fixes.
- **Independence.** An upstream release reaches members only after the
  federation adopts it into a channel. An upstream regression, licensing
  change or compromise stops at the federation boundary.
- **Reproducibility.** Every artifact must rebuild bit-for-bit from the tagged
  source and a declared build environment.
- **Source obligations.** The repository publishes the corresponding source
  for every binary, which satisfies AGPL distribution duties, and documents
  the network-interaction source offer where AGPL §13 applies.
- **Name.** The rights holder grants a standing permission for federation
  builds (D10). A federation build, modified or not, may keep the upstream
  product names and in-product branding, including the Orbiplex logo and
  application icons, instead of adopting a distinct name and icon, on two
  conditions:
  - every welcome screen that shows the federation's name or logo keeps the
    words "powered by Orbiplex" or "based on Orbiplex" (the P102 §10.1 footer
    already does);
  - documentation that names the product or describes its origin refers to
    the Orbiplex project.

  The federation still presents itself under its own name (P102); the
  permission does not make the Orbiplex logo the federation's identity. Node
  `TRADEMARKS.md` version 1.1 records the permission, which also covers the
  logo files under the brand-asset license. It lapses for any build that
  breaks a condition.
- **Scope.** Node daemon, Node UI, Node Desktop and bundled middleware.
  Inquirium model packages keep their own release path (Open Question 5).

Repository locations (mirrors) are mutable. They live in TUF metadata and in
the P105 document index, never in the root pack.

### 3. Authority: three custody purposes {#authority}

The next root version adds three custody purposes, following the P076 §6
rule that a new class of org act gets its own purpose through a schema
revision:

| Purpose | Signs | Typical rule | Holders |
| :--- | :--- | :--- | :--- |
| `software-release` | The repository's TUF root metadata | Threshold, at least a strict majority | Release maintainers |
| `conformance-policy` | `federation-conformance-policy.v1` | Threshold, at least a strict majority | As the federation's charter decides |
| `conformance-emergency` | Emergency policies with a sunset (§5.3) | Lower threshold | As the charter decides |

- **Who holds the keys.** Release maintainers are not Key Guardians. Their
  mandate differs (proposed constitutional `const:def.16`). Guardians assign
  the release custody rule as a custody act, but they do not sign releases.
- **Root changes.** Rotating release keys changes the root pack, under the P105
  continuity rule. An ordinary release never does.
- **Binding the two chains.** A client refuses a TUF root whose root-role keys
  and threshold differ from the active root pack's `software-release` rule.
  A captured repository therefore cannot introduce its own trust anchor.

### 4. Update security {#updates}

The repository follows The Update Framework's model rather than inventing one:

| TUF role | Holder | Threshold | Expiry |
| :--- | :--- | :--- | :--- |
| `root` | `software-release` rule keys | The rule's threshold | Long; rotated through the root pack |
| `targets` | Release maintainers (delegated) | At least 2 | Medium |
| `rebuilders` (delegated) | Independent rebuilders | `k` of `n` | Per attestation |
| `snapshot`, `timestamp` | Repository operator, online keys | 1 | Short (freeze protection) |

**An artifact may be installed only when all of these hold:**

1. TUF verification passes: signatures, thresholds, expiry and rollback
   protection.
2. At least `k` rebuilders listed in the `rebuilders` role signed a
   `federation-rebuild-attestation.v1`. Each attestation states that the
   artifact digest reproduces from the named source commit and build
   environment.
3. The release appears in an append-only transparency log with independent
   witness cosignatures. The client verifies inclusion.
4. The release's `not_before` time has passed. The default delay is 72 hours
   on `stable` and 24 hours on `security`. Shortening it requires the
   `conformance-emergency` threshold in addition to `targets`.

**Upstream artifacts (D12).** Upstream publishes its own TUF repository:
reproducible, threshold-signed releases with its own transparency log. A
federation adopts an unmodified upstream artifact by listing its digest in
its own `targets` metadata; it does not rebuild it. All four conditions above
still apply under the federation's TUF root. The federation's `rebuilders`
role may list upstream rebuilders next to its own, and the client checks
inclusion in the upstream log as well as in the federation log. An upstream
signature alone never installs anything on a member's device. Upstream
introduces this in stages: first signed, reproducible releases with a log,
then the full TUF repository (P106-009).

**Client behaviour:**

- Versions are monotonic. The member may pin a version, roll back to the
  previous one, or switch channels.
- Fetching sends no identifiers: content-addressed requests over any mirror.
  Offline bundles can be imported by hand (Art. III.2).
- The updater installs only repository artifacts. No federation message can
  make a node execute code outside this path.

**Default.** Installation shows automatic updates from the federation
repository as preselected. The member may opt out at that moment and change
the choice at any time later. Opting out never affects membership; only
conformance does.

**Cold profiles.** Guardian and other cold profiles (P105) default to manual,
offline-imported updates, because they are air-gapped by design.

**Platforms with mandatory stores.** Where an operating system requires store
distribution, the federation publishes through the store and the platform
performs updates. Conformance (§5) works the same on every platform.

### 5. Conformance policy and membership {#conformance}

#### 5.1 The artifact

```json
{
  "schema": "federation-conformance-policy.v1",
  "federation_id": "meadow-commons",
  "policy_version": 7,
  "issued_at": "2027-03-01T12:00:00Z",
  "floors": [
    {
      "rule_id": "agora-record-min-v2",
      "observation": {
        "kind": "artifact-schema-min",
        "family": "agora-record",
        "min_version": 2
      },
      "surfaces": ["broadcast", "public-publishing", "routing"],
      "severity": "high",
      "announced_at": "2027-03-01T12:00:00Z",
      "effective_at": "2027-03-15T12:00:00Z",
      "rationale_ref": "advisory:meadow-2027-004"
    }
  ],
  "build_advisories": [
    {
      "distribution": "meadow-node",
      "release": "0.9.1+meadow.1",
      "advisory_ref": "advisory:meadow-2027-003"
    }
  ],
  "signatures": []
}
```

- **Signing.** Signatures cover `"federation-conformance-policy.v1\0" ||
  canonical-json(policy without signatures)` and must satisfy the
  `conformance-policy` rule of the active root.
- **Ordering.** `policy_version` is monotonic.
- **Effect of each floor.** It restricts only the surfaces it names, and only
  from `effective_at` onward.

#### 5.2 What a floor may observe

Observation kinds form a closed set. A new kind needs a schema revision, so
a policy cannot quietly regulate something peers cannot see.

| Kind | Observes | Example |
| :--- | :--- | :--- |
| `artifact-schema-min` | Minimum version of an artifact family a peer emits | `agora-record` at least v2 |
| `alg-allowed` | Algorithm ids in keys and signatures | Hybrid signatures after the P104 deadline |
| `transport-allowed` | Advertised transports | Retire a transport with a known flaw |
| `feature-required` | A capability the peer must support on that surface | A rate-limit handshake on relays |

**Excluded by construction:**

- binary identity;
- telemetry;
- local behaviour;
- content;
- anything else a peer cannot observe on the wire.

**Build advisories.** `build_advisories[]` inform operators. A client compares
them with its own build locally, warns its operator and may step down from the
affected surfaces by itself. Clients never declare their build to peers (D11),
so advisories add no fingerprinting surface and no false sense of
enforcement; floors handle the behaviour that matters.

#### 5.3 Proportionality, emergency and appeal

| Severity | Minimum grace between `announced_at` and `effective_at` | Surfaces that may be restricted |
| :--- | :--- | :--- |
| `normal` | 30 days | Any listed surface |
| `high` | 7 days | Surfaces where the weakness harms others |
| `critical` | None, emergency procedure only | Surfaces where the weakness harms others |

**Emergency.** A `critical` floor is signed under `conformance-emergency`. It
may only add restrictions, and it carries an `expires_at` no later than 14
days after issue. It lapses unless the regular `conformance-policy` threshold
ratifies it, typically after a P103 vote with a `ratify` gate where the
charter requires one. Restrictive emergency acts are therefore always
time-bound.

**Never restricted:**

- `local-read`;
- quiet-node operation (Art. III.6);
- export (Art. III.3);
- exit (Art. III.4).

**Trace and appeal.** Every refusal or restriction cites the policy version and
`rule_id`. The affected member sees what to change, by when, and where to
appeal, through the P051 adjudication paths. Restoring conformance restores
the surfaces automatically; no reapplication is needed.

#### 5.4 Who enforces

- Every conforming peer evaluates the active conformance policy on the
  surfaces it serves.
- Official services, meaning those with a `federation-service-endorsement.v1`,
  MUST enforce it. Community services SHOULD.
- A peer that falls below a floor is not expelled from the federation. It is
  restricted on the named surfaces, in the P051 sense of sluices around shared
  influence.

### 6. Membership without a mandated binary {#membership}

Conformance is a condition of membership; a particular binary is not.

- A fork, an independent implementation or a self-built client is a full
  member when it meets the floors (Art. III.5).
- The federation's distribution is supported and convenient. It is not
  privileged in admission, routing or governance.
- Opting out of automatic updates is a member's right. It becomes relevant
  only if the member then falls below a floor.

**Inference.** This keeps the policy enforceable and honest. A floor is
something every peer can check for itself. A binary requirement could only be
"checked" by trusting self-reports or by surrendering device control to
hardware vendors.

### 7. Relationship to existing components {#relations}

| Component | Relationship |
| :--- | :--- |
| P076 / S041 | Root schema revision for the `software-release`, `conformance-policy` and `conformance-emergency` purposes; endorsed services enforce |
| P105 | Purpose changes follow the continuity rule; the document index lists repository mirrors and advisories; cold profiles update offline |
| P051 | Surfaces, sluices and adjudication; restoration on conformance |
| P085 | Compatibility is negotiated, not imposed on local operation |
| P103 | Ratifies emergency floors and adopts ordinary policy changes where a vote is required |
| P104 | `alg-allowed` floors carry its deprecation deadlines; release metadata may adopt composite signatures |
| P102 | Product names of modified federation builds |
| P079 | Allied federations may share a repository or rebuilders (Open Question 4) |
| Upstream release readiness | Upstream designates official releases; the federation adopts them into channels |

### 8. Scenario: a weakness in an older contract version {#scenario}

1. A flaw in `agora-record` v1 lets a crafted record amplify relay traffic
   across the federation. Upstream fixes it in 0.9.4 by emitting and requiring
   v2.
2. Meadow's maintainers backport the fix as `0.9.3+meadow.3` on `security`.
   Four of five rebuilders reproduce it, and the transparency log witnesses
   it. The 24-hour time lock runs out and automatic updates install it.
3. The charter procedure adopts conformance policy v7. It adds the floor
   `agora-record-min-v2` on `broadcast`, `public-publishing` and `routing`,
   severity `high`, effective in 14 days.
4. Bob opted out of automatic updates and runs an older build. His node shows
   the rule, the deadline and the appeal path. He does nothing.
5. After `effective_at`, relays and peers stop accepting v1 records from Bob
   on the three surfaces. Bob still reads, exports, messages contacts on
   unrestricted surfaces, and may leave.
6. Bob updates, or switches to a fork that emits v2. His surfaces return at
   once.

Had the flaw been actively exploited, step 3 would instead be an emergency
floor effective immediately. That floor lapses after 14 days unless ratified.

## Invariants

1. The federation never controls what a member installs; it controls only what
   it offers and what it admits on shared surfaces.
2. Membership depends on observable conformance, never on binary identity.
3. A floor observes only wire-visible behaviour from a closed set of kinds.
4. A floor restricts only its named surfaces, never `local-read`, quiet-node
   operation, export or exit.
5. Every restriction cites a policy version and rule id and has an appeal
   path; restoring conformance restores surfaces without reapplication.
6. Restrictive emergency floors expire within 14 days unless ratified.
7. No artifact installs without TUF verification, `k` rebuilder attestations,
   witnessed log inclusion and an expired time lock.
8. A TUF root is accepted only when it matches the active root pack's
   `software-release` rule.
9. Update fetching carries no member identifiers, and offline import is always
   available.
10. Opting out of automatic updates never by itself affects membership.
11. Ordinary releases never change the root pack; only release-key rotation
    does.
12. Every distributed binary has published corresponding source.
13. A federation build keeps the attribution required by the standing brand
    permission: "powered by Orbiplex" or "based on Orbiplex" on every welcome
    screen showing the federation's name or logo, and a reference to the
    Orbiplex project in documentation naming the product or its origin.
14. Clients never declare their build to peers.
15. An upstream signature alone never installs anything; every artifact,
    adopted or built, passes the federation's own TUF root.

## Trade-offs

### Decision record {#decision-record}

Status: accepted for this draft. Date: 2026-11-28. Context: the problem
statement above. D1–D4 and D10–D12 were decided by the project owner; D5–D9
are proposed by this draft for review.

| ID | Decision | Options considered | Consequences |
|---|---|---|---|
| D1 | Goals: security, protocol coherence and independence from upstream | brand control; abuse defence | shapes a distribution plus a policy, not a control channel |
| D2 | The federation keeps its own repository and release keys | approve upstream releases only | real independence; release maintenance, rebuilders and infrastructure to fund |
| D3 | Automatic updates on by default, opt-out at installation | opt-in; mandatory | fast security rollout; a captured release path would reach many devices, hence D5 |
| D4 | Conformance is a condition of membership | official services only | protects the whole federation; requires proportionality, emergency sunset and appeal |
| D5 | TUF roles, rebuilder quorum, witnessed log, time lock | single signing key; signatures without reproducibility | compromise needs several independent parties and stays visible before activation; slower releases |
| D6 | Membership tests observable behaviour, never binaries | self-reported versions; hardware attestation | enforceable and fork-compatible; cannot catch a well-behaved but malicious build, which abuse handling must address |
| D7 | Authority as custody purposes in the root; locations outside | locators in the root; authority outside the root | one trust chain; releases never touch the root |
| D8 | Restriction per P051 surface, never expulsion | single admission bit | proportional consequences; more evaluation logic in peers |
| D9 | No hardware remote attestation | attestation for admission | keeps sovereignty from passing to device vendors and keeps offline and fork rights |
| D10 | Standing brand permission for federation builds, conditioned on attribution on welcome screens and in documentation | distinct name and icon per federation; case-by-case permission | no rebranding burden or fragmentation; provenance stays visible; conditions enforced by the trademark policy, not the protocol |
| D11 | No client build declarations to peers | coarse declaration within the federation | no fingerprinting; advisories act only locally |
| D12 | Upstream publishes its own TUF repository; federations adopt unmodified upstream artifacts by digest under their own TUF root | every federation rebuilds everything; federations trust upstream signatures directly | small federations need no build farm; shared rebuilders and an extra log witness; the project carries threshold keys, a log and rebuilders; upstream stays a source, not an authority |

### Further trade-offs

- **Default-on updates.** Faster than any opt-in and riskier if the release
  path is captured. D5 and the binding to the root pack carry that risk.
- **Closed observation kinds.** Safer against policy creep, slower to extend.
- **Grace periods.** Fairer to members, longer exposure to the weakness. The
  emergency path covers the worst cases at the price of a sunset and
  ratification.
- **Standing brand permission.** Removes rebranding work and fragmentation
  across federations. Provenance then rests on the attribution conditions,
  which the trademark policy enforces, not the protocol.
- **Upstream TUF.** Lowers the cost of running a federation repository and
  shares rebuilders across federations. The project takes on threshold
  release keys, a public log and rebuilders, which IAL5 key distribution
  needs anyway (Root Identity and Nyms §7).

## Failure Modes and Mitigations

| Failure | Effect | Mitigation |
| :--- | :--- | :--- |
| Release keys stolen | Malicious update signed | Threshold `targets`; rebuilder quorum; witnessed log; time lock; TUF root bound to the root pack |
| Upstream compromised | Malicious code at the source | Upstream threshold signatures and log; federation adoption gate under its own TUF root; review of the patch series; reproducibility against named commits |
| Rebuilders collude | False reproduction claims | `k` of `n` independent rebuilders with declared independence; anyone can rebuild and contest |
| Repository withholds updates | Members stay on vulnerable versions | TUF timestamp expiry surfaces staleness; mirrors; offline bundles |
| Bad update bricks nodes | Mass outage | `testing` before `stable`; staged rollout (Open Question 1); one-step rollback |
| Floor raised to exclude dissenters | Governance capture by policy | Closed observation kinds; charter procedure and P103; sunsets on emergencies; trace and appeal |
| Floor too aggressive | Members cut off without real risk | Severity-based grace; surfaces limited to harm to others; automatic restoration |
| Forks disadvantaged | De facto mandated binary | Membership tests only floors; distribution not privileged |
| Update traffic deanonymizes members | Device and version fingerprinting | Identifier-free, content-addressed fetching over mirrors |
| Offline or cold nodes fall behind | Restriction of rarely online nodes | Offline import; grace periods; cold profiles exempt from shared surfaces they do not use |
| Federation build drops the required attribution | Provenance hidden; permission lapses for that build | Release review checks welcome screens and documentation; conditions recorded in `TRADEMARKS.md` version 1.1 |
| Binary without source | AGPL breach | Corresponding source published per artifact |

## Open Questions

1. **Staged rollout.** Should automatic updates roll out by cohort, with
   automatic halt on error reports? Error reports must not become
   telemetry (Art. III.7).
2. **Rebuilders.** How are rebuilders chosen, and how is their independence
   declared and checked?
3. **Emergency limits.** Is 14 days the right sunset, and which threshold
   suits `conformance-emergency`?
4. **Shared repositories.** May allied federations (P079) share a repository,
   rebuilders or a transparency log?
5. **Model packages.** Should Inquirium model packages join the federation
   repository or keep their own release path?
6. **Grace values.** Are 30 and 7 days the right minimum grace periods?

## Next Actions

1. Freeze the conformance policy, its observation kinds, the emergency rules
   and the surface mapping, with golden vectors.
2. Freeze the repository contract: TUF role layout, rebuild attestation,
   transparency log inclusion, time lock, and the binding to the root pack.
3. Contribute the three custody purposes to the next root version, together
   with P105's fields.
4. Build the updater with offline import and identifier-free fetching; build
   enforcement in peers and official services.
5. Write the federation release-maintainer HOWTO, covering patch series,
   naming, attribution and source publication.
6. Upstream: publish signed, reproducible releases with a transparency log,
   then the full TUF repository (P106-009).

## Implementation Tracker

All rows except P106-010 are planned. Documentary adoption is not runtime
completion.

| ID | Task | Status | Depends on | Acceptance / owners |
|---|---|---|---|---|
| P106-001 | Freeze `federation-conformance-policy.v1` | todo | P051 surfaces | Schema, signing domain, closed observation kinds, severity grace table, emergency sunset and ratification, never-restricted surfaces, refusal codes citing policy version and rule id; golden vectors |
| P106-002 | Custody purposes in the next root version | todo | P076-BRAND-001; P105-005 | `software-release`, `conformance-policy` and `conformance-emergency` in the bumped schema; loader validation; continuity under P105 |
| P106-003 | Repository contract | todo | P106-002 | TUF role layout and expiries; `federation-rebuild-attestation.v1`; transparency log inclusion and witness cosignatures; `not_before` time lock; TUF root bound to the root pack rule; channel and version scheme |
| P106-004 | Updater | todo | P106-003 | Verification of all four install conditions; pinning, rollback, channel switch; identifier-free mirror fetching; offline bundle import; opt-out at installation and later; manual mode for cold profiles |
| P106-005 | Conformance evaluation in peers | todo | P106-001 | Per-surface evaluation of the active policy; official services enforce; restriction notices with rule, deadline and appeal path; automatic restoration |
| P106-006 | Release-maintainer tooling and HOWTO | todo | P106-003 | Patch series publication, reproducible build environment, source publication per artifact, attribution checks under the standing brand permission |
| P106-007 | Rebuilder role | deferred | P106-003; Open Question 2 | Rebuilder enrolment, independence declaration, attestation tooling, public contest path |
| P106-008 | Staged rollout | deferred | P106-004; Open Question 1 | Cohorts and halting without telemetry |
| P106-009 | Upstream TUF repository | todo | P106-003; D12 | Stage 1: upstream reproducible, threshold-signed releases with a transparency log; stage 2: full TUF repository; federation adoption by digest without rebuilding unmodified releases; owner: Orbiplex project |
| P106-010 | Record the standing brand permission | done | — | Node `TRADEMARKS.md` version 1.1 (2026-11-28) records the federation-build permission with its two attribution conditions, the logo files and the lapse rule; package-notice pin and desktop projection updated; owner: rights holder |
