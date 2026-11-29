# Proposal 105: Swarm Genesis Founding Ceremony

Status: **Proposed (Draft)**. Date: **2026-11-28**. Revised: **2026-11-29**
(open questions resolved; Guardian powers moved to P107).

Based on:

- [Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
  `const:norm.11`: the DIA Constitution's versions have equal force. A local
  instrument identifies its own authoritative texts.
- Proposed revisions under review on 2026-11-28: the constitutional
  definition `const:def.16` (Key Guardians) and the community self-government
  amendment
  (`doc/normative/40-constitution/en/COMMUNITY-SELF-GOVERNMENT-AMENDMENT.en.md`),
  whose Test 8 states that a valid root pack proves no local adoption.
- [`DIA-ROOT-001` Root Charter](../../normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md)
  §3–7: threshold floor, dedicated key-holder identities in a separate
  `data-dir`, keys, frozen ceremony shape, rotation and emergency removal. The
  proposed revision of its §2 names the key holders *Key Guardians*.
- [`DIA-ENTRENCH-001` §2.2](../../normative/50-constitutional-ops/en/ENTRENCHMENT-CLAUSE.en.md#22-conditions-for-amending-the-non-negotiable-core)
  for changes affecting DIA's protected core. A community's own amendment
  procedure is established by its constituent act.
- [Root Identity and Nyms §2](../../normative/50-constitutional-ops/en/ROOT-IDENTITY-AND-NYMS.en.md#2-core-principles)
  point 2 and [S021](../60-solutions/021-agora-authority/021-agora-authority.md):
  high-assurance keys anchor and attest; they are not for day-to-day signing.
- [P076](076-federation-identity-and-network-selector.md):
  [§3 presentation metadata](076-federation-identity-and-network-selector.md#federation-presentation-metadata-planned),
  §4 (dedicated root-custodian identities, frozen ceremony shape),
  [§6 collective org action](076-federation-identity-and-network-selector.md#collective-org-action-decide-then-co-sign)
  and [keyless org identifiers](076-federation-identity-and-network-selector.md#keyless-identifiers-for-federation-root-orgs);
  tasks P076-013, -014, -026, -033, -040, -041 and -BRAND-001.
- [P102 §2.1](102-community-brand-and-naming-layers.md#21-naming-layers-after-this-proposal):
  a federation selector is not a community name.
- [P025](025-seed-directory-as-capability-catalog.md),
  [P054](054-user-maintained-federated-seed-directory.md),
  [P031](031-participant-key-passphrase-lock.md),
  [P034](034-node-operator-binding-and-derived-node-assurance.md),
  [P103](103-electum-decision-and-voting-substrate.md),
  [P104](104-post-quantum-cryptographic-migration.md),
  [P106](106-federation-software-sovereignty.md),
  [P107](107-guardian-powers.md)
- [S041](../60-solutions/041-federation-root/041-federation-root.md), the
  [root ceremony HOWTO](../../ops/howto/federation-root-ceremony-howto.en.md),
  the [bootstrap and trust HOWTO](../../ops/howto/federation-bootstrap-and-trust-howto.en.md)
  §3 and §12, and `node:tools/federation-root-ceremony/README.md`.
- [Console participant identity memo](../20-memos/console-participant-identity-create-and-import.md).
- Source: design discussion of 2026-11-28 on a guided founding ceremony for
  the first circle of a federation's key holders.

## Executive Summary

Swarm Genesis is a guided mode of the Orbiplex UI that takes each prospective
Key Guardian of a new federation through the creation and signing of the
federation's first root pack. It replaces a coordinator-driven sequence of CLI
commands with a resumable wizard, without changing who holds authority: the
roster is still a governance decision, every Guardian still verifies the exact
bytes they sign, and no private key ever leaves its owner's machine.

The ceremony has two rounds. In the first, each Guardian creates a dedicated
identity in a separate cold profile and exports a self-signed enrollment
record. In the second, the coordinator's frozen draft returns, each Guardian
reviews and signs it, Guardians exchange detached signatures with each other,
and every Guardian assembles the same canonical pack locally. A shared pack
digest, read aloud and compared, closes the ceremony. Installation and a
verified backup follow.

The proposal also changes four contracts beneath the wizard:

1. Assembled packs get one canonical byte form, so independent assemblers
   produce identical files.
2. A custody continuity rule: every key added to a custody rule co-signs the
   pack that adds it, and every later pack meets its predecessor's threshold.
   For a genesis pack this means unanimity. A fresh installation verifies the
   chain back to a pinned genesis digest.
3. Root v1, revised before its first production pack, anchors by digest the
   documents under which the root is operated (always the root charter, a
   constitution where one applies) and links each pack to its predecessor.
4. A separately signed document index carries the documents' mutable
   locators, together with those of other normative documents and public
   contracts.

Guardian keys use the composite post-quantum suite of P104 from the start.
The powers a federation may grant its Guardians, and the root fields that
declare them, belong to P107. Everything here is planned; nothing is
implemented.

## Context and Problem Statement

1. **Fact.** The ceremony exists only as an offline Python tool driven by a
   coordinator (`node:tools/federation-root-ceremony/`). The
   [HOWTO](../../ops/howto/federation-root-ceremony-howto.en.md) defines
   Coordinator, Custodian and Verifier roles, ten steps and failure rules.
   Detached signatures cover the canonical payload without `signatures[]`, and
   assembly sorts them by `key_public`.
2. **Fact.** `DIA-ROOT-001` §4 requires a dedicated identity used only for
   root approval, rotation and recovery, kept in a separate `data-dir`. It must
   never be a nym, an ordinary operator identity or a day-to-day participant
   key. P076 §4 gives the reason: `signatures[].key_public` is a public, stable
   correlation handle. The tool README repeats the rule for node participant
   keys.
3. **Fact.** An org root names its authorized signer keys inside
   `custody_policies[]` before the digest is frozen. The tool never derives the
   roster from signatures found on disk, and the daemon rejects signatures that
   no root or custody rule accounts for (P076-041). A Guardian's key therefore
   has to exist before the draft can.
4. **Fact.** The daemon refuses to start without
   `<data-dir>/federation-root.v1.json` unless
   `federation.allow_bundled_fixture_root` is set, and it is off by default
   (`node:daemon/src/config.rs`, `apply_federation_root_pack_defaults`). With
   the fixture, the data-dir is bound to `orbiplex-main`, and
   `require_root_at_or_above` later refuses any other `federation_id`. A fresh
   profile cannot run the normal onboarding before its own root exists.
5. **Fact.** The tool writes an assembled pack as indented JSON in the key
   order of the draft. The daemon computes the pack digest over raw file bytes,
   pins it per `pack_version` and refuses the same version with a different
   digest. Two Guardians whose tools format the same pack differently would
   produce mutually refused files.
6. **Fact.** `federation-root.v1` is closed. It has no field for the genesis
   ceremony id, for a constitution anchor or for a link to the previous pack.
   The loader keeps a floor of `federation_id`, `pack_version` and digest; it
   does not check a new pack's signatures against the previous roster.
   **Inference.** No production federation exists, so v1 can still be
   revised in place; it freezes with the first production pack (D9).
7. **Fact.** The production profile lives in `~/.orbiplex`; every other profile
   lives in a sibling `~/.orbiplex-<suffix>`
   (`node:tools/orbiplex-node-control.py`, `node:SETUP.md`). `~/.orbiplex` is a
   data-dir, not a container.
8. **Fact.** The Seed Directory catalogues capability entries, each backed by a
   `capability-passport.v1` with an optional endorsement (P025, P054). It holds
   no federation-scoped document records.
9. **Fact.** Constitution `const:norm.11`: all language versions are faithful,
   self-contained expressions of one contract with equal force.

**Problem.** Founding a federation demands a precise ceremony from people who
are not necessarily operators. The ceremony must keep the existing guarantees
(no shared keys, verify-before-sign, authored roster, deterministic assembly).
It must also create the dedicated cold identity that the charter requires,
produce byte-identical results everywhere, and record unambiguously what the
Guardians agreed to, including the text under which they operate the root.

## Proposed Model / Decision

### 1. Scope, layering and terms {#scope}

**This proposal owns:**

- the genesis wizard and its profile and workspace contracts;
- ceremony artifacts: invitation, enrollment, manifest additions and
  transcript;
- the canonical byte form of assembled packs;
- the custody continuity rule;
- the constitution anchor;
- the document index.

**It does not own:**

- the root schema version and presentation block (P076-BRAND-001);
- keyless org-id derivation (P076-040);
- Seed Directory admission (P025);
- the decision procedures that precede a pack (charters, P103 Electum);
- rotation and endorsement wizards (future wizard modes).

| Layer | Component | Responsibility |
| :--- | :--- | :--- |
| L1 | `federation-genesis-core` (pure) | Profile slug, artifact validation, payload and pack digests, roster and continuity checks, canonical assembly, wizard state derived from a set of artifacts |
| L2 | Genesis host | Separate offline composition root: Guardian identity, signing, workspace store, installation |
| L3 | Genesis UI | Node UI genesis routes (hypermedia), Node Desktop genesis window, `orbiplex-node-control.py genesis` launcher |
| Reference | Python ceremony tool | Independent implementation and verifier; shares golden vectors with L1 |

**Terms:**

- *Key Guardian* (Guardian) is the human role of holding a root signing key
  under the proposed revision of `DIA-ROOT-001` §2. The proposed
  constitutional definition `const:def.16` keeps this mandate distinct from
  those of founders, councillors and arbiters: founding a community does not
  make anyone a Guardian, nor the reverse. P107 defines the extraordinary
  powers a federation may grant its Guardians.
- Schemas and tooling keep the technical terms *custodian* and *custody rule*.
- *Coordinator* is the HOWTO role that authors the invitation, roster, draft
  and manifest. A coordinator may also be a Guardian. The role confers no
  authority.

### 2. Profile and workspace {#profile}

**Profile name.** The slug comes from `federation-id`, the stable selector,
never from the presentation name. P102 keeps them apart, so a community rename
does not move a Guardian's keys. Derivation:

1. Lowercase ASCII letters. Ceremony payloads accept only ASCII.
2. Replace each run of whitespace with one `-`.
3. Refuse any remaining character outside `[a-z0-9-]`. Refusal, not
   replacement: `team/a` and `team-a` must never meet in one directory.
4. Collapse repeated `-`, trim `-` from both ends, refuse an empty result or a
   result longer than 64 characters, and refuse the reserved names `prod` and
   `dev`.

The profile name is `<slug>-root`. The data-dir is `~/.orbiplex-<slug>-root`,
which follows the existing sibling rule exactly. A Guardian profile never
nests inside another profile's data-dir.

**Selector form (D15).** The revised root constrains `federation-id` to
`^[a-z0-9][a-z0-9-]{0,63}$` without `prod` and `dev`, so the slug equals the
selector. The derivation above stays for defence in depth and for inputs that
predate the revision.

The mapping is not injective (`Meadow Commons` and `meadow-commons` give the
same slug). The profile marker therefore stores the exact `federation-id` and
`genesis-ceremony-id`. An existing directory is accepted only when its marker
matches exactly; that case is a resume, and every other existing directory is
refused.

**Workspace.** Ceremony material lives inside the profile, mirroring the HOWTO
layout so the CLI can work on the same directory:

```text
~/.orbiplex-meadow-commons-root/
├── genesis/profile.json                      ← profile marker
├── ceremony/<genesis-ceremony-id>/
│   ├── invitation.json
│   ├── enrollment.json                       ← this Guardian's record
│   ├── unsigned.federation-root.json
│   ├── manifest.json
│   ├── signatures/<key-cid>.sig.json         ← own and received
│   ├── out/federation-root.v1.json           ← canonical assembled pack
│   └── transcript.jsonl                      ← append-only local events
└── federation-root.v1.json                   ← installed pack
```

`genesis-ceremony-id` names a directory, so the invitation must use the form
`^[a-z0-9][a-z0-9-]{0,63}$`. Signature files are named by the CID part of the
signer's `key_id` (the `u…` text after `orbiplex:key:`), because colons are
not portable in file names. **Inference.** On a case-insensitive file system
such names stay unique in practice: ignoring case still leaves over 400 bits
of the digest. Workspace files are facts: they are added, never rewritten.
Aborting a draft appends a transcript event and deletes nothing.

**Cold profile.** A Guardian profile:

- installs no launcher service;
- has no bootstrap peers or Seed Directory sources of its own;
- never signs or publishes `node-operator-binding.v1`;
- never advertises a node.

A host-local operator binding is acceptable because it stays inside the
profile; the tool's `--data-dir` signing path relies on exactly that layout.
An air-gapped host is recommended, as in the tool README.

### 3. Ceremony artifacts {#artifacts}

All artifacts use the existing canonical JSON (ASCII, sorted keys, no
insignificant whitespace, no floating-point numbers). Field names follow the
hyphen-case rule of the revised root (D20). Every signature or proof names its
`suite` (P104), so a later suite needs no new shape. Guardian signatures use
`mldsa87+slhdsa-sha2-256s@v1`: both components are mandatory, and a record
missing either is refused (D17).

**3.1 Invitation.** `federation-genesis-invitation.v1` is authored by the
coordinator. It names what is being founded, so that a Guardian can decide
before generating a key and so that the wizard can derive the profile:

```json
{
  "schema": "federation-genesis-invitation.v1",
  "federation-id": "meadow-commons",
  "genesis-ceremony-id": "meadow-commons-genesis-001",
  "issued-at": "2026-12-01T10:00:00Z",
  "enrollment-closes-at": "2026-12-08T10:00:00Z",
  "coordinator-label": "Meadow founding coordinator",
  "proposed": {
    "guardian-count": 3,
    "federation-root-min-signers": 2,
    "purposes": ["federation-root", "electorate"],
    "powers-preset": "intervention"
  },
  "documents": [
    {"role": "constitution", "ref": "constitution:meadow-commons",
     "version": "1.0.0", "bundle-digest": "sha256:..."},
    {"role": "root-charter", "ref": "policy:meadow-root-001",
     "version": "0.1.0", "bundle-digest": "sha256:..."}
  ],
  "presentation-name": "Meadow Commons"
}
```

The invitation is unsigned and confers nothing. Its *invitation digest*
(`sha256:` base64url over its canonical form) travels through a second channel
and is embedded in each enrollment. Once P076-040 lands, the wizard derives
and shows the keyless org identifier from `federation-id` and
`genesis-ceremony-id`.

**3.2 Enrollment.** `federation-guardian-enrollment.v1` is produced by the
wizard after the Guardian's identity exists:

```json
{
  "schema": "federation-guardian-enrollment.v1",
  "federation-id": "meadow-commons",
  "genesis-ceremony-id": "meadow-commons-genesis-001",
  "invitation-digest": "sha256:...",
  "key/id": "orbiplex:key:uAVUTQ...",
  "key/descriptor": {"suite": "mldsa87+slhdsa-sha2-256s@v1",
                     "public-key": "..."},
  "key/backend": {"kind": "software"},
  "participant-id": "participant:...",
  "display-name": "Alice",
  "created-at": "2026-12-02T09:12:00Z",
  "proof": {"suite": "mldsa87+slhdsa-sha2-256s@v1",
            "mldsa87": "...", "slhdsa-sha2-256s": "..."}
}
```

`key/descriptor` carries the Guardian key's immutable descriptor as a JSON
value, and `key/id` is the CID of its canonical block (P104 §7.6). The
public key is the suite's single raw encoding, 2,656 bytes for the Guardian
suite. The wizard parses the
descriptor strictly, rebuilds the canonical block, checks that its CID equals
`key/id`, and renders the suite and keys for review. `proof` signs
`"federation-guardian-enrollment.v1\0" || canonical-json(record without
proof)` with both components of the Guardian key. The proof shows possession
and catches a mistyped or substituted key before the draft is frozen. It adds
no authority: the genesis signatures prove possession again. `key/backend`
records how the key is held; a hardware backend may later add a device
attestation (D16).

**3.3 Manifest.** The existing `federation-root-ceremony-manifest.v1` gains
`genesis-ceremony-id` (as P076-040 already requires) and `invitation-digest`.
It also fills its `custodians[]` list, written empty today, with one entry per
roster key: `key/id`, `display-name` and `enrollment-digest`. The wizard
requires the manifest's roster keys to equal, as a set, the authorized keys of
the draft's `federation-root` rule. Display names are public ceremony data;
they help people recognize each other and never decide anything.

**3.4 Draft, signatures and pack.**

- The unsigned draft is authored from the confirmed roster
  (`root-draft-from-roster --confirm-roster` or its L1 equivalent).
- The draft's custody rules list each authorized key by its full descriptor,
  so the assembled pack verifies without any lookup (P104 §7.6).
- Detached signature records take the composite shape of P104: `suite`,
  `key/id` and one value per component. The CLI uses the same shape.
- The assembled pack takes the canonical byte form defined in
  [§6](#assembly).

**3.5 Transcript.** `transcript.jsonl` records local events, each with the
local time and the digests involved: file received, check result, signature
made, abort, install and backup verification. It never enters a signed
artifact, and it may be redacted and published as the ceremony transcript.

**Drop dispatch.** The wizard has one drop target, plus an **Open** control
for the system file dialog. Dropped files are dispatched by data, not by
screen:

| Recognized by | Artifact | Accepted in state |
| :--- | :--- | :--- |
| `schema = federation-genesis-invitation.v1` | Invitation | Welcome |
| `schema = federation-root.v1`, empty `signatures` | Unsigned draft | Enrolled |
| `schema = federation-root-ceremony-manifest.v1` | Manifest | Enrolled |
| Exact key set `{suite, key/id, mldsa87, slhdsa-sha2-256s}` | Detached signature | Signed, Collecting |
| `schema = federation-root.v1`, non-empty `signatures` | Assembled pack (cross-check only) | Compare |

Signature records carry no `schema` field, so they are recognized by shape.
A file outside the table, or one that arrives out of state, is refused with
its reason.

### 4. Wizard flow {#wizard}

Genesis mode starts from `orbiplex-node-control.py genesis`. The command
launches the genesis host, the Node UI in genesis mode and a Node Desktop
window titled **Swarm Genesis Mode**. Until an invitation is accepted, the
session holds no data-dir. Existing genesis profiles found by marker under the
home directory are offered for resumption.

```mermaid
stateDiagram-v2
    [*] --> Welcome
    Welcome --> Profile: invitation accepted
    Profile --> Identity: profile created
    Identity --> Enrolled: enrollment exported
    Enrolled --> Review: draft and manifest accepted
    Review --> Signed: Sign
    Signed --> Collecting: own signature saved
    Collecting --> Compare: every roster key signed
    Compare --> Installed: Install
    Installed --> BackedUp: backup verified
    BackedUp --> [*]
    Review --> Aborted: Abort
    Collecting --> Aborted: Abort
    Compare --> Aborted: Abort
    Aborted --> Enrolled: awaiting a new draft
```

The state is a function of the workspace files. Closing the window loses
nothing, and a ceremony spread over several days resumes where it stopped.

| Screen | What the Guardian sees and does | Checks before continuing |
| :--- | :--- | :--- |
| G0 Welcome | Centered drop target, **Open** in a corner | Invitation shape and digest |
| G1 Profile | Federation id, derived slug, data-dir path, org id (after P076-040), invitation digest to confirm | Slug rules, marker match or absent directory |
| G2 Identity | Passphrase, recovery phrase shown once | Passphrase confirmation, three randomly chosen phrase words re-entered |
| G3 Enrollment | Enrollment file to send to the coordinator, own key fingerprint for a second channel | Proof verifies |
| G4 Review | Federation parameters in a fixed-height panel with its own scroll; raw canonical JSON on demand; payload digest | Federation id, ceremony id and invitation digest match; own key in roster; manifest roster equals draft roster; org id recomputes; genesis form (§7) |
| G5 Sign | Passphrase prompt; instructions to send the own signature to every other Guardian | Guardian types the first sixteen characters (96 bits) of the payload digest received through a second channel (D18) |
| G6 Collect | Roster checklist with names and fingerprints; list of received files with signer fingerprint and a ⊖ control to remove a mistaken entry | Each file valid, authorized and unique; **Continue** enabled only when every roster key is signed |
| G7 Compare | Pack digest, large and grouped, with the payload digest below | Guardian confirms that every Guardian read the same pack digest |
| G8 Install | Target path | Root admission by the shared L1 core, then an atomic write |
| G9 Backup | Checklist and verification; a self-revocation of the Guardian key is signed and stored with the backup (P107 §13) | Two media verified by digest; recovery phrase printed twice; passphrase kept apart; self-revocation verifies against the key |

**Review panel.** The structured summary comes first:

- `federation-id`, pack version and `issued-at`;
- the org identifier and whether it recomputes;
- every custody rule: purpose, mode, threshold and roster, with display names;
- attestation roots;
- bootstrap peers and Seed Directory entries;
- the document anchors: the root charter and, where present, the constitution;
- the Guardian powers (P107): each power in plain words with its `min-yes`,
  class, community gate, provisional lifetime and cooldown, followed by the
  ratchet flag, rotation and selection settings and assurance fields. Each
  setting has an explanation on demand.

Long rosters and peer lists scroll inside the panel; the page does not grow.

**Coordinator (D14).** In the first stage, coordinator work stays in the CLI.
`root-draft-from-roster` gains presets for the powers map
(`--powers technical|intervention|<file>`) and refuses a map below the P107
class minima. The wizard serves Guardians: it renders and explains every
setting of the draft they are asked to sign.

**Exchange topology.** Signatures travel as a mesh: each Guardian sends their
`.sig.json` to all others, and the coordinator may collect copies. A relay
chain, in which each person signs and forwards, adds latency and a single
broken link, and no security: every Guardian signs the same payload and
signatures never countersign each other (P076 §6).

**Abort.** If a Guardian declines, or the roster changes for any other reason,
the draft is voided. The coordinator authors a new draft, the digest changes,
and every Guardian signs again. Signatures over old bytes are never reused.

**Host and UI boundary.** The UI never parses keys or computes digests on its
own; it renders what the host returns. Dropped files go to genesis-host routes
as ordinary form uploads, and **Open** is a plain file input. This works the
same in a browser and in the desktop window.

**Assumption.** Under Tauri v2, the genesis window must disable the native
file-drop handler (`dragDropEnabled: false`) so the web view receives
standard drop events. This needs checking against the pinned Tauri version.

### 5. Guardian identity in genesis mode {#identity}

The genesis host creates a participant identity through the existing identity
crates:

- an encrypted `participant-key-envelope.v1` (P031; Argon2id with
  XChaCha20-Poly1305, per the tool README);
- a BIP39 recovery phrase following `orbiplex-participant-seed-v1`.

It differs from the normal **Create Participant** flow:

- no copy-to-clipboard for the recovery phrase;
- if the normal flow can retain the recovery seed on the node, genesis mode
  never does;
- confirmation by re-entering chosen words, not by a button;
- no node identity, no advertisement and no network activity.

The same profile later serves every Guardian act — rotation, endorsement,
recovery and P107 interventions — through the CLI today and through future
wizard modes.

**Suite (D17).** The Guardian key is a composite ML-DSA-87 and
SLH-DSA-SHA2-256s pair. Both components derive from the recovery seed under
separate purposes (P104), so the recovery phrase restores the whole key. One
Guardian signature carries about 34 KB. Hardware backends are allowed, not
required (D16).

**Assurance (D19).** The circle declares each seat's IAL in `guardian/ial`
(P107 §11). Genesis mode records no civil identity.

**Why a separate composition root.** The daemon cannot start before a root
exists ([Context](#context-and-problem-statement), fact 4), and the UI must not
hold keys. The genesis host composes only the identity, signing, workspace and
installation owners. It has no federation activation, no peer runtime and no
middleware. Once a pack is installed, the profile is an ordinary Guardian
`data-dir` that passes `check-config`.

**Speculation.** The host can be assembled from the `identity`, `crypto`,
`canonical-json` and `signer-core` crates. Their APIs were not checked for
this draft.

### 6. Deterministic assembly and digests {#assembly}

**Order.** Signatures are sorted by `key/id` (P076 §6, P104). Signature
records carry no time: the schema's `Signature` object is closed. An unsigned
`signed-at` would be unauthenticated metadata, and a signed time would need a
new signature contract. `issued-at` already dates the pack. Receipt times
belong in the transcript.

**Bytes.** The assembled pack is exactly
`canonical-json(pack)`, with `signatures[]` sorted by `key/id` and no
trailing newline. The same canonicalization already produces the signed
payload.

**Inference.** Each Guardian signs once and sends the signature as a file.
Assemblers never recompute signatures; they sort the same records, so every
assembler writes identical bytes, although ML-DSA signing is randomized by
default (FIPS 204 hedged mode). That is what makes comparing digests
meaningful.

**Two digests, two names.** Both use the `sha256:` base64url form:

| Name | Covers | Equals |
| :--- | :--- | :--- |
| Payload digest | Canonical pack without `signatures[]` | The digest frozen before signing |
| Pack digest | The installed file's bytes | `sha256` of the file and the daemon's `pack_digest` |

The wizard and the tool's `verify` both report both digests with these labels.
For reading aloud, digests are shown in groups of four characters.

**Compatibility.** Within one schema revision, the loader accepts any valid
formatting; only assemblers change. Historical packs and the bundled fixture,
which is pinned by raw digest, stay byte-for-byte as they are in history.

**Revision of v1 (D9).** The in-place revision changes names and signature
suites, so the revised loader no longer admits packs in the earlier form.
Those packs stay in history as evidence and are never rewritten. The bundled
fixture is replaced by a new fixture under the revised v1, with a new pinned
digest, in the same change as the loader.

### 7. Custody continuity rule {#continuity}

Let `P(n)` be a pack and `P(n-1)` its predecessor.

| Rule | Requirement |
| :--- | :--- |
| C1 Consent | Every key authorized by a custody rule in `P(n)` but not by the same rule in `P(n-1)` signs `P(n)` |
| C2 Continuity | The signatures of `P(n)` meet the threshold of the `federation-root` rule in `P(n-1)` |
| C3 Self-consistency (existing) | The signatures of `P(n)` meet its own `federation-root` rule; no stranger signatures (P076-041) |
| C4 Majority floor | An org root's `federation-root` threshold is at least `floor(N/2) + 1` (`electorate-majority`, P103 §8.1) |

**Genesis.** A genesis pack has no predecessor, so every key in every custody
rule is new. C1 then requires unanimity, and C2 is vacuous. The rule "the
first pack is signed by everyone, later packs by a majority" follows from C1
to C4 without a special case. A prospective Guardian who will not sign is
simply not in the first circle.

**Other cases:**

- C4 uses the majority definition from P076 §6. Charters may demand more:
  `DIA-ROOT-001` requires at least 2-of-3.
- Single-signer participant roots for local and test use are exempt from C4.
- Planned rotation under `DIA-ROOT-001` §7 satisfies C1 and C2 by
  construction: outgoing and incoming rosters co-sign the transitional pack.
- Emergency removal adds no keys. C2 asks for the old threshold without the
  removed key. When that is unreachable, the charter's extraordinary
  re-seating applies, and it breaks continuity on purpose; the continuity
  proof below records it.

**Where it is enforced, in stages:**

1. **Tooling, on `federation-root.v1`.**
   - `assemble --strict` gains `--genesis`, which requires every authorized
     key, and `--previous <pack>`, which applies C1 and C2.
   - `root-draft-from-roster` refuses an org-root threshold below C4.
   - The wizard always assembles in genesis form.
2. **Loader, on the revised v1.**
   - Each pack carries `previous-pack-digest`. It is absent only in a genesis
     pack.
   - The loader retains the accepted predecessor. On upgrade it checks the
     link and C1 and C2.
   - It refuses a pack without `previous-pack-digest` when the data-dir is
     already bound to that federation.

**Inference.** The keyless org identifier can be recomputed by anyone, so it
does not authenticate a roster: anyone may author a competing "genesis" for
the same inputs. The federation's real trust anchor is the digest of its
genesis pack. Publish that digest widely, and have every later pack link back
to it.

**Continuity proof (D12).** A pack carries one of three proof kinds for C2:

| Kind | Meets C2 by | Availability |
| :--- | :--- | :--- |
| `signatures` | The predecessor roster's threshold of signatures on the pack | Always |
| `decision-bundle` | A P103 bundle of a member decision under a rotation profile (C2′, P107 §10) | When rotation is enabled |
| `operator-acceptance` | A node-local signed fact by which the operator accepts a recorded discontinuity, bound to the old and new pack digests and the charter basis | Always; last resort, per node |

An operator acceptance binds only that node. It names the charter clause (for
`orbiplex-main`, `DIA-ROOT-001` §7) and stays in the node's fact log.

**Fresh installation (D11).** A node installed without a predecessor verifies
the chain from a genesis digest pinned out of band (an invitation link, a QR
code or the digest shipped with the distribution) to the offered pack.
Without the chain, it accepts the pack only through an explicit operator act,
records the status `continuity-unverified`, shows it until the chain is
fetched, and upgrades the status then. **Inference.** Without this check, C3
admits any self-consistent pack that claims the same `federation-id`.

**C5 (P107 §7.3).** A lasting Guardian intervention on a root field is folded
into the next pack, without bypassing the gates of its power.

### 8. Constitution anchor and document index {#documents}

Content and location are separated.

**8.1 Anchors (content, D10).** The revised root names, by role and digest,
the documents under which the root is operated:

```json
"documents": [
  {"role": "constitution", "ref": "constitution:meadow-commons",
   "version": "1.0.0", "bundle-digest": "sha256:..."},
  {"role": "root-charter", "ref": "policy:meadow-root-001",
   "version": "0.1.0", "bundle-digest": "sha256:..."}
]
```

- `root-charter` is mandatory. It replaces `policy_ref` and gains a digest.
- `constitution` is optional and appears at most once: the instrument under
  which this root's operators act, if any.
- Entries are sorted by `role`. P107 addresses them as document roles.

Each bundle covers the versions designated authoritative by the instrument.
For the DIA Constitution this includes both languages. The example has two:

```json
{
  "schema": "federation-document-bundle.v1",
  "role": "constitution",
  "ref": "constitution:meadow-commons",
  "version": "1.0.0",
  "texts": [
    {"lang": "en", "media-type": "text/markdown", "digest": "sha256:..."},
    {"lang": "pl", "media-type": "text/markdown", "digest": "sha256:..."}
  ]
}
```

`texts[]` is sorted by `lang`, and each digest covers the exact published
bytes. `bundle-digest` covers the canonical bundle.

**Consequence.** The unanimous genesis signature records each Guardian's
consent to operate the root under those exact texts, in every language. It
adopts no constitution for any community. Under the proposed community
self-government amendment, a valid root pack proves no local adoption, and
communities that share a trust domain adopt their own constitutions by their
own acts. The document index lists those texts; the root anchors at most the
one under which its own operators act. A document's competent body adopts an
amendment under the instrument's own rules, and a new pack under C1 to C4
changes which revision the root attests, citing that basis (C5). Local entry
into force follows the community's act. A root charter alone suffices for a
domain whose users have adopted no common constitution.

**8.2 Index (location).** `federation-document-index.v1` lists where to fetch
the constitution, the charters, other normative documents and public
contracts:

```json
{
  "schema": "federation-document-index.v1",
  "federation-id": "meadow-commons",
  "index-version": 3,
  "issued-at": "2027-02-01T12:00:00Z",
  "entries": [
    {
      "doc-ref": "constitution:meadow-commons",
      "role": "constitution",
      "version": "1.0.0",
      "bundle-digest": "sha256:...",
      "texts": [
        {
          "lang": "en",
          "digest": "sha256:...",
          "locators": ["https://meadow.example.org/constitution/1.0.0/en.md"]
        }
      ]
    }
  ],
  "signatures": []
}
```

- **Signing.** Signatures cover `"federation-document-index.v1\0" ||
  canonical-json(index without signatures)`. They must satisfy a new custody
  purpose, `document-index`, majority by default. P076 §6 gives a new class
  of org act its own purpose through a schema revision.
- **Ordering.** `index-version` is monotonic.
- **Consistency with the root.** Entries for anchored roles must match the
  anchors of the effective root, meaning the active pack with any active
  P107 intervention applied, or the index is refused.
- **Content authority.** Consumers fetch a locator and verify the digest. A
  URL locates a text; only the digest says which text it is.

**Why not the alternatives:**

- A URL in the root would make each mirror move a full ceremony and a restart
  of every node, and a URL alone still says nothing about content.
- A link on the federation's website binds nothing.
- A `capability-passport.v1` describes a node's service scope (P054); the
  index is an act of the org, not a node capability.

**Transport is not authority (D13).** Any channel may carry the index:

- a P025 extension lets endorsed Seed Directory nodes carry signed org acts,
  where today the directory holds only capability entries; the same entry
  type carries P107 decision bundles;
- the homepage and mirrors serve as fallback;
- Artifact Delivery or INAC from a node that may send to the receiver, and
  message attachments from contacts, deliver it like any other verified
  artifact (P103 §10.1).

The P106 updater queries Guardian interventions before every installation, so
freshness exists where it matters.

### 9. Relationship to existing components {#relations}

| Component | Relationship |
| :--- | :--- |
| P076 / S041 | Owns the root schema and loader. P105 contributes `genesis-ceremony-id`, `documents` and `previous-pack-digest` to the revision of v1 planned under P076-BRAND-001, plus the continuity checks |
| Ceremony tool | Stays the reference implementation. Gains canonical assembly, two-digest reports, `--genesis`, `--previous`, the C4 refusal, enrollment and invitation handling |
| `DIA-ROOT-001` | Its §6–7 gain the continuity rule through the charter's amendment path; the wizard implements its §4–5 identity rules |
| P102 | Profile names derive from the selector, never from the community name |
| P103 Electum | Records votes when the competent body uses it; its decision bundles serve as continuity proofs under C2′. Changes to an anchor follow §7. |
| P025 / P054 | Index and org-act transport through a P025 extension (D13); passports are not used for the index |
| P034 | Signed operator bindings are forbidden in Guardian profiles |
| P104 | Owns the Guardian suite ML-DSA-87 + SLH-DSA-SHA2-256s, `suite` fields and key derivation from the recovery seed |
| P106 | The updater queries interventions before installation; cold profiles update offline |
| P107 | Guardian powers, C2′, C5 and accession; G4 renders its powers summary |

### 10. Scenario: three Guardians found Meadow Commons {#scenario}

Dana coordinates; Alice, Bob and Carol become Key Guardians.

```mermaid
sequenceDiagram
    participant D as Dana (coordinator)
    participant A as Alice
    participant B as Bob
    participant C as Carol
    D->>A: invitation + digest (second channel)
    D->>B: invitation + digest (second channel)
    D->>C: invitation + digest (second channel)
    A->>A: G1-G2 cold profile, identity
    B->>B: G1-G2 cold profile, identity
    C->>C: G1-G2 cold profile, identity
    A->>D: enrollment (self-signed)
    B->>D: enrollment (self-signed)
    C->>D: enrollment (self-signed)
    D->>D: confirm roster, draft, manifest, digest
    D->>A: draft + manifest, payload digest by phone
    D->>B: draft + manifest, payload digest by phone
    D->>C: draft + manifest, payload digest by phone
    A->>A: G4-G5 review, sign
    B->>B: G4-G5 review, sign
    C->>C: G4-G5 review, sign
    A->>B: alice.sig.json
    A->>C: alice.sig.json
    B->>A: bob.sig.json
    B->>C: bob.sig.json
    C->>A: carol.sig.json
    C->>B: carol.sig.json
    Note over A,C: G6-G7 each assembles; all read the same pack digest
    A->>A: G8-G9 install, backup
    B->>B: G8-G9 install, backup
    C->>C: G8-G9 install, backup
```

**Refusal variant.** At G4, Carol finds a seed endpoint she does not trust and
declines. Dana voids the draft. Alice and Bob abort, which records the void
in their transcripts. The next draft either fixes the endpoint, so all three
sign again, or leaves Carol out. A two-key circle meets C4 only as 2-of-2, so
Meadow's charter decides whether that is acceptable or another Guardian must
enroll first. For `orbiplex-main`, `DIA-ROOT-001` §3 requires at least three
keys.

## Invariants

1. A genesis pack is signed by every key that any of its custody rules
   authorizes.
2. A key enters a custody rule only together with its own signature on the
   pack that adds it.
3. Every non-genesis pack carries a continuity proof: its predecessor's
   `federation-root` threshold, a member decision under C2′, or a recorded
   operator acceptance.
4. An org root's `federation-root` threshold is never below a strict majority.
5. Signatures are ordered by `key/id`; records carry no time or other
   metadata.
6. An assembled pack is canonical bytes. Its pack digest equals the file's
   `sha256` and the daemon's `pack_digest`.
7. A roster is authored and confirmed, never derived from signatures found.
8. A Guardian profile is a sibling data-dir, never nested in another profile.
   It runs no network-facing service and never publishes an operator binding.
9. Genesis mode never stores a passphrase, never retains the recovery phrase
   on the node and never places it on the clipboard.
10. For a text anchored by the root, the bundle digest identifies the attested
    bytes. Neither a digest nor a locator establishes constitutional authority.
11. A document index cannot change a root anchor; a mismatch refuses the
    index.
12. The invitation and the coordinator role confer no authority.
13. Workspace artifacts are append-only. A voided draft stays on record and is
    never signed again.
14. The wizard's state is a function of the workspace files.
15. Every Guardian signature carries both components of the Guardian suite; a
    record missing either is refused.
16. A fresh installation verifies the chain to a pinned genesis digest, or
    records an explicit operator acceptance of unverified continuity.

## Trade-offs

### Decision record {#decision-record}

Status: accepted for this draft. Date: 2026-11-28. Context: the problem
statement above and the design discussion of the same day. D1–D5 were decided
by the project owner. D6–D8 are proposed by this draft for review. D9–D20
were decided by the project owner on 2026-11-29 and resolve the former open
questions.

| ID | Decision | Options considered | Consequences |
|---|---|---|---|
| D1 | Two rounds (enrollment, then signing), one polymorphic drop target, roster authored by the coordinator | single round over a pre-existing root; coordinator-free roster built from received public records | works with org-root custody; a coordinator stays necessary but holds no authority; roster remains a governance decision |
| D2 | Profile in `~/.orbiplex-<slug>-root`, slug from `federation_id`, whitespace becomes `-`, other characters outside `[a-z0-9-]` refused | `~/.orbiplex/<name>` container; replacement of unsafe characters | follows the existing sibling rule without migrating prod; no silent collisions; selector-based names survive rebranding |
| D3 | Constitution anchored by bundle digest in the root; locators in a signed document index | URL in the root; website link only; index alone | Guardians' consent covers the exact text; URL changes stay cheap; one more artifact and custody purpose; granularity under shared trust domains was left open; resolved by D10 |
| D4 | Continuity rule C1–C4 instead of a genesis special case; loader enforcement as the target | genesis-only unanimity flag; tooling-only rule | one rule covers genesis, rotation and removal; loader needs predecessor retention and a discontinuity path |
| D5 | Canonical byte form for assembled packs | pretty JSON reproduced byte-for-byte across implementations; comparing payload digests only | independent assemblers agree; files are compact and less readable; tool output changes |
| D6 | Mesh exchange of detached signatures; order by `key_public` | relay chain; order by signing time | no single broken link; no unauthenticated time in signed artifacts; ordering key now `key/id` (D17) |
| D7 | Genesis host as a separate offline composition root | daemon start-up exception; keys handled by the UI process | no exception paths in the daemon; keys stay out of the UI; one more composition to maintain |
| D8 | *Key Guardian* for the human role, *custodian* kept in schemas and tooling | rename everywhere; keep *custodian* everywhere | matches the proposed `DIA-ROOT-001` §2 revision without a schema change; two terms need a glossary entry |
| D9 | Revise `federation-root.v1` in place; it freezes with the first production pack | a v2 next to v1 | one format and no dual reader; development builds see "invalid v1" instead of "unknown version" |
| D10 | Typed document anchors: `root-charter` mandatory with a digest, `constitution` optional and single; community constitutions in the index | constitution anchor only; index only | closes former questions 6 and 11; one bundle schema for every role |
| D11 | A fresh installation verifies the chain to a pinned genesis digest; unverified continuity only by a recorded operator act | accept with a status; always require the chain | impostor roots fail; packs must be distributed as a chain |
| D12 | Continuity proof with three kinds: signatures, member decision bundle, operator acceptance | operator act only; break declared in the pack; new genesis | one mechanism; C2′ arrives without a schema change; a minority cannot re-seat itself |
| D13 | Index and org-act transport: P025 extension, homepage and mirror fallback, AD, INAC and contact attachments; updater queries before installation | own capability; homepage only; release repository | brakes reach nodes through channels independent of what they brake |
| D14 | Coordinator work in the CLI with powers presets; the wizard renders and explains every setting | coordinator mode now; partial mode | Guardians understand what they sign; non-technical founders wait for coordinator mode |
| D15 | `federation-id` constrained to slug form | free form with refusal; separate slug field | slug equals selector; marker stays for defence in depth |
| D16 | Hardware keys allowed now; later the federation may require a backend | require; prefer | no conflict with seed recovery today; composite PQ keys have little hardware support |
| D17 | Guardian suite ML-DSA-87 + SLH-DSA-SHA2-256s for root packs and every Guardian-key signature, both verified | Ed25519 now and composite later; SLH-DSA co-signature only | hash-based hedge from genesis; about 34 KB per signature |
| D18 | No word encoding of digests; typed confirmation of sixteen characters | BIP39 words; PGP word list | no habit of reading BIP39 words aloud; 96 bits against prefix grinding instead of 48 |
| D19 | Seat IAL declared by the circle (P107 §11) | none; fixed IAL4 | assurance without disclosing civil identities |
| D20 | Hyphen-case names for the revised root and new ceremony artifacts | snake_case as in the tool | one naming rule; tool and fixtures change together |

### Further trade-offs

- **Unsigned invitation.** Keeps the coordinator powerless, at the cost of a
  second-channel digest check. Signing it would add accountability but would
  also suggest authority.
- **Enrollment proof.** Detects key mix-ups a round early, at the cost of one
  more artifact and signing domain.
- **Typed digest confirmation.** Slower than a checkbox, but it prevents
  reflexive approval of the one value that matters.
- **Canonical bytes.** Easy to compare, harder to read; the wizard and
  `verify` render a readable view.
- **Cold profile.** Safer and less correlatable, but every later Guardian act
  needs that profile and machine to be reachable.

## Failure Modes and Mitigations

| Failure | Effect | Mitigation |
| :--- | :--- | :--- |
| Coordinator substitutes a key in the roster | A stranger gains custody | Enrollment proofs; manifest roster equals draft roster; each Guardian checks their own key; names and fingerprints compared on the call |
| Tampered invitation or draft | Guardians found different federations | Invitation and payload digests through a second channel; typed digest confirmation |
| Two assemblers format differently | Nodes refuse each other's file for the same `pack_version` | Canonical byte form; pack digest compared at G7 |
| A Guardian declines mid-ceremony | Unanimity unreachable | Abort voids the draft; new draft with or without that person; signatures never reused |
| Guardian profile nested in the prod data-dir | Cold keys swept into ordinary backups and tooling | Sibling-only rule; refusal of nested paths |
| Profile accidentally networked | Guardian key correlated with a node | No launcher service, no peers, no operator binding publication |
| Recovery phrase leaks via clipboard or photo | Full key compromise | No copy control; printed copies only; guidance at G2 and G9 |
| Lost passphrase or phrase | Guardian seat unusable | Two verified media plus two printed copies; emergency removal under `DIA-ROOT-001` §7 |
| Backup media silently corrupt | Recovery fails when needed | Digest manifest verified from each medium at G9; periodic re-verification guidance |
| Native drop handler swallows files | Drop target appears broken | Disable it in the genesis window; **Open** always works |
| Competing "genesis" with the same org id | Confusion over which roster is real | Genesis pack digest published as the anchor; later packs link to it |
| Fresh node offered an impostor root | Node joins the wrong federation | Chain verification to a pinned genesis digest; explicit operator act and visible status otherwise (D11) |
| Payload digest prefix ground by an attacker | Tampered draft passes the typed check | Sixteen typed characters (96 bits) instead of eight (48 bits) (D18) |
| One component of a composite signature stripped or swapped | Weaker or mixed signature accepted | Both components mandatory; suite bound in the context string; `key/id` covers both public keys |
| Constitution URL rots or changes content | Readers fetch the wrong text | Digest check against the root anchor; index update by majority |
| Stale index after rotation | Index signed by a departed roster | Signers resolved through the active root's `document-index` rule |
| One person controls several Guardian keys | Threshold capture | Charter rule in `DIA-ROOT-001` §4; not detectable by the wizard; procedural review |

## Open Questions

Resolved on 2026-11-29 (former numbering): 1 by D11, 2 by D12, 3 by D13, 4 by
D14, 5 by D19, 6 and 11 by D10, 7 by D15, 8 by D16, 9 by D17, 10 by D18.

1. **Hardware attestation.** Which device-attestation format should
   `key/backend` accept once a hardware backend exists, and when may a
   federation require one (D16)?
2. **Participant identifiers — resolved on 2026-11-29.** Guardian
   participant identities, like all new identities, are digests of immutable
   key descriptors (P104 §7.6).
3. **Genesis pin distribution.** Which forms carry the pinned genesis digest
   to a fresh installation: invitation links, QR codes, the distribution's
   bundled pin, or all of them?

## Next Actions

1. Freeze the ceremony artifacts and the canonical pack byte form, with golden
   vectors shared by the Python tool and the L1 core.
2. Extend the Python tool first (canonical assembly, two digests, `--genesis`,
   `--previous`, C4), so that the CLI ceremony gains the guarantees before any
   UI exists.
3. Build `federation-genesis-core` and the genesis host, then the wizard.
4. Contribute the root fields to the revision of v1 under P076-BRAND-001,
   together with the P106 and P107 fields, then implement loader continuity
   and the fresh-installation chain check.
5. Propose the continuity rule as a `DIA-ROOT-001` amendment through its §10.
6. Freeze the document index and its custody purpose after the anchor exists.

## Implementation Tracker

All rows are planned. Documentary adoption is not runtime completion.

| ID | Task | Status | Depends on | Acceptance / owners |
|---|---|---|---|---|
| P105-001 | Freeze genesis ceremony artifacts | todo | P076-040 | Schemas for `federation-genesis-invitation.v1`, `federation-guardian-enrollment.v1`, manifest additions (`genesis-ceremony-id`, `invitation-digest`, filled `custodians[]`) and the transcript; composite enrollment proof; enrollment signing domain; drop-dispatch table as data; golden vectors |
| P105-002 | Profile slug and workspace contract | todo | — | Slug derivation with vectors (whitespace, refused characters, length, reserved names, non-injective cases); marker-based resume; refusal of nested and foreign directories; workspace layout |
| P105-003 | Canonical assembled-pack bytes in the tool | todo | — | `assemble` writes canonical bytes; `verify` reports payload and pack digests under those names; cross-implementation byte-equality vectors; historical packs and the bundled fixture untouched |
| P105-004 | Continuity rule in tooling | todo | P105-003 | `--genesis` (all authorized keys), `--previous` (C1, C2), C4 refusal in `root-draft-from-roster` for org roots; tests for genesis, refusal, planned rotation, emergency removal and unreachable thresholds |
| P105-005 | Root fields in the revised v1 | todo | P076-BRAND-001 | `genesis-ceremony-id`, typed `documents`, `previous-pack-digest` and the slug-form `federation-id`; hyphen-case names; signed coverage; the freeze rule recorded with the schema (D9) |
| P105-006 | Loader continuity enforcement | todo | P105-005 | Predecessor retention, link check, C1 and C2 on upgrade, refusal of a link-less pack on a bound data-dir; continuity proofs of kind `signatures` and `operator-acceptance` (D12), `decision-bundle` with P107-009; fresh-installation chain check to a pinned genesis digest and the `continuity-unverified` status (D11) |
| P105-007 | `federation-genesis-core` and genesis host | todo | P105-001; P105-002; P105-003 | Pure core with shared vectors; offline host with identity, signing, workspace and installation owners only; root admission shared with the loader; no network, launcher service or operator-binding publication |
| P105-008 | Genesis wizard UI | todo | P105-007 | `orbiplex-node-control.py genesis`; Node UI genesis routes; Node Desktop genesis window with file drop verified; screens G0–G9; resumption; abort; EN/PL texts; keyboard and screen-reader access; G5 typed check of sixteen characters; G4 rendering and explanation of the P107 powers summary |
| P105-009 | Backup verification | todo | P105-007 | Profile digest manifest; verification from each medium; recovery-phrase word check; guidance on passphrase separation and printed copies; self-revocation signed at G9 and verified from each medium (P107 D30) |
| P105-010 | Document bundles and document index | todo | P105-005; P076 purpose revision | `federation-document-bundle.v1`, `federation-document-index.v1`, `document-index` custody purpose, verifier with anchor consistency for every anchored role and locator digest checks. Exercise a root with its technical charter alone and two communities sharing a root: neither verification nor a changed anchor creates or updates a local adoption |
| P105-011 | Index and org-act transport | todo | P105-010; P025 | P025 entry type for signed org acts (index, P107 bundles); homepage and mirror fallback; delivery through AD, INAC and contact attachments; verification independent of the channel (D13) |
| P105-012 | Coordinator mode | deferred | P105-008; D14 | Invitation authoring, enrollment intake, explicit roster confirmation, draft and manifest generation |
| P105-014 | Guardian composite suite | todo | P104-012 | Composite key generation and seed derivation in the genesis host and the Python tool; composite detached signatures with both components verified; `key/id` ordering; size and signing-time measurements |
| P105-015 | Coordinator presets for Guardian powers | todo | P107-002 | `--powers technical|intervention|<file>` in `root-draft-from-roster`; refusal below P107 class minima; vectors |
| P105-013 | Documentation and charter alignment | todo | P105-004 | Ceremony HOWTO (EN/PL) gains the genesis path, mesh exchange and C1–C4; `DIA-ROOT-001` amendment proposal for §6–7; glossary entry for *Key Guardian* versus *custodian* |
