# Proposal 105: Swarm Genesis Founding Ceremony

Status: **Proposed (Draft)**. Date: **2026-11-28**. Revised: **2026-11-29**
(open questions resolved; Guardian powers moved to P107).
**2026-12-16.** Added the [P105-005 design candidate](105-swarm-genesis-founding-ceremony/root-pack-baseline.md)
and signed review examples. Candidate 2 separates the common shape
from [service evidence](076-federation-identity-and-network-selector.md#service-evidence-cutover).
The active root format has not changed.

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
2. Every incoming holder signs the exact draft. A new root seat requires a
   root authorization. New non-root assignments require a separate consent
   using the holder's own suite. Only root authorizations count toward the
   predecessor and current root quorums on the signature path. A fresh
   installation verifies the chain back to a pinned genesis digest.
3. Root v1, revised before its first production pack, anchors by digest the
   documents under which the root is operated (always the root charter, a
   constitution where one applies) and links each pack to its predecessor.
4. A separately signed document index carries the documents' mutable
   locators, together with those of other normative documents and public
   contracts. An [optional profile](#dns-independent-documents) lets a
   node retrieve the same texts through Agora or Artifact Delivery
   without public DNS.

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
   roster from signatures found on disk. Today the daemon accepts pack signers
   only from participant roots and orgs' `federation-root` rules (P076-041).
   A Guardian's key therefore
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
- the document index and verification of retrieved texts (§8).

**It does not own:**

- the root schema and loader (P076 / S041) or display fields (P076-BRAND-001);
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

**Profile name and selector (D15).** Use the exact `federation-id` as
the slug. Require 1–64 ASCII bytes matching `[a-z0-9]+(?:-[a-z0-9]+)*`
in full, excluding `prod` and `dev`. Reject `a--b`, `a-b-`, `prod-`,
whitespace, case changes and path separators before opening a profile.
Apply this check to invitations, enrollments and packs. Never normalize
an existing selector. A P102 presentation rename leaves the keys in place.

The profile name is `<slug>-root`. Its directory `~/.orbiplex-<slug>-root`
is a sibling of other profiles. Resume an existing directory only when
the marker matches both the exact `federation-id` and `genesis-ceremony-id`.
Refuse nested directories and missing or foreign markers.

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
│   ├── signatures/<draft-digest>/<key-cid>.sig.json       ← root authorization
│   ├── signatures/<draft-digest>/<key-cid>.consent.json   ← C1 for non-root assignments
│   ├── out/federation-root.v1.json           ← canonical assembled pack
│   └── transcript.jsonl                      ← append-only local events
└── federation-root.v1.json                   ← installed pack
```

`genesis-ceremony-id` names a directory, so the invitation must use the form
`^[a-z0-9][a-z0-9-]{0,63}$`. The proof directory uses the base64url part of the
frozen payload digest. File names use the CID part of the signer's
`key/id` (the `u…` text after `orbiplex:key:`), because colons are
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

**Canonical bytes in the revised ceremony.** Use
`orbiplex-canonical-json-jcs-v1` (`JcsV1`, P104 §4) on the
[bounded input domain](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#input).
All names and string values are ASCII except the revised root's
presentation name and localized taglines and descriptions. Admit JSON
objects, arrays, strings, booleans, null and integers. For D9, limit integer
fields to the interoperable range `−(2^53−1)..2^53−1` or a narrower range
from the field schema. D9 adds this upper bound to the revised pack version.
The deployed `pack_version` has a schema minimum of zero and a Rust `u64`
reader. Refuse floating-point tokens and reject duplicate names before a
map can discard them. Apply these checks at raw input.
The integer token `-0` canonicalizes to `0`. Decimal and exponent
spellings are refused, including when the numerical value is an integer.
The family projection determines which members enter JCS. The key descriptor and its CID follow the separate P104 §7.6 projection.

The daemon's `capability::canonical_json_string` delegates to `JcsV1`.
The existing Python ceremony function sorts keys, writes compact JSON and
rejects non-ASCII strings and floats. Its `ensure_ascii=True` escapes
ASCII DEL (U+007F) as six bytes where JCS emits the literal byte `7f`.
After path-aware validation the revised Python writer can use
`ensure_ascii=False` and UTF-8 to preserve DEL and the admitted
presentation text. P105-003 checks the result in
both readers. Keep historical fixtures with their recorded bytes and digest
pins (§6). [JCS primitive serialization](https://www.rfc-editor.org/rfc/rfc8785#section-3.2.2).

Field names follow the hyphen-case rule of the revised root (D20). Every signature or proof names its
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
and is embedded in each enrollment. The optional `presentation-name`
is an ASCII hint. Omit it if unsuitable. Review the actual signed UTF-8
name at G4. Once P076-040 lands, the wizard derives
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
            "key/id": "orbiplex:key:uAVUTQ...",
            "mldsa87": "...", "slhdsa-sha2-256s": "..."}
}
```

`key/descriptor` carries the Guardian key's immutable descriptor as a JSON
value, and `key/id` is the CID of its canonical block (P104 §7.6). The
public key is the suite's single raw encoding, 2,656 bytes for the Guardian
suite. The wizard parses the descriptor strictly, rebuilds the canonical
block, checks that its CID equals
`key/id`, and renders the suite and keys for review. `proof` is an embedded
proof under the composite byte contract of P104 §7.2: both components of the
Guardian key sign the §3 ASCII-profile JCS bytes of the record without `proof`, with domain
`federation-guardian-enrollment.v1` and the Guardian descriptor CID in
the P104 context. `proof.key/id` must equal the record's `key/id`.
A valid proof shows control of the key in that enrollment. A different
person can submit an equally self-consistent enrollment under the same
display name. At roster confirmation the coordinator checks the key
fingerprint with the intended Guardian through the G3 second channel.
The accepted root then records the seat's authority. `participant-id` and
`key/backend` are claims of the signer; a hardware backend may later add
a device attestation (D16).

**3.3 Manifest.** The existing `federation-root-ceremony-manifest.v1` gains
`genesis-ceremony-id` (as P076-040 already requires) and `invitation-digest`.
It also fills its `custodians[]` list, written empty today, with one entry per
roster key: `key/id`, `display-name` and `enrollment-digest`. The wizard
requires the manifest's roster keys to equal, as a set, the authorized keys of
the draft's `federation-root` rule. The ceremony derives the separate list
of C1 consents from the draft's custody rules under [§7](#custody-consent).
Display names help people recognize each other and carry no authority.

**3.4 Draft, signatures and pack.**

- The unsigned draft is authored from the confirmed roster
  (`root-draft-from-roster --confirm-roster` or its L1 equivalent).
- The draft's custody rules carry the full descriptors for their keys
  (P104 §7.6). The linked predecessor supplies the old roster and any
  outgoing signer's descriptor.
- The CLI produces two kinds of detached evidence for the single
  `signatures` array. Root authorization uses the bare P104 §7.2 record
  in domain `federation-root.v1`. Consent for new non-root assignments
  uses the closed `{schema, proof}` record in [§7](#custody-consent).
  Both sign the frozen canonical draft bytes with the top-level
  `signatures` member removed. Each operation supplies its own domain.
- The assembled pack takes the canonical byte form defined in
  [§6](#assembly).
- Before freezing the supported roster and pack size, P105-014 measures the
  complete canonical pack. Count the bare root record and the wrapped C1
  proof separately when one Guardian supplies both. Count each descriptor
  where a rule actually carries it, even if another rule carries the same
  CID. The pack also includes separators, wrappers and its signed root
  fields. P104-019 uses these same bytes for startup and backup restore.
  [P104 root-pack byte budget](104-post-quantum-cryptographic-migration.md#root-pack-byte-budget)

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
| Exact key set `{suite, key/id, mldsa87, slhdsa-sha2-256s}`, D17 suite | Root authorization | Signed, Collecting |
| Exact key set `{schema, proof}`, `schema = federation-root-custody-consent.v1` | C1 consent for non-root assignments | Signed, Collecting |
| `schema = federation-root.v1`, non-empty `signatures` | Assembled pack (cross-check only) | Compare |

Dispatch selects the expected domain and verifier. An invalid record fails
in that branch. A file outside the table, or one that arrives out of state,
is refused with its reason.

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
    Review --> Signed: approve each assigned act
    Signed --> Collecting: own evidence saved
    Collecting --> Compare: root authorizations and required C1 consents verified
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
| G4 Review | Federation parameters and federation-specific component fields in a fixed-height scrollable panel, raw canonical JSON on demand, and the payload digest | Federation id, ceremony id and invitation digest match; own key in roster; manifest roster equals draft roster; org id recomputes; genesis form (§7); [P105-019 prospective policy review](#nymosium-review) |
| G5 Sign | Unlock the key and approve root authorization. If the same Guardian takes new non-root assignments, show a second approval listing all those orgs and purposes. Export the file for each approved act. | Guardian types the first sixteen characters (96 bits) of the payload digest received through a second channel (D18). Both operations bind that draft. Return to G4 on any change to the reviewed policy material. |
| G6 Collect | Checklists for root authorizations and C1 consents, with signer fingerprints and a ⊖ control to remove a mistaken entry | At Genesis require every designated Guardian's authorization and one wrapped consent per CID with any other new custody assignment, including an endorsement-only seat. Enable **Continue** when both checklists pass [§7](#custody-consent). |
| G7 Compare | Pack digest, large and grouped, with the payload digest below | Guardian confirms that every Guardian read the same pack digest |
| G8 Install | Target path | Root admission by the shared L1 core, then an atomic write |
| G9 Backup | Checklist and verification; a self-revocation of the Guardian key is signed and stored with the backup (P107 §13) | Two media verified by digest; recovery phrase printed twice; passphrase kept apart; self-revocation verifies against the key |

The passphrase and phrase steps at G2, G5 and G9 describe the software
backend. A supported hardware backend uses its own provisioning, unlock
and recovery procedures. G9 records the recovery capability and confirms
the key identifier after restoration if the backend supports recovery.

**Review panel.** The structured summary comes first:

- `federation-id`, pack version and `issued-at`;
- the org identifier and whether it recomputes;
- every custody rule: purpose, mode, threshold and roster, with display names;
- the family/version scope of the [schema endorsement mandate](#artifact-schema-mandate-acceptance),
  or its absence, using the same review data as the ceremony CLI;
- the [Nymosium profile](#nymosium-review) or its permitted absence,
  including the four pins, effective interval and control boundaries,
- the attestation roster and [service mandates](076-federation-identity-and-network-selector/service-evidence-baseline.md#mandates)
  in the combined profile. For each capability show the subjects,
  endorsement and withdrawal signing rules, any [org decision](076-federation-identity-and-network-selector/organization-service-decisions.md#rules)
  and its roster pin, size, profile, quorum, threshold and deadline.
  Show the Electum instance, witnesses, required count, clock and grace.
  Warn that full voting evidence discloses membership and ballots.
  Show which other attestors can act independently. Resolve the
  [P107 powers](107-guardian-powers.md#service-powers) for approval
  and suspension. Show the voting method, participation quorum,
  adoption threshold, provisional powers, overrides, disabled actions,
  community gates and the rules after warm-up. Include ratcheted
  settings in the Ulysses pact review. Display any active brake,
  proof digest and withdrawal separately from route identity.
  Genesis can appoint subjects and publish community routes. The
  first inline endorsement requires a successor referencing Genesis;
- the [successor signing policy](076-federation-identity-and-network-selector.md#guardian-root-signing-policy):
  its reference, resolved circle, ordinary quorum and, if present, the founding
  quorum, exclusive cutoff, designated time-witness fingerprint and permitted
  clock error. Show all Genesis signatures as required even when the first
  successor may use the founding quorum;
- bootstrap peers and Seed Directory entries. For
  [P076-046](076-federation-identity-and-network-selector.md#distributed-bootstrap)
  show one expected node, trust tier and weight per directory, its
  ordered HTTPS routes and each pin. Explain the single vote. Show WSS
  separately. Review offline without resolving or contacting any peer.
  Only in a later [P076-047 version](076-federation-identity-and-network-selector.md#distributed-bootstrap-methods)
  show discovery order, network names, native IDs and initial contacts.
  Distinguish an absent list from OpenDHT alone. Explain that an entire
  signed URL set is visible wherever published. Do not join or publish
  during review. The [P110 trial](110-dns-independent-federation-bootstrap.md#directory-failover)
  runs separately from Genesis;
- the document anchors: the root charter and, where present, the constitution;
- the declared namespace and every fully qualified key with its complete JSON
  value under [P076-043](076-federation-identity-and-network-selector.md#federation-component-extensions),
  or "No federation-specific fields" when the block is absent;
- the Guardian powers (P107): each power in plain words with its `min-yes`,
  class, community gate, provisional lifetime and cooldown, followed by the
  ratchet flag, rotation and selection settings and assurance fields. Each
  setting has an explanation on demand. When the ratchet is enabled, group
  its settings as described in the [Ulysses pact review](#ulysses-pact-review).

The host derives the extension view and payload digest from the same admitted,
frozen draft. In G4, render values as literal JSON text within the panel so a
Guardian can inspect strings, objects and arrays offline, including fields for
components absent from that host. Reuse the raw canonical JSON view for the
whole draft. If the draft changes between G4 and G5, the host requires review
of the replacement and a fresh digest confirmation before signing it.

Long rosters and peer lists scroll inside the panel; the page does not grow.

**Coordinator (D14).** In the first stage, coordinator work stays in the CLI.
`root-draft-from-roster` gains presets for the powers map
(`--powers technical|intervention|<file>`) and refuses a map below the P107
class minima. The wizard serves Guardians: it renders and explains every
setting of the draft they are asked to sign.

**Exchange topology.** Each Guardian sends their detached records to the
other assemblers. A non-Guardian appointee uses the offline ceremony CLI
with their own key to review the draft digest and the complete list of their
new org and purpose assignments, approve them, and export one consent file.
The coordinator may relay copies. Every signer can work from the frozen
draft without waiting for another signature (P076 §6).

**Abort.** If a Guardian declines, or the roster changes for any other reason,
the draft is voided. The coordinator authors a new draft, the digest changes,
and each signer approves the replacement draft in their assigned role.

**Host and UI boundary.** The UI never parses keys or computes digests on its
own; it renders what the host returns. Dropped files go to genesis-host routes
as ordinary form uploads, and **Open** is a plain file input. This works the
same in a browser and in the desktop window.

**Assumption.** Under Tauri v2, the genesis window must disable the native
file-drop handler (`dragDropEnabled: false`) so the web view receives
standard drop events. This needs checking against the pinned Tauri version.

#### Ulysses pact in the signing review {#ulysses-pact-review}

When the frozen draft has `guardian/powers-ratchet?: true`, G4 groups the
flag and all settings governed by the [P107 ratchet](107-guardian-powers.md#accession)
in one section of the existing powers summary. This includes any founding
warm-up for those powers. Show the following heading and explanation above
the actual values, before the Guardian proceeds to signing:

**Ulysses pact**

With this pack, the Guardians promise federation members a lasting limit
on their powers. This circle and its successors can keep or narrow those
powers, for example by requiring more votes for a decision. Once the pack
is accepted, future packs cannot switch this rule off.

**Pakt Odyseusza**

Przyjmując ten pakiet, strażnicy zobowiązują się wobec członków federacji,
że nie rozszerzą pokazanych tu uprawnień. Obecny krąg i jego następcy
mogą je zachować lub zawęzić, choćby wymagając większej liczby głosów do
podjęcia decyzji. Po przyjęciu pakietu tej reguły nie można już wyłączyć.

**P105-008 acceptance.** Review drafts with the flag set to `true`, set to
`false` and omitted in both UI languages. For `true`, verify that G4 shows
the localized heading, explanation and covered values together, once, and
that those values match the draft presented for signature at G5. For
`false` or omission, the ordinary powers summary remains available and the
pact section is absent.

### 5. Guardian identity in genesis mode {#identity}

The genesis host provisions the dedicated Guardian signing key through the
identity and signing owners. The software path uses a newly generated
24-word BIP39 phrase and the Guardian derivation purposes of P104 §7.3.
The backend persists the derived signing material in an explicitly
versioned encrypted format. Reuse P031's unlocking and wrapping boundary:
its existing `participant-key-envelope.v1` plaintext holds a single
32-byte Ed25519 secret. P105-014 owns the following distinct software
profile and the hardware key reference. Both backends use the same composite
public descriptor contract at the Genesis boundary.

It differs from the normal **Create Participant** flow:

- no copy-to-clipboard for the recovery phrase;
- if the normal flow can retain the recovery seed on the node, genesis mode
  never does;
- confirmation by re-entering chosen words, not by a button;
- no node identity, no advertisement and no network activity.

The same profile later serves every Guardian act — rotation, endorsement,
recovery and P107 interventions — through the CLI today and through future
wizard modes.

**Suite and key source (D17, P104 R5).** The Guardian key is a composite
ML-DSA-87 and SLH-DSA-SHA2-256s pair. R5 sets a 256-bit entropy minimum
for new software Guardian keys. Genesis encodes 256 bits from the system
random source as a 24-word BIP39 phrase. Both components derive under
separate purposes, so the phrase restores the same descriptor. Genesis
refuses a 12-word phrase for this role. A hardware-generated key uses the
backend's documented recovery procedure (D16, P104 §7.3). One Guardian
signature carries about 34 KB.

#### Software custody and the local signer boundary {#software-custody}

The offline signer backend owns a private profile file
`guardian-signing-profile.v1.json`. Write the complete profile as one
restricted local record. It contains `schema: guardian-signing-profile.v1`,
a P031 `operational-secret-root.v1` value in `operational-root`, and a
`guardian-key-envelope.v1` value in `signing-key`. The random 32-byte
operational root uses P031's passphrase and recovery slots. This profile
stores the standard passphrase slot first, then the recovery slot. It
refuses changed Argon2id work factors before unlocking. The root's
`key/ref` is `guardian-operational-secret-root:v1`. Its historical
`participant/ref` field binds the local profile reference
`participant:<did:obx of the Guardian descriptor>`. The binding authorizes
local custody under the profile and confers no federation role by itself.
The hardware form names its provider and key reference and owns its
authentication and recovery through that provider.

The software key envelope has these fields:

| Field | Encoding |
| --- | --- |
| `schema` | `guardian-key-envelope.v1` |
| `wrap-purpose` | `guardian-signing-key-wrap:v1` |
| `suite` | `mldsa87+slhdsa-sha2-256s@v1` |
| `key/id` | Canonical P104 `orbiplex:key:` of the Guardian descriptor |
| `kdf` | `operational-secret-root-hkdf-sha256` |
| `salt` | Fresh 16 bytes as unpadded base64url |
| `aead` | `aes-256-gcm` |
| `nonce` | Fresh 12 bytes as unpadded base64url |
| `ciphertext` | Unpadded base64url of 128 encrypted bytes followed by the 16-byte tag |

The wrap key is HKDF-SHA256 of the operational root with the supplied salt,
and 32 bytes of output. Its `info` is
`ASCII("orbiplex/v1/guardian-key-envelope/wrap") || 0x00 || cid_bytes`.
AAD is the ASCII JCS array `[schema, wrap-purpose, suite, key/id]`.
The seed plaintext is ML-DSA-87 (32 bytes), followed by the one 96-byte
SLH-DSA-SHA2-256s expansion in P104 order. Refuse mismatched metadata or
unsupported field shapes before use. After opening, derive the public
components and require the reconstructed descriptor CID to equal the stored
and caller-expected CID. Keep the phrase and clear seeds out of persisted
records and out of signer output. A fresh local recovery provisions a new
operational root and reproduces the same public descriptor from the phrase.

The local `guardian-sign-request.v1` carries `schema`, `operation`,
`profile/ref`, the expected `key/id`, `domain` and `message` (unpadded
base64url of exact `M`). The offline composition supplies the local profile
reference and selects one of the operation rows. The passphrase reaches
the helper on a separate local input channel. The helper checks every
selector, parses the message with the bounded §3 reader for its family and
reconstructs the selected family's signature preimage. It opens the profile
only when those canonical bytes equal the supplied message.

| Operation | Required domain |
| --- | --- |
| `guardian-enrollment` | `federation-guardian-enrollment.v1` |
| `root-authorization` | `federation-root.v1` |
| `guardian-custody-consent` | `federation-root-custody-consent.v1` |

A successful request returns one bare public P104 §7.2 record. The family
caller owns the preimage, enrollment checks, C1 wrapping and quorum
evaluation. A custody refusal yields no signature record. This profile
defines the offline trial contract. Pack capacity, hardware qualification
and the full Genesis host have their own acceptance rows.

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

**Order (P104 R2).** Assemble the two closed record shapes in [§7](#custody-consent)
in this order: root authorizations first, then C1 consents. Within each
class, sort the signer's full `key/id` text by its ASCII bytes. Refuse a second
record of the same class and key, even when its signature bytes differ.
The same key may occur once in each class when it has both duties.
`issued-at` dates the pack. Receipt times belong in the transcript.

**Bytes.** The assembled pack is exactly the §3 UTF-8 JCS
serialization of the whole pack, with `signatures[]` in the order above
and no trailing newline. Apply the same serializer to the unsigned
projection in §7 to obtain the signed payload.

Holders exchange their detached records. Every assembler using the same
records writes identical bytes, including when the signature algorithm
uses randomness. The loader checks array order and class/key uniqueness
before counting signatures.

**Two digests, two names.** Both use the `sha256:` base64url form:

| Name | Covers | Equals |
| :--- | :--- | :--- |
| Payload digest | Canonical pack without `signatures[]` | The digest frozen before signing |
| Pack digest | The installed file's bytes | `sha256` of the file and the daemon's `pack_digest` |

The wizard and the tool's `verify` both report both digests with these labels.
For reading aloud, digests are shown in groups of four characters.

**Compatibility.** The loader accepts insignificant JSON layout differences
within the ceremony profile. Array order is part of the revised format.
The raw file digest still identifies the exact bytes that were installed.
Historical packs and their pins remain available as originally recorded.

**Revision of v1 (D9).** The in-place revision changes names and signature
suites, so the revised loader no longer admits packs in the earlier form.
Those packs stay in history as evidence and are never rewritten. The bundled
fixture is replaced by a new fixture under the revised v1, with a new pinned
digest, in the same change as the loader.

#### Custody purposes in the revised root {#custody-purpose-revision}

P076 owns the signed root format and its loader. P105-005 revises the common
org rule collection and adds `document-index` and `agora-authority`.
[P076-045](076-federation-identity-and-network-selector.md#artifact-definition-mandate),
P106-002 and P107-001 extend that same schema. Before D9 apply the
[P105-016 selection rules](105-swarm-genesis-founding-ceremony/root-pack-integration.md#resolution)
to the combined format. The last column names the verifier of the act.

| Purpose | Root revision or existing contract | Act and verification owner |
| :--- | :--- | :--- |
| `federation-root` | Current P076-012/041; P076-044 and P105-005 revise pack signing | P076-012 verifies root packs and P076-016 verifies historical v1 org endorsements. P076-050 uses the endorsing org's own ordinary rule and P076-049 mandate for v2. P105-004 and P105-006 add pack continuity. |
| `capability-issuance`, `capability-revocation` | Existing P076-033, P105-005 regression | Messaging grants and withdrawals. P076-033 owns the paired rules, threshold issuance and single-authorized-key revocation. |
| `document-index` | P105-005 | P105-010 verifies the signed document index under the effective rule (§8.2). |
| `agora-authority` | P105-005 | P104-024 binds the decision to its rule and record. P076-042 enforces it on both Agora admission paths. |
| `artifact-schema-endorsement` (proposed) | [P076-045](076-federation-identity-and-network-selector.md#artifact-definition-mandate) | P076-045 verifies the mandate for federation issuance or endorsement of an exact field definition. [P105-017](#artifact-schema-mandate-acceptance) verifies its presentation in the ceremony. |
| `software-release` | P106-002 | P106-003, P106-004 and P106-014 bind TUF root metadata to the release roster, threshold and suite. |
| `conformance-policy` | P106-002 | P106-001, P106-005 and P106-011 verify regular policy and ratification under charter procedure. |
| `conformance-emergency` | P106-002 | P106-011 verifies temporary floors. P106-004 checks authorization to shorten a release delay. |
| `rebuilders` | P106-002, conditional on `rebuilders-custody?` | P106-007 and P106-004 verify appointment and attestations under the selected mode. |
| `electorate` | P107-001 | P107-008 verifies P103-001 snapshots for community gates on Guardian acts, circle rotation and selection. |
| `service-identity` | P107-001 | P107-012 verifies scoped technical service credentials. Issuance is deferred. |

The current [root schema](../../schemas/federation-root.v1.schema.json)
admits the first three names. Revised rules are unique by purpose within
the org's referenced policy. A verifier resolves the rule for the act and
counts distinct eligible keys against that rule's threshold and suite.
Where the act names an org, resolve its own rule. Where the federation
selects a single roster by purpose, reject competing policies even with
identical keys. The owning proposals specify the feature requirements
and fields. See [P106 §3](106-federation-software-sovereignty.md#authority)
and [P107 §§10–12](107-guardian-powers.md#rotation).

P103-002 tracks the open authority for inter-federation electorate snapshots.
P107-013 tracks recognition of a federation-run human identity attestation
provider. Either decision that introduces a new purpose needs its own schema
task and verifier before the new authority can be exercised.

#### Agora custody in the revised root {#agora-custody-rule}

P105-005 adds the signed representation of the optional `agora-authority`
purpose before the D9 freeze. P076-042 owns its meaning at admission.
The current root schema allows one or three rules per org policy.
Today `agora-authority` exists in the separate
[Agora policy schema](../../schemas/org-custody-policy.v1.schema.json).

In the revised pack, the custody policy referenced by an org attestation
root may contain one `agora-authority` rule. It requires `namespaces`
(1–64 topic patterns of 1–256 characters) and admits an optional positive
integer `max-delegation-ttl-seconds`. The latter maps to the local Agora
field `max_delegation_ttl_seconds`, measured from record authoring to
delegation expiry. Only this rule admits these fields. Reuse Agora's
topic-pattern matching semantics. The rule carries its own authorized
roster, `custody/suite` and mode. In `any-authorized` mode one eligible
key suffices. In `threshold` mode the
declared threshold must be reachable by distinct eligible keys. The pack
signature covers the complete rule, and roster changes follow §7. A new
Agora custodian supplies C1 consent. Only bare root authorizations count
toward the pack quorums, under the predecessor's `federation-root` rule for
signature-based C2 and the C3 rule below for candidate acceptance. Agora decisions count
distinct eligible signers under the separate `agora-authority` rule.
An org without the Agora rule has no root-granted Agora authority.

Validate rule membership by purpose. Exactly one `federation-root` rule
remains mandatory. Issuance and revocation occur together. Agora can occur
independently of that pair and of the P106 purposes. Carry fixtures through
the canonical schema, its Node `protocol/contracts` mirror and Schema Gate.
Update the matching purpose checks in the Python ceremony tool's
`custody_rules` and the daemon's `validate_federation_root_custody_policies`.
P106-002 extends that fixture set to cover the software and conformance
purposes in the same pack. [P106 §3](106-federation-software-sovereignty.md#authority)

### 7. Custody continuity rule {#continuity}

Let `P(n)` be a pack and `P(n-1)` its predecessor.

| Rule | Requirement |
| :--- | :--- |
| C1 Consent | Each added org custody assignment has the holder's evidence under the [record rules below](#custody-consent). |
| C2 Continuity | On the signature path, root authorizations meet the effective threshold of the one rule selected by the authenticated predecessor's `guardian/root-signing-policy-ref` (P076-044). D12 defines the other continuity proofs. |
| C3 Self-consistency | Verify the selected candidate rule and eligible signatures. A change of policy reference, organization, roster, suite or ordinary threshold requires the candidate's ordinary quorum as well. For an unchanged rule on the signature path, the same signatures can satisfy C2 and C3 at the predecessor's effective threshold. Otherwise C3 requires the candidate's ordinary quorum. |
| C4 Majority floor | The selected ordinary and founding thresholds are each at least `floor(N/2) + 1` (`electorate-majority`, P103 §8.1) |

Both signing fields are fixed at G4 and covered by the pack signatures.
At Genesis C1 requires every initial Guardian. On the signature path
use ordinary C2 whenever the predecessor's ordinary quorum is met.
For a successor relying on the founding quorum, assemble the final
bytes first, then obtain the
[P076-044 time receipt](076-federation-identity-and-network-selector.md#root-signing-time-receipt)
for their pack digest. These bytes can be staged for witnessing before strict
admission. Strict verification takes the detached receipt and witness
descriptor as offline inputs. Resolve the witness, clock-error bound
and cutoff from the authenticated predecessor. A receipt contributes zero to
C1, C2 and C3 signer counts. It establishes only which C2 threshold applies.
The candidate still has to satisfy C3 under the rule above. A successor
meeting the ordinary quorum can be assembled, verified and installed while
the witness is unavailable.

#### What the incoming custodian signs {#custody-consent}

P105-005 defines two kinds of evidence inside the existing top-level
`signatures` array. Both use the P104-020 composite verifier. For both,
`M` is the §3 UTF-8 JCS serialization of the candidate pack
after **removing the entire top-level `signatures` member**. Keep every
other member, including `previous-pack-digest` when present. Both
components sign `M` directly. The payload digest displayed to a human is
for comparison. Supply the domain only in the P104 §7.2 context, along
with the exact suite and the binary CID of the expected descriptor.

| Top-level array item | Expected domain | What successful verification establishes |
| :--- | :--- | :--- |
| A bare P104 §7.2 signature record | `federation-root.v1` | Root authorization. Count the key once against each independently satisfied predecessor (C2) or current (C3) root rule. For a new seat in the designated signing circle, its holder's own signature also supplies C1 for that seat. |
| An object with exactly `schema` equal to `federation-root-custody-consent.v1` and `proof` containing a P104 §7.2 record | `federation-root-custody-consent.v1` | The identified key holder accepts **all** its newly added non-root custody assignments in this draft. This proof contributes zero to C2 and C3. |

For example, a newly appointed document-index custodian with the user suite
sends this detached record (CID and components abbreviated):

```json
{
  "schema": "federation-root-custody-consent.v1",
  "proof": {
    "suite": "mldsa87+ed448@v1",
    "key/id": "orbiplex:key:uAVUTQ...",
    "mldsa87": "...",
    "ed448": "..."
  }
}
```

The ceremony and loader derive the consent requirements from the packs.
Resolve the designated Guardian policy and each org attestation root's
referenced policy in the same signed pack. Count shared assignments once.
Only the designated policy's `federation-root` seats authorize pack signing.
For C1 a non-root assignment is any assignment outside that signing
role, including a `federation-root` seat in a separate endorsing org.
It requires wrapped consent even under the strong suite. Listing a
participant as an attestor creates no custody assignment. Compare the
designated pack-signing seats separately from the other
`(org/id, purpose, descriptor CID)` assignments. Promoting an
endorsement signer into the pack-signing circle requires that holder's bare
signature even if it already consented to endorse. In each set, subtract the
assignments in the authenticated predecessor named by
`previous-pack-digest`. At genesis the predecessor set is empty. Use the
signed rosters for this comparison. Interventions and local policies do
not change which assignment the holder was asked to accept.

Require exactly one C1 wrapper per CID with any newly added non-root
assignment, even when two orgs or purposes appoint that key. Resolve the
expected descriptor from those candidate rules, recompute its CID,
require the exact descriptor suite admitted by every applicable rule,
and verify both components. The covered pack fixes the orgs, purposes,
terms and predecessor. The holder reviews that complete set before signing.
An unrelated key, a consent solely for unchanged assignments or an
unknown wrapper is refused. Moving the same key to a different org or
purpose creates a new assignment.

Verify a bare root record separately under the eligible root descriptor
and its root suite. D17 applies to every Guardian root authorization.
A newly appointed Guardian owes its own bare record even when the
other Guardians meet C3. Listing a sovereign subject confers no signing
seat or veto over its removal. If that
key also gains a non-root duty it supplies **both** records, even when both
use the strong suite. A predecessor-only signer may count for C2 on the
signature path. A new-roster-only signer may count for C3. Never retry a
failed record as the other class.

Today's Python `required_signer_groups` and daemon
`validate_federation_root_signers` account only for current root signers.
Keep strict parsing, class dispatch, roster comparison and threshold
counting in the root verification path. Pass the expected descriptor,
suite, domain, `M` and inner signature record to P104-020. Return the
verified C1 assignments and separate C2/C3 signer sets to the callers.

#### Continuity checks at admission

- C4 uses the majority definition from P076 §6. Charters may demand more:
  `DIA-ROOT-001` requires at least 2-of-3.
- A single-key test circle must be appointed explicitly. A 1-of-1 rule meets
  C4 only where the charter permits that circle size and threshold.
- Planned rotation under `DIA-ROOT-001` §7 satisfies C1 and C2 by
  construction: outgoing and incoming rosters co-sign the transitional pack.
- Emergency removal adds no keys. C2 asks for the old threshold without the
  removed key. When that is unreachable, the charter's extraordinary
  re-seating applies, and it breaks continuity on purpose; the continuity
  proof below records it.

**Where it is enforced, in stages:**

1. **Tooling, on `federation-root.v1`.**
   - `assemble --strict` and `verify` apply the same evidence rules in
     genesis and `--previous <pack>` modes. Signing for C1 is an explicit
     operation. Show the candidate payload digest, orgs and new purposes to
     the key holder. Return the closed consent wrapper.
   - `root-draft-from-roster` refuses an org-root threshold below C4.
   - The wizard always assembles in genesis form.
2. **Loader, on the revised v1.**
   - Each pack carries `previous-pack-digest`. It is absent only in a genesis
     pack.
   - The loader retains the accepted predecessor. On upgrade it checks
     the digest link, C1, C2 and C3 before activation or updating the
     retained version and digest. On restart or restoration, use the
     candidate's actual predecessor when rechecking the transition. If
     acceptance used the founding quorum, retain the exact receipt and witness
     descriptor with that transition before advancing the accepted version.
   - It refuses a pack without `previous-pack-digest` when the data-dir is
     already bound to that federation.

**Inference.** The keyless org identifier can be recomputed by anyone, so it
does not authenticate a roster: anyone may author a competing "genesis" for
the same inputs. The federation's real trust anchor is the digest of its
genesis pack. Publish that digest widely, and have every later pack link back
to it.

**Continuity proof (D12).** A successor's signed `continuity.kind`
selects one C2 path. The signatures are in the pack. Supply the decision
bundle or local fact separately, bound to the transition as required by
that path. Genesis omits `continuity`.

| Kind | Meets C2 by | Availability |
| :--- | :--- | :--- |
| `signatures` | The predecessor roster's threshold of signatures on the pack | Always |
| `decision-bundle` | A P103 bundle of a member decision under a rotation profile (C2′, P107 §10) | When rotation is enabled |
| `operator-acceptance` | A node-local signed fact by which the operator accepts a recorded discontinuity, bound to the old and new pack digests and the charter basis | Always; last resort, per node |

An operator acceptance binds only that node. It names the charter clause (for
`orbiplex-main`, `DIA-ROOT-001` §7) and stays in the node's fact log.
The alternative C2 paths supply no evidence for C1 or C3. Require the
selected evidence. A failed signature path cannot fall through to a
local acceptance. Keep the signed path selector reserved under P107.

**Fresh installation (D11).** A node installed without a predecessor verifies
the chain from a genesis digest pinned out of band (an invitation link, a QR
code or the digest shipped with the distribution) to the offered pack.
Without the chain, it accepts the pack only through an explicit operator act,
records the status `continuity-unverified`, shows it until the chain is
fetched, and upgrades the status after verification. For a non-genesis
candidate in that state, check C3 and verify present consent records against
the candidate's rosters and payload. Keep the C1 assignment difference and
predecessor signer eligibility unresolved until the linked predecessor is
authenticated. A stored version floor or digest alone supplies no roster.
In this state, or on local acceptance of a discontinuity, withhold
[P076-048 authority](076-federation-identity-and-network-selector/nymosium-policy-references.md#authority).
A warning or operator action cannot activate the Alpha profile.
**Inference.** Without this check, C3
admits any self-consistent pack that claims the same `federation-id`.

**[C5 (P107 §7.3)](107-guardian-powers.md#c5).** Fold a final lasting
intervention into the next pack or verify its lift. A pending gate
cannot authorize a fold. Check the predecessor's requirements for
each covered change using the [detached evidence](105-swarm-genesis-founding-ceremony/root-pack-integration.md#c5).
A vote approving a service act cannot approve a root change. Neither
D11 nor local D12 acceptance establishes official service authority.

### 8. Constitution anchor and document index {#documents}

Content and location are separated.

**8.1 Anchors (content, D10).** The revised root names, by role and digest,
the documents under which the root is operated:

```json
{
  "documents": [
    {"role": "constitution", "ref": "constitution:meadow-commons",
     "version": "1.0.0", "bundle-digest": "sha256:..."},
    {"role": "root-charter", "ref": "policy:meadow-root-001",
     "version": "0.1.0", "bundle-digest": "sha256:..."}
  ]
}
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
          "media-type": "text/markdown",
          "digest": "sha256:...",
          "locators": ["https://meadow.example.org/constitution/1.0.0/en.md"]
        },
        {
          "lang": "pl",
          "media-type": "text/markdown",
          "digest": "sha256:...",
          "locators": [
            "https://meadow.example.org/constitution/1.0.0/pl.md",
            {
              "kind": "agora",
              "node-id": "node:did:obx:u...relay",
              "record-id": "sha256:...pl"
            },
            {
              "kind": "artifact-delivery",
              "node-id": "node:did:obx:u...peer",
              "record-id": "sha256:...pl"
            }
          ]
        }
      ]
    }
  ],
  "signatures": []
}
```

- **Signing.** Both components sign the §3 ASCII-profile JCS bytes of
  the index without `signatures`. The domain `federation-document-index.v1`
  is supplied once in the P104 §7.2 context. P105-005 adds the optional
  `document-index` rule to the org policy. It carries its own roster, suite
  and explicit threshold, a strict majority of that roster by default.
  The index names no signing organization. Permit at most one such
  rule in the entire pack, including across policies. Reject ambiguity
  at pack validation. P105-010 resolves that rule from the effective
  root and checks its roster without pooling signatures. An absent or
  suspended rule grants no authority to publish an index. A signature
  from a key listed solely under
  `federation-root` contributes nothing to the index threshold.
- **Ordering.** Persist the highest verified `index-version` and signed
  payload digest per verified genesis lineage. Identical replay is
  idempotent. Reject rollback and quarantine conflicting payloads at the
  same version. A first observation cannot prove that no newer index exists.
- **Consistency with the root.** Entries for anchored roles must match the
  anchors of the effective root, meaning the active pack with any active
  P107 intervention applied, or the index is refused.
- **Content authority.** Reconstruct the §8.1 bundle from each entry before
  following any locator. Map `doc-ref` to `ref`, keep the role, version and
  complete sorted list of unique language, media type and digest triples.
  Exclude locators. Require the canonical bundle digest to match the entry
  and, for an anchored role, the root. Verify the selected language's exact
  bytes separately. Reading one text leaves other languages unread.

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

#### 8.3 Normative documents without public DNS {#dns-independent-documents}

Start with a verified pack and lineage. Obtain the signed index through
the endorsed directory's P105-011 org-act channel or an authorized
transfer under §8.2. Verify it before using its locations. An index cannot
locate itself. A directory can carry an index without signing for the org.

P105-010 defines two optional object forms alongside HTTPS strings in
each text's signed `locators[]`. The Polish example above uses abbreviated
IDs. Each object names a signed Agora record by `record-id` and a serving
node by `node-id`. List only nodes that agree to be identified as sources.
The `kind` selects the read.

| Proposed `kind` | Meaning of `node-id` and operation |
| :--- | :--- |
| `agora` | Find this official `agora.relay` through the [P025-012 catalog](025-seed-directory-as-capability-catalog.md#service-route-hints). Verify its passport, endorsement, revocation status and signed route. Use the authorized [P035 §5.2](035-agora-topic-addressed-record-relay.md#52-fetch-one-record-by-content-id) read by exact ID. |
| `artifact-delivery` | Request this exact `artifact/id` from the named, authenticated peer under [P042 §3.2](042-inter-node-artifact-channel.md#32-request). The peer supplies the record via [Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md) over `inac-direct`. Check read authority and inbound push permission separately. No relay publication is required. |

Use an ordinary online node for retrieval. The cold Guardian ceremony
stays offline. In DNS-free mode skip hostname resolution and homepage
fallback. Follow only recognized, signed and locally enabled candidates
in order. Share limits on attempts, bytes and time across all candidates.
A locator grants no permission to dial, read, publish or forward. An
unavailable or invalid copy may yield to another authorized source.
Exhaustion leaves the text unavailable. An invalid index stops the read.

**Implementation reuse (P105-018).** Define one P035 content profile for
both routes under P104-023. The proposed fields are
`record/kind = federation-document` and
`content/schema = federation-document-text.v1`. Carry the language, media
type and unpadded base64url of the original bytes. Bind the record ID in
the index after signing the record. Use that ID as the peer request's
`artifact/id`. Moving a copy needs at most a new index when the bundle
stays unchanged.

Reuse the bounded Agora reader behind `agora-record:` with the verified
service route. For peer delivery reuse [S017](../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md)
and S023 inbound admission. Wire the exact request and response explicitly.
`inac-peer-artifact:` only reads a local cache. Keep the AD envelope digest
over transferred bytes distinct from the record ID and the text digest.

Both routes feed one verifier. Check the [record ID and author proof](104-post-quantum-cryptographic-migration.md#agora-record-canonicalization),
kind, schema, language and media type. Bound decoding and hash the exact
decoded bytes before rendering, without newline or Unicode normalization.
Recheck the effective anchor and accepted index before displaying a
current text, including on cache hits. Disable automatic external loads.
Keep index-only documents distinguishable from root-anchored texts.
Retrieval proves no community adoption.

### 9. Relationship to existing components {#relations}

| Component | Relationship |
| :--- | :--- |
| P076 / S041 | Owns the root schema and loader. P105-005 coordinates the [common shape](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#inventory) and signature inputs. P076-BRAND-001 owns presentation. P076-049 r3 covers attestor appointments and P076-052 org votes. P076-051 supplies the combined fixtures. |
| Ceremony tool | Reference implementation for root authorization, C1 consent, canonical assembly, two-digest reports, `--genesis`, `--previous`, the C4 refusal, enrollment and invitation handling |
| `DIA-ROOT-001` | Its §6–7 gain the continuity rule through the charter's amendment path; the wizard implements its §4–5 identity rules |
| P102 | Profile names derive from the selector, never from the community name |
| P103 Electum | Records votes when the competent body uses it; its decision bundles serve as continuity proofs under C2′. Changes to an anchor follow §7. |
| P025 / P054 | Index and org-act transport through a P025 extension (D13); passports are not used for the index |
| P034 | Signed operator bindings are forbidden in Guardian profiles |
| P104 | Owns the Guardian suite ML-DSA-87 + SLH-DSA-SHA2-256s, `suite` fields and key derivation from the recovery seed |
| P106 | The updater queries interventions before installation; cold profiles update offline |
| P107 | Guardian powers, C2′, C5 and accession; G4 renders its powers summary |

### 10. Scenario: three Guardians found Meadow Commons {#scenario}

Dana coordinates. Alice, Bob and Carol become Key Guardians. The example
uses only the `federation-root` custody rule, so each exports one signature.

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
    Note over A,C: G6-G7 Each Guardian assembles the pack. All compare digests aloud.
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
3. Every successor signs a `continuity` selector. Verify C2 using
   only the selected evidence under [D12](#continuity). A member bundle
   or local operator fact remains outside the signed pack.
4. The designated signing circle's ordinary and founding thresholds both
   meet C4 and the charter floor.
5. Root authorizations precede C1 consent records. Each group is ordered by
   the ASCII bytes of its signer's `key/id` and admits one record per key.
   Both record shapes are closed and carry no timestamp.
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

The project owner decided D1–D5 on 2026-11-28 and D9–D20 on 2026-11-29.
On 2026-11-29 the project owner accepted the pack ordering in D6 under
P104 R2 and the software Guardian key entropy requirement in §5 under
P104 R5. The D6 mesh exchange and D7–D8 remain proposed.
[P104 decisions R1–R7](104-post-quantum-cryptographic-migration.md#review-decisions-r1-r7)

| ID | Decision | Options considered | Consequences |
|---|---|---|---|
| D1 | Two rounds (enrollment, then signing), one polymorphic drop target, roster authored by the coordinator | single round over a pre-existing root; coordinator-free roster built from received public records | works with org-root custody; a coordinator stays necessary but holds no authority; roster remains a governance decision |
| D2 | Profile in `~/.orbiplex-<slug>-root`, slug identical to the validated `federation-id` | `~/.orbiplex/<name>` container; replacement of unsafe characters | follows the existing sibling rule without migrating prod; no silent collisions; selector-based names survive rebranding |
| D3 | Constitution anchored by bundle digest in the root; locators in a signed document index | URL in the root; website link only; index alone | Guardians' consent covers the exact text; URL changes stay cheap; one more artifact and custody purpose; granularity under shared trust domains was left open; resolved by D10 |
| D4 | Continuity rule C1–C4 instead of a genesis special case; loader enforcement as the target | genesis-only unanimity flag; tooling-only rule | one rule covers genesis, rotation and removal; loader needs predecessor retention and a discontinuity path |
| D5 | Canonical byte form for assembled packs | pretty JSON reproduced byte-for-byte across implementations; comparing payload digests only | independent assemblers agree; files are compact and less readable; tool output changes |
| D6 | Mesh exchange of detached records. Assemble root authorizations first, then C1 consents, each in ASCII `key/id` order. | relay chain, ordering by signing time | Each assembler can verify and order the same files independently. |
| D7 | Genesis host as a separate offline composition root | daemon start-up exception; keys handled by the UI process | no exception paths in the daemon; keys stay out of the UI; one more composition to maintain |
| D8 | *Key Guardian* for the human role, *custodian* kept in schemas and tooling | rename everywhere; keep *custodian* everywhere | matches the proposed `DIA-ROOT-001` §2 revision without a schema change; two terms need a glossary entry |
| D9 | Revise `federation-root.v1` in place; it freezes with the first production pack | a v2 next to v1 | one format and no dual reader; development builds see "invalid v1" instead of "unknown version" |
| D10 | Typed document anchors: `root-charter` mandatory with a digest, `constitution` optional and single; community constitutions in the index | constitution anchor only; index only | closes former questions 6 and 11; one bundle schema for every role |
| D11 | A fresh installation verifies the chain to a pinned genesis digest; unverified continuity only by a recorded operator act | accept with a status; always require the chain | impostor roots fail; packs must be distributed as a chain |
| D12 | Continuity proof with three kinds: signatures, member decision bundle, operator acceptance | operator act only; break declared in the pack; new genesis | one mechanism; C2′ arrives without a schema change; a minority cannot re-seat itself |
| D13 | Index and org-act transport: P025 extension, homepage and mirror fallback, AD, INAC and contact attachments; updater queries before installation | own capability; homepage only; release repository | brakes reach nodes through channels independent of what they brake |
| D14 | Coordinator work in the CLI with powers presets; the wizard renders and explains every setting | coordinator mode now; partial mode | Guardians understand what they sign; non-technical founders wait for coordinator mode |
| D15 | `federation-id` in the [exact selector grammar](#profile) | free form with refusal; separate slug field | slug equals selector; marker stays for defence in depth |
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
| One component of a composite signature stripped or swapped | Weaker or mixed signature accepted | Both components verify over the same payload with the full descriptor CID, suite and family domain in their context |
| Constitution URL rots or changes content | Readers fetch the wrong text | Check the digest against the root anchor. Update the index under its own custody threshold. |
| DNS unavailable or a relay evicts a text | The index verifies but a language cannot be read | Try another authorized §8.3 locator within budget. Report the missing language without substituting a translation or changing the anchor. |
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

1. Freeze the ceremony artifacts and the canonical pack byte form, including
   the P105-005 evidence shapes and the P104-020 signing vectors shared by
   the Python tool and the L1 core.
2. Extend the Python tool first (canonical assembly, two digests, `--genesis`,
   `--previous`, C4), so that the CLI ceremony gains the guarantees before any
   UI exists.
3. Build `federation-genesis-core` and the genesis host, then the wizard.
4. Deliver the common root fields and the Agora and document-index rules
   under P105-005. Complete P076-045 and exercise its signed fixtures in
   P105-017. Run P105-019 on the assembled Nymosium inputs. Integrate
   both results with P076-051, P106-002 and P107-001 under the
   [P105-016 handoff](105-swarm-genesis-founding-ceremony/root-pack-integration.md#handoff).
   Use P105-006 continuity on fresh installation, upgrade and restore.
   Require both signed pack and offline measurements before D9.
5. Propose the continuity rule as a `DIA-ROOT-001` amendment through its §10.
6. Freeze the document index artifact and verify it against the P105-005
   anchor and custody rule (P105-010).

## Implementation Tracker

All rows are planned. Documentary adoption is not runtime completion.

**Common contract (P105-005).** Use the [field inventory](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#inventory)
and [handoff](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#handoff)
for joint shape review. P076-BRAND-001 and P076-043/044/046 contribute
the shapes here. Their runtime tests consume the common reader later.
The [signed examples](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#vectors)
extend P104-020 beyond synthetic preimages. They do not establish
Schema Gate, daemon activation or measured capacity. Run common
reader checks on fixed inputs first. P105-004/006 then exercise the
strict commands, trusted predecessor state and recovery. P054-14
tests live failover. P105-016 joins the evidence before deployment.

**Grouped directories (P105-005).** The
[P076-046 shape](076-federation-identity-and-network-selector.md#distributed-bootstrap)
is a required input to the common revision under D9/D20. In the CLI
and loader accept no directories, one route and two aliases of one
node. Verify one trust projection after restart. Reject flat or mixed
forms, duplicate nodes, per-route weights and both future discovery
fields. Changing a pin or route order must invalidate the original
signatures. Include the two-alias fixture in P105-016. Neither P076-047
nor a DHT client gates this freeze.

**Nymosium (P105-005).** Use [P076-048 revision 1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1)
for the four fields. In NR01 check the raw reference shape in both
readers. Separately verify canonical pack bytes and signatures with
synthetic pins. Hand the reader and fixtures to
the target owners before [P105-019](#nymosium-review).
Reserve full profile acceptance and [offline measurements](#nymosium-measurements)
for P105-019. Neither blocks the P105-005 shape fixtures.

[P076-048 r2 candidate](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view)
keeps this grammar. Reuse RP09 and NR01 unchanged. Waiting for
a second view or its validator would reverse the delivery order.

P105-005 supplies the signed fixtures for the two rules it adds. In the
document-index fixture, use different root and index rosters and an index
threshold of two out of three. Accept the pack with or without the index
rule. Reject a correctly signed pack declaring an unreachable index
threshold. In an otherwise valid pack, changing just the index roster or
threshold invalidates the original pack signatures. P105-010 uses that
fixture for index signatures.

#### P105-016 acceptance for the combined revision {#combined-acceptance}

Run [RC01–RC10](105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance)
on one revised schema and its mirror. Keep the common signed examples.
Start the [joint chain](105-swarm-genesis-founding-ceremony/root-pack-integration.md#chain)
with community trust and four independently verified policy references.
Introduce official evidence only after pinning Genesis. Compare the
CLI and G4 projection with startup and restore at equivalent stages.
Repeat the [dual approval branch](076-federation-identity-and-network-selector/service-evidence-integration.md#votes)
with the fixed org electorate. Show the selected org and Guardian
rules separately before signing. Compare both verified decisions
and custody, including missing and swapped proofs. Check the effect
of changing only the org rule, roster or witness policy. Keep private
roster data out of the review summary.
Check C5 independently of service votes and preserve the distinction
between a signed inclusion and current authority. A passing family
report alone cannot close the combined gate.

#### P105-005 acceptance for C1 and root quorum {#custody-consent-acceptance}

P104-020 supplies cross-language vectors for the two signature contexts.
P105-005 supplies the signed genesis, predecessor and successor pack bytes,
detached records, payload and pack digests, expected assignments and
the separate C2/C3 signer sets for the designated policies. Use independently
generated proofs from each implementation and reverse the verifier. Compare assembly bytes only when
both assemblers receive the same detached inputs.

| Case | Required result |
| :--- | :--- |
| Genesis with root-only seats | Each incoming designated Guardian supplies one bare record. A pack missing one holder's signature fails C1 even if the others meet C3. |
| Separate signing and attestation rosters | Use Guardians A/B/C and a separate participant M authorized to endorse. Accept the addition and removal of M with the required Guardian signatures alone. Refuse M's signature as root authority and a Guardian's personal endorsement without a separate mandate. Also accept a circle explicitly appointed in both roles. |
| Combined service review (P105-016) | Show one community directory at Genesis. In a successor check the scoped v3 passport, v2 endorsement, every required vote and both aliases. Use the [SJ03 vote](076-federation-identity-and-network-selector/service-evidence-integration.md#votes) in CLI predecessor mode with the G4 projection. Compare three yes out of five with and without the fourth participant, the org signature threshold, a disabled override and a pending brake. Refuse missing approval evidence. Show the selected attestor and its bounds. Compare [SI04](076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time-cases) at the handoff and after a gap. Replay the [SI08 chain](076-federation-identity-and-network-selector/service-evidence-implementation.md#corpus) after expiry under SE08. Require the same head and use status as a reader retaining that history. |
| Founding cutoff and replay | Require all three Guardians at Genesis. On successors, run the [offline time-receipt cases](#root-signing-time-acceptance) against the unchanged 3-of-3 ordinary rule and 2-of-3 founding rule. |
| Candidate cannot authorize itself | Refuse a missing or ambiguous policy, a sole new circle signing its own rotation on the signature path, a reduced threshold below either floor, or an extended or reinstated founding window. On rotation require the old C2 proof, the new ordinary C3 quorum and each incoming holder's C1. |
| Rotation with mixed suites | Start with a 3-of-4 root roster A/B/C/D and retain A/B as a 2-of-2 root. Add X, using `mldsa87+ed448@v1`, to two compatible non-root rules. With root records A/B/C and one consent from X, accept both appointments. X appears in neither root threshold. Omit X or submit its valid consent twice and refuse the pack. |
| Independent quorums | For the same rotation and valid X consent, A/B alone fall short of C2. A/C/D meet C2 and fall short of C3. Adding X's consent cannot repair either shortfall. |
| One key in both roles | In a separate transition, give a root signer a new non-root appointment whose rule requires the same strong suite. Require its bare record and its wrapped proof. Unwrap the C1 proof or wrap the root record and verify each under the other class in isolation. Both fail the domain check even with the same `M`, CID and suite. |
| Binding and strict reading | Refuse a proof for an unassigned or unchanged key, an extra wrapper member, a missing component, a suite inconsistent with the expected descriptor or rule, and a valid former consent replayed on a different org, purpose or predecessor digest. Also refuse a proof over the display digest or a candidate retaining an empty `signatures` array in `M`. Re-sign the root authorization when testing a change to the draft so that C1 is the failing check. |

P105-005 runs the fixtures through the canonical schema, its Node mirror
and both reader libraries. P105-004 runs strict assembly and verification.
P105-006 runs normal admission and restore verification. Semantic
refusals occur before installation or advancing the accepted
version/digest. An aborted collection can keep its detached files
for inspection.

##### Offline acceptance for the founding cutoff {#root-signing-time-acceptance}

P105-005 supplies one authenticated predecessor with `until` at
`2027-04-01T00:00:00Z`, a one-second clock-error bound and a pinned witness.
Use an otherwise valid successor signed by two of the three Guardians and a
second copy signed by all three. Run the same fixtures through P105-004 strict
verification and P105-006 startup, restart and archive restore. Disconnect the
network and vary the verifier clock across the cutoff, including a replay one
year later. Compare the selected threshold, decision and accepted pack digest.

| Evidence supplied | Expected result on the signature path |
| :--- | :--- |
| Two signatures; valid witness observed the signed pack at `23:59:58Z` on March 31 | Latest possible observation is `23:59:59Z`. Accept 2-of-3, including on later offline restore. |
| Two signatures; observed at `23:59:59Z`, midnight, or one second after midnight | The upper bound reaches or exceeds `until`. Require 3-of-3 and refuse this candidate. An earlier candidate `issued-at` cannot change the result. |
| Two signatures; receipt or pinned key material unavailable, invalid signature, or proof from a witness selected only by the candidate | Require 3-of-3. Leave the previously accepted version and digest intact. |
| Valid witness signed the unsigned payload digest, another predecessor, or a pack with a different valid set of two signatures over the identical draft | Each substitution fails to establish timely quorum for these bytes. Require 3-of-3. |
| Three eligible signatures; no receipt and no witness available | Accept under the ordinary rule, including after the cutoff and on offline restore. An unusable extra receipt cannot veto a pack meeting all ordinary checks. |
| One eligible Guardian signature; valid timely receipt for that exact pack | Refuse. The witness signature supplies no Guardian vote. |

#### P105-008 acceptance for extension review {#extension-review-acceptance}

Use the P076-043 fixtures in the ordinary offline G4 to G5 flow:

| Draft or action | Required observation |
| :--- | :--- |
| Pack without `extensions` | G4 reports the absence and G5 can sign the reviewed draft. |
| Pack for `orbiplex-main` with namespace `emergat` | With no consuming component installed, G4 shows `emergat/custom-key` with the JSON string `"local-calendar"`. Include a second key with nested values and markup inside a string. Every key and typed value is readable as inert text in the structured panel and matches the raw draft. The displayed payload digest matches the ceremony CLI's digest. |
| Change only an extension value after review | G5 refuses to sign the replacement under the old confirmation. G4 shows the changed value and payload digest. After fresh confirmation, the signature verifies only on the replacement. |
| Foreign prefix or malformed key | Shared root admission refuses the draft before G5 can produce a signature. |

#### P105-017 acceptance for the schema endorsement mandate {#artifact-schema-mandate-acceptance}

Reuse the signed packs and offline decisions from
[P076-045](076-federation-identity-and-network-selector.md#artifact-definition-mandate).
Before signing, the ceremony CLI shows which org can issue or endorse field
definitions, for which artifact families and versions, and with which keys
and threshold. The P105-008 wizard displays the same data at G4.
Use different root-signing and schema-endorsement rosters. With the optional
rule absent, the pack remains valid and the review shows no federation mandate
for schemas. With the rule present, the review and the loader must resolve
the same mandate from the signed bytes.

On the same fixtures, a participant node and an Agora offline must recognize
an authorized 2-of-3 decision without installing the publisher's middleware.
One repeated key, root-only signatures or a substituted definition digest
cannot establish the mandate for that definition. A known withdrawal removes
federation standing. Stale status leaves current standing unconfirmed and the
otherwise valid base artifact readable. Reuse the P076-045 verifier and its
results in the combined P105-016 fixture.

#### P105-018 acceptance for document retrieval {#document-retrieval-acceptance}

Use signed fixtures and controlled carriers before the
[P110 live runs](110-dns-independent-federation-bootstrap.md#document-retrieval).
Neither profile gates Genesis or the D9 freeze.

| Case | Expected result |
| :--- | :--- |
| DR01 · One text, two routes | Read a charter and, when anchored, a bilingual constitution. Fetch each language independently through each route. Match the same bytes and bundle. Repeat with a charter-only root and a community text listed only in the index. Preserve their different authority. |
| DR02 · Index first | Reject a changed locator, wrong federation, missing language descriptor, changed media type, stale signer or mismatched anchor before any text request. Reject rollback and detect a conflicting version after restart. A higher signed index may move the copy without changing the pack. |
| DR03 · Content and authority | Reject the wrong record, invalid author, oversized body, swapped translation and a correctly signed record carrying one changed byte. A delivery receipt alone never satisfies a read. Change the effective anchor during retrieval and repeat from cache. Neither copy passes as current. |
| DR04 · Independent access | Refuse an unauthorized peer request or push. With the relay unavailable, accept an authorized peer copy. With no usable locator, stop within budget without a DNS attempt, unlisted fetch, automatic publication or change to the trusted pack. |

#### Later persona review

Under Alpha pins refuse all four
[configurations](112-nymosium/persona-privacy-hidden-use.md#profiles)
in draft 1 of [P112-017](112-nymosium/persona-privacy-baseline.md#h-profile)
profile H on r2.
Use separate offline fixtures for `r2`, `r2+hold`, `H` and `H+hold` in
[P112-018 NP09](112-nymosium/persona-privacy-hidden-use.md#vectors).
Show each expansion, digest, mandate and consent requirements. Equal
matrix codes within a pair do not imply equal retention. Only the
`+hold` fixtures show how long an uncertain decision at Q may
block the affected unit without publication. In both H fixtures
eligibility checks hidden use only at qualification and still
knows the scope of an active restriction. Later checks use common
current status rounds. Compare the same controllers, deadlines,
consent boundaries and PV1–PV4 warnings in the
wizard and [node preview](098-alpha-ui.md#persona-review). Include
what a lone applicant, a failed second rating and simultaneous
source withdrawals could reveal.

Reject a swapped profile pin even within a pair. Recheck control after
install. An unchanged pack can coexist with a new common administrator.
These comparisons add no mandate or release gate to P105-019.

#### P105-019 acceptance for Nymosium {#nymosium-review}

Use the [P076-048 reference set](076-federation-identity-and-network-selector/nymosium-policy-references.md#references)
from P105-005 and the [shared evidence](076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence)
from P112-003 and P113-003. Use [NR01–NR11](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance)
for the applicable offline checks. The wizard reviews Genesis only.
For successors reuse the G4 projection in CLI predecessor mode.
At G5 recheck the payload, evidence, status and time against the
[review record](076-federation-identity-and-network-selector/nymosium-policy-references.md#validation).
Changed or expired evidence requires fresh review, even for an
unchanged draft. At G8 verify the assembled pack and required
offline material. Installation alone cannot activate a future policy.
Compare CLI and loader on identical inputs at the same stage and
time. Test both sides of activation under NR11. Count the four
references within the signed pack size limit. Charge their
targets and proofs separately.

**Proposed second comparison.** Preserve the r1 run below.
For [r2](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition)
supply an independently authorized profile and repeat J with
the complete P112-001 r4 view. Show the added V4 disclosures,
V5 and the earlier limits on each kind of private state. Pin
the selected profile in G4. Exercise amended targets, fresh
adoption, restart at an epoch boundary and downgrade on restore.
A changed profile or digest at G5 stops signing. Hold the
predecessor to its own deadlines. Keep personal data and actual
usage out of all reports.

In the [migration controls](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-migration-tests)
check the signed change under the prior amendment procedure.
In J require [joint J1 approval](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change)
by A1 and A2 separately from their approval of B. Verify full
authority from M/1. Check all staged grants for compatibility
before approving the switch. Require the [r1 decisions and D2 reserve](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change)
before D1 binds. Verify that every old route loses issuing authority
on time. Check the mandate for [file selection](#nymosium-file)
before signing and the actual selection only after assembly.
Bind both view digests, the exact target pins, the key
change and the boundary in the G4 comparison. Recheck the
decision and its inputs at G5. Count the decision, dependencies
and retirement proofs in NR09. Keep recurring live grant checks
in the service measurements. Never require a future cut at G4.

In the [recovery comparison](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests)
distinguish a failed proposal from a valid approved intermediate
pack at G4, G5, import and restore. Verify the prior decision,
proof closing the rejected proposal and linked replacement on the
first path. Reproduce the conflict in the exact targets under
the first decision. A complete quorum on an invalid proposal
does not advance the accepted head. Missing approval alone
cannot prove that a proposal is closed. Test the invalid step
by injection at import without bypassing G4 or G5 in production.
Apply [C1–C4](#continuity) to the real pack chain on
both paths. Reject a sibling based on a stale local predecessor.
Replay without proof of closure or exclusion for an intervening key.
For [late skips](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip)
check the designated key's own power and the arrangements for
handover at G4 and G5. At recovery require the independently
authenticated terminal head of each earlier key that could
sign, after all its signing paths close. For a key without
access check proof of exclusion. Compare with [return under
the same mandate](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests)
without a new pack. Check the intact order, exclusive writer
and settlement of pending commands.
Repeat with [continuous signing authority](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests).
The same mandate applies with or without an outage. Charge
settlement before each late skip in service. No new pack or
attestation of the cause is required.
Compare loss of a reply with [an unresolved order entry](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command).
Only the latter can prevent an otherwise timely opening cut.
At each stage charge only evidence required there. Keep service
cuts and individual skip execution outside offline admission.

In the offline CLI and at G4 before signing, show Guardians who
may attest continuity, issue certificates, publish status, authorize
opening, confirm sanctions and hear appeals.
Show the affected operations, thresholds, freshness and erasure bounds.
Do not disclose individual subjects or cases.

For [N16](112-nymosium.md#acceptance) resolve the same
[P112 matrix](112-nymosium.md#knowledge-matrix) used at enrollment.
Display the four principal control boundaries, including the operator
of private execution and projection. Show separate custody for finding
references and adjudicator digests. Explain [private screening](112-nymosium.md#exclusions)
by opaque position, who alone holds the position map and how to
check independent control of selection and projection. Display the
[exceptions and combined risks](112-nymosium.md#view-exceptions).
Check revision 3 and V3 against N01 and N16. Explain why independent
confirmation may see only the current act's context until its Act
cutoff and how the public record can also reveal the nym.
Check V4 against N01 and N17. Show how eligibility
can infer authorship from a public certificate when only one person
reserved that context in the epoch. A batch reveals intended matters
together in advance. A reservation alone proves no publication.
Eligibility knows the participant, operation, scope and term. The
office may infer a stage or even recognize a nym and act from public
status changes. Show the common schedule and separate lifetimes of
pool locators, enrollment seeds and one-use grants. Explain that a
copied seed can link epochs and, under symmetric authentication,
authorize a substitute address. Eligibility and execution together
could identify notice recipients and dispatch times. Compare the
act and confirmation windows against the exclusion cutoff.
Identify who handles [sealed notices and standing](112-nymosium.md#notice-and-standing),
including after key loss. Reject recovery that exposes a filing
to eligibility.
Explain which proof the executor reads transiently and why joint
control with the issuer or a custody quorum can identify an author
even without an identifying deposit. Show that the merits panel
receives no threshold result and the reporter sees only a local remedy.

Compare both view pins and the resolved artifact with the independent
P112-003 digest. In NR04 reject two matching pins on an unapproved
view even after fresh signatures. Reject a missing cell, a widened
view, shared control including administrative recovery,
shares recoverable in one jurisdiction and insufficient confirmation
or appeal reserves after exclusions. Repeat in emergency mode. Key
fingerprints cannot prove independence. Require separate operational
assessment before qualification.

Resolve the [P113 mandate](113-federation-accountability-policies-and-delegated-sanction-authority.md#validation)
and verify its pinned policy offline. Reuse the [P113-001 vectors](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline)
with P076-048. Compare the proposed body approved under J1 with the
body inside the signed payload. Show separate approval, signature and
scope failures. At G4 distinguish who may issue rules, decide cases,
confirm serious effects and hear appeals. Show
the policy digest, revision, fixed mode, automatic consequences and
maximum terms. For J show the [P051-022 limits](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions),
including the I2 issuance deadline separately from the effect term.
Show where [substitute service](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#due-service)
is allowed, the independent checks and the right to rehearing.
Show the advocate timeout, replacement limit and full new window.
For I2 show that verified endpoint acceptance of a complete notice
must be committed before the act decided at the current T. Show
the marker rule without any live case data. The marker expires
44 days after the finding that reserved I2, even if the count
falls to zero. Require a fresh eligible finding to reserve again.
Reject resetting on a drop, timing from issuance, a rolling or
indefinite marker, checking only the rise to three, rearming on
timeout, a tie with A or a check only at adjudication. Reject
using the I2 marker to block independent I3 review.
For AP02 compare prior and successor limits in the shared G4
projection, at signed import and after restart.
Reject any policy that permits overlapping I2 input windows
or changes a live marker's deadline on handover.
Reject conflation with personal receipt for appeal,
a weaker attempt rule or representation of both parties.
Reject an extra veto on replacement, a shortened appeal floor or
required live opening for filing in AP02. The dedicated signing
roster is part of the mandate.
Do not add it to the root custody inventory or count policy signatures
toward pack approval. Test a valid pack with a missing policy signature,
a wrong purpose and a correctly signed but unpinned policy. Refuse each.
Future delegated mode must display its update bounds and any irreversible
self-restraint before consent. Unsupported modes cannot be approved.

Verify a minimal pack without the profile and a fully configured
[Alpha pack](112-nymosium.md#mandates). The former confers no such
authority. Refuse a partial set, stale or substituted policy, wrong
purpose or issuer appointed solely by service endorsement. Changing
one digest invalidates the signed pack. Withhold approval when required
offline evidence is missing. Compare CLI and loader results after restart.

##### P076-048 r2 candidate · One selected file {#nymosium-file}

**F-02 and F008 · Candidate, 2027-01-02.** For [P076-048 r2](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
select one exact file for each non-Genesis step entering or
continuing r2. Under [§6](#assembly) the same approved payload
can carry different valid signature sets. Only the chosen raw
digest can become the next `previous-pack-digest`. Keep the
Genesis pin, r1 histories and P105-005 pack grammar unchanged.

**Mandate.** Pin a separate selection mandate in the r2
installation profile authenticated independently of the offered
files. Before D1 in J verify its basis, scope, validity and revocation
rules, recoverability and the availability of the ordinary quorum.
Bind the mandate digest in D1 and any D2. Check the mandate
at G4 and G5 for each step. Resolve the Guardian circle, suite and
**ordinary threshold** via `guardian/root-signing-policy-ref` in
the authenticated **predecessor**. On a circle change the incoming
circle first selects at the following step. No reduced founding
threshold, J1 approval, pack signature, assembler or installer
supplies a selection vote. A time receipt covers only its pack.

For F017 include an explicit, separately scoped power in the
pinned r2 mandate to exclude one lost installation. Verify the
power independently of the selection power. Use the same
predecessor circle and ordinary threshold at that position.
Neither a later circle nor J1 may exercise it. Without this
power require every site statement.

Keep [C1–C4](#continuity) and all other applicable pack checks.
J exercises the signature path. A local D12 acceptance or D11
without the chain cannot enable r2. Withhold this profile on a
member-decision path until its owner resolves the possible veto
over that decision. These restrictions concern r2 admission only.

**Position and proposal.** Use the Genesis digest and exact
predecessor digest as the position. Bind the federation, mandate,
position, predecessor and successor versions, payload digest,
assembled digest and applicable change decision in the choice.
Changing the proposed version or signers cannot open another
position. After assembly verify the full transition independently
of this choice, including the exact-file receipt if required.
Keep the choice outside the pack, its targets and D1/D2. No
review before assembly needs the future digest.

**Rounds.** Use separate signed purposes for the proposal,
round closure and selection vote, distinct from pack approval.
Bind the position, mandate and round throughout. Take one
rotating proposer per round from the predecessor roster in
the [§6 ASCII order](#assembly) of full signing key IDs.
Start at its first seat in round one, without prior promises.
Skip rounds of excluded proposers. Never reuse or wrap a round.
Bound the round history under the installation profile. Defer
at exhaustion. A new counter cannot reopen this position.

1. For a higher round collect an ordinary quorum of signed
   promises for that round. Each Guardian first durably raises
   its minimum round, bars further lower votes and reports its
   highest prior valid vote with the signed proposal, or a
   proved empty record. Account for discarded votes under
   the invalidity rule below. Serialize promises with voting.
   Replay an existing promise exactly. A signer missing its
   history must abstain until independent recovery, including
   after restore.
2. The proposer durably records one proposal before releasing it.
   Bind the exact set of promises. Carry forward the file from
   the highest round with a reported valid vote. On conflicting
   reports for that round use the conflict rule below. With no
   prior vote choose any valid assembly of the approved payload.
   A timeout can trigger a higher round, never prove absence.
   A voter verifies the proposer, promises, required file,
   complete assembly and authorization before voting.
3. Before release record the vote and advance the minimum to
   at least that round in one durable operation. At each position
   a Guardian may vote for just one file **per round**, at or
   above its floor. Bind the exact choice, proposer, proposal
   digest and round. Preserve file, promises, proposal and vote for
   recovery and dispute review. An ordinary quorum of distinct
   votes for the same choice in the same round selects it, even
   if the reply is lost. No further signature by the proposer is
   needed. A later quorum for the same file has no second effect.

Recover a lost proposer through the next round. Quorum
intersection carries an earlier selection forward even if no
office saw it. This relies on truthful durable histories and one
proposal per round. Three of five alone cannot tolerate a false
report by the only common voter. Never infer uniqueness from two
matching local copies.

**Invalidity and conflict.** Disregard a proposed or purportedly
selected file only on reproducible proof from its exact bytes,
pins and governing rules that it could never qualify. Preserve
that proof with the history. It consumes no position. Rejecting
a corrupt copy, missing evidence or later expiry cannot clear
a vote. Repair an invalid assembly under the same authorization
where possible. Require the separate [D2 proof](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery)
to change the approved pins.

**One lost site (F017).** Apply [P076's exclusion rule](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
only after file selection. Verify the loss and disable all
signing paths of the missing installation under the pinned
control policy. Bind the evidence of exclusion, federation,
position, mandate, phase and any resolution, selection, raw
file digest, incoming target, lost site key and duties, and
the ordered matching statements of all remaining sites.
Use a distinct signing purpose. Require an ordinary quorum on
the same record. No selection vote counts as an exclusion
signature. Keep the record outside the pack.

Before releasing a signature, durably record it with the seat's
history. Sign at most one exclusion at the position. Replay
exactly on retry. Serialize signing with dispute closure and
bar first-phase signatures after the fence. A restored seat
without its history abstains. Reject a second missing site or
a known incompatible pin. The record establishes the historical
link only. It never authorizes activation of that file or
replaces a grant, registry or handover proof.

**Established file (F016).** Check [the combined evidence](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
before opening or continuing a dispute, on arrival of evidence
and after restore. A single established file binds the position
even without a local startup. A second proposal, vote or selection
of another assembly of the same payload cannot reopen it.
Preserve and report conflicting evidence. Suspend on a full
rival comparison, including a valid exclusion for the other file,
or another proved acceptance. Keep competing payloads blocking.

**Double proposal (F010).** For an unsettled position suspend
use and dependent activation on a double proposal. Exclude
the equivocator from further voting. Collect signed closures
and full histories from **all** remaining seats. Stop
further ordinary promises and votes while closing, across restore
too. Account for all rounds through the highest closed round,
including later votes cast before discovery. Keep the original
threshold. Exclusion cannot erase an earlier vote.

For each valid proposal in its own round, count distinct
supporters in the remaining histories. Add at most one possible
vote per excluded seat per proposal. The same equivocator could
have backed both files. A proposal is possible if this count
can reach the ordinary threshold consistently with earlier
obligations. Count only proved votes for an actual quorum.
Wait if the evidence cannot bound the alternatives. Never
turn silence into proof that a vote was absent.

- If no file could have been selected, disregard the split
  round on that proof and resume ordinary carry from the
  remaining history.
- With only one possible file across the affected history, carry
  that file in every later proposal. Bind the closures and this
  restriction to the new round and preserve them if its proposer
  fails. Possibility supplies no selection proof. Require the
  original quorum evidence or a new ordinary quorum for the same
  file. A late matching quorum has no second effect.
- With more than one possible file, keep suspension unless the
  reconciliation conditions below are met. Never resolve a tie
  by arrival order, a vote count below threshold or a new counter.

**Reconciliation.** While no file is established in an open
dispute suspend the chain and dependent use. For a double
proposal with **two possible choices**,
prove the split from both signed proposals and all remaining
histories as above.
Use this basis even if one or both quorums become known. Require
no vote or cooperation by the excluded proposer. For a conflict
without a double proposal require both selection proofs and
complete voting histories. In either case reconcile only two valid
assemblies of the same approved payload. A possibility alone
cannot authorize a file.

1. For the disputed position under the pinned mandate, exclude
   proved equivocators and false reporters without reducing the
   threshold. Take one durable signed closure per remaining
   predecessor seat, with its complete history and highest round
   reached. Use the same closure on retry. Close through the
   greatest round reached, including all disputed rounds. Require
   all remaining voters to enforce this fence. Late evidence of
   a vote within the fence cannot change its number.
   Include every exclusion signature and its exact record
   or proof of its absence. Count matching signatures across
   closures even if the assembled record was never delivered.
   Test whether the excluded seats' possible signatures could
   complete the ordinary quorum on that same record. A possible
   quorum constrains recovery to that file but cannot complete
   the link. Verify the actual quorum before relying on an
   exclusion. Never erase the signatures of an excluded seat.
2. Close both old branches to further staging statements and
   activation at every site designated **for this position**.
   Both assemblies pin the same incoming [site map](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file).
   Require all its sites even if disconnected or removed later,
   subject only to the single lost site rule below.
   After fencing all writers require one durable signed closure
   per site, replayed exactly. Verify the pinned site key, closure
   purpose and complete duties against the approved common target
   even when neither selection proof is available. Include both
   the site's accepted floor and its staging history for this
   position. Prove each absence explicitly. Recover every issued
   statement even on reply loss. A missing closure, conflicting
   closures or uncertain history at a required site keeps the
   dispute open. A competing staging signature is distinct from
   a second signed closure.

   For one proved lost site under F017 require all **other**
   closures. Carry the loss evidence in the common record.
   Do not infer an empty floor or an absent signature for the
   lost site. For each file supported by all the other sites,
   count the lost site as a possible final signer. Preserve
   that file as a constraint even if no party knows its successor.
   A possibility supplies no signature and gives no activation.
   Keep every known pin. If the evidence leaves both files
   possible, withhold a conflicting choice until resolved.
   Without proved loss a missing required closure still blocks
   an unsettled position. Distinguish the old front replaced
   in both files from a site appointed here and later lost.

   If both files replace L by M here, prove L excluded and
   require M's closure. L has no duty for this position. Require
   no closure from L for it. Preserve all known pins, including
   L's, and the complete history of every earlier position.
   Replacing a site cannot discharge a duty it held at the
   position under dispute.

   For each file check the statements against all duties of its
   incoming assignments. Count a complete matching set as an
   accepted pin even if no office started or collected the set.
   A node outside those assignments could already have used it
   as a link to a later file. No survey of ordinary nodes is
   required. A partial set alone has no such effect. Include
   statements recovered separately as well as those in the
   closures. When one site attested both files, count it once
   for each, never twice for one. For nonacceptance require
   every available floor to exclude acceptance, all required
   closures and no possible full comparison even crediting the
   lost site and any possible exclusion. Preserve every actual
   pin independently.
   A resolution preserving a full first set does not supersede
   that set. Reject attempts to replace an established file.
   Apply the
   [startup rules](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
   at each node.
3. Derive one record for this dispute from the position, mandate,
   last fenced round, two file digests, exclusions, all seat
   closures with exclusion histories, and all required site
   closures with their statement histories. Include any proved
   loss and the resulting constraints.
   Order files by digest and the sets by role and stable ID.
   Verify all evidence under its original authority. Bind statement
   contents once. Proof variants, reply order and an excluded
   proposer's withheld vote cannot create a different record.
   Preserve original evidence separately.
   No assembler chooses a subset. Reject incomplete or conflicting
   records. Before promising or voting durably bind the record
   to this dispute and position.
   Never sign under a competing record, including after restore.
   A disputed record cannot support further voting. Recheck
   all evidence under F016 before voting or activation. A late
   statement cannot rewrite the closures or create a new record.
   If it completes a set, enforce that pin even against a pending
   vote.
   Withhold any incompatible resolution. Never discard an earlier
   recovery vote to force agreement.

**Reconciliation takes precedence over ordinary carry.** Retain
the fenced votes as evidence. They no longer constrain proposals
by their round numbers. Bind the common record to each promise,
proposal and vote in every recovery round. Continue the same
position, proposer rotation, increasing round numbers and
ordinary quorum. With just one accepted file or one binding
possibility under F017 require that file in every proposal.
Only with proved nonacceptance everywhere and no such constraint
may the quorum choose between the disputed assemblies of the
same approved payload.
In either case apply the highest-vote rule only to votes **after**
the fence under this record. If a round stalls, retain the record
and carry forward those votes in the usual way. Neither timeout
nor a new proposer can reset the fence. Verify the resolution with
the chain. Even a previously hidden quorum for the other file
inside the fence remains historical evidence only. Replaying a
resolved branch cannot reopen that dispute or install the loser.
A newly discovered prior **acceptance** binds the file. If it
conflicts with another accepted file, suspend the chain. Never
erase such a pin. Count a conflicting statement toward its own
file even if a closure denied it.
With only one file established keep it even on a late conflicting
closure. Until a file is established, conflicting closures block
the common record. Two different accepted pins have **no recovery
in r2**. Never repin, use D2 to resolve a fork or settle competing
approved payloads by an assembly vote.

**Verification.** Supply the choice and quorum votes with the
offline chain from the pinned Genesis. Verify each r2 step,
including the prior mandate, distinct eligible voters, purpose,
round, common proposal digest and raw digest at lineage after
pack approval. Guardians retain the supporting round records
and disclose them for dispute review. An ordinary reader relies
on their attestation.
A missing choice gives `missing-proof`. A choice for a different
file gives `lineage`. Never admit either input. Check each other
proof against its own bytes. Preserve the choice and accepted
floor together at startup. Verify them independently on restore.
Require [F017 evidence](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
for each non-Genesis r2 position, including all locally skipped
steps. Before attesting a successor check the full history through
its predecessor. Repeat at signed import, first startup and
restore. A later set cannot fill an earlier gap. Defer on missing
proof without advancing the floor. Retain the chain evidence.
Check each position under its own incoming keys and duties.
Neither prior startup nor a live response from a former site
is required. An ordinary node may check the sets offline.
Verify known resolutions. Reuse an intact first set for the
same file. After reconciliation without a full first set,
require a complete second set for activation. A step relying
on exclusion remains inactive.
Offices and appointed sites retain their current evidence checks.
A later urgent change must follow the chosen file. Protective
stops need no new pack.

P105-004 exercises assembly and rounds, P105-006 admission and
restore, and P105-019 repeats [NR02/04/09/11](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests)
with real validators.

##### P105-019 offline measurements {#nymosium-measurements}

Use the [P076-048 revision 1 limits](076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence)
and NR09. Measure the complete signed J bundles for Genesis,
the AP02 successor and the N16 emergency and recovery variants.
Use identical offline inputs in the ceremony CLI and loader, including
restore. Record the fixture and tool revisions, input digests and
the observed value, limit and remaining margin for each dimension.

For proposed r2 label every run by selected profile and view
digest. Measure fresh r4, transition and restored history under
the same budgets as r1. Include all required predecessor proofs.
Measure both recovery paths separately. For D1 plus D2 charge
both statements, evidence closing the first proposal and both
retirements. Before D1 compare that bounded correction plan with
the direct plan. Report each limit and margin separately. Repeat
on actual inputs without granting the repair any extra allowance.
Include every selection proof in the chain and total plans.
Three dual votes add six component checks per step. Add one
[site statement](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
per installation **at each r2 step** on the startup path,
with eight or ten component checks per set in the two
dual-signature fixtures. For one lost site replace its two
component checks by six for three dual exclusion signatures.
Charge loss evidence separately. Include every supplied phase
and each required site closure in a dispute. Report key control
evidence at its own stage. Charge extra votes and any required
recovery evidence too. Bound the history
and work for a disputed transition before verification. Defer
on unknown bounds. Refuse an excess without truncating proofs.
Charge any policy dependencies under NR09 in their actual contexts.
Review both [registry arrangements](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command).
At G4 check the pinned operator, control of both keys, recovery
and issuer reporting arrangements. Never require a live order
query for offline admission. Measure the service path separately.
For ordinary succession report the supported history under
the [combined limits](105-swarm-genesis-founding-ceremony/root-pack-integration.md#budgets)
and the remaining capacity with each intermediate comparison.
Do not infer a chain length from the J allowance alone.
Repeat NR09 at 256 and 257 with the actual proof graph in each
authority context.
Do not infer fit from the unchanged four references or reuse
the r1 margin. Supply the distinct reports to RC08–RC10.

- Count uncompressed bytes including the manifest before deduplication,
  charged objects and bytes per root target.
- Record the longest dependency path, maximum JSON nesting and
  [planned component signature checks](076-federation-identity-and-network-selector/nymosium-policy-references.md#signature-budget).
  Compute the margin from the plan. Count attempts, including failures,
  only to assert that execution stays within it. Compare NR09/NR10
  refusal codes with invalid pack approval at 256 checks and on
  the first plan exceeding that limit.
- Test each limit at the bound and one unit over, holding the others
  within bounds. Compare both readers' accounting and decisions.
  The budget check must allow equality and refuse excess before use.
  If a valid signed input cannot hit an exact boundary, exercise the
  same counter directly and label that result separately. Keep the
  complete signed measurements in the report.

Keep the four references in the signed pack size measurement.
Report external material separately. Supply the report and reproducible
fixtures to P105-016 before D9. Missing measurements, inconsistent
accounting or an overrun on a required positive fixture block closure
of P105-019. Record the failure and resolve it before rerunning.
Changing a limit requires a new P076-048 design revision.

#### P105-014 acceptance for pack size {#pack-size-acceptance}

Use the P105-005 evidence shapes and the [P104-019 byte budget](104-post-quantum-cryptographic-migration.md#root-pack-byte-budget). In a
root-only baseline, each Guardian contributes one bare strong-suite
signature. In the dual-role case, the same strong CID appears in a bare
record and a C1 wrapper. In the mixed case, a separate user-suite
custodian supplies C1 alongside strong root authorizations. Give that
custodian two new non-root assignments to exercise one C1 proof and two
carried descriptors. Preserve all required quorums and suite floors.

| Owner and path | Acceptance |
| :--- | :--- |
| P105-014, Python ceremony and genesis host | Record descriptor occurrences, bare records and C1 wrappers by suite, the lengths of `M` and the draft with `signatures: []`, the predicted and actual file length and the raw pack digest. Assemble identical bytes from the same detached inputs in §6 order. Identify the last fitting and first overflowing composition for the declared fixture profile. |
| P104-019, byte boundary | At the common inclusive limit of 1,048,576 B, accept signed packs at 1,048,575 and 1,048,576 B. Refuse 1,048,577 B for size. Adjust an admitted signed field within its schema bounds and re-sign each variant. Generate the oversized input independently for reader tests. Strict assembly preserves any prior output and standalone verification refuses the supplied file. Also give readers the accepted at-limit file with one trailing space. This tests the original-byte limit before canonicalization. |
| P104-019 with P105-006, startup and recovery | Start the daemon on each accepted pack in a fresh data directory with the proper genesis pin or verified chain. Recover those exact bytes through `profile-recovery recover-federation-root` with the operator's independent raw-byte pin, archived floor and any retained head. Finish profile recovery and start the recovered profile at that digest. Test each oversize input with its own correct pin and otherwise valid lineage. Refusal at either path preserves any prior active root, version/digest floor and reviewed recovery head. |

Use independent directories or restore sessions for alternative packs of the
same version, so the version floor and pin identify the intended fixture.
The byte-boundary cases test the reader limit independently of roster size.
Report the largest supported composition together with its field bounds,
applicable circle limits and measured headroom.

| ID | Task | Status | Depends on | Acceptance / owners |
|---|---|---|---|---|
| P105-001 | Freeze genesis ceremony artifacts | todo | P076-040 | Schemas for `federation-genesis-invitation.v1`, `federation-guardian-enrollment.v1`, manifest additions (`genesis-ceremony-id`, `invitation-digest`, filled `custodians[]`) and the transcript; composite enrollment proof; enrollment signing domain; drop-dispatch table as data; golden vectors |
| P105-002 | Profile slug and workspace contract | todo | — | Exact selector with RP03 refusal vectors, including selectors that previously normalized to the same slug; marker-based resume; refusal of nested and foreign directories; workspace layout |
| P105-003 | Canonical assembled-pack bytes in the tool | in-progress (ASCII preimages) | — | The ASCII-profile checkpoint in Node `fedf4ee2ff0f` reads the same [fixture](../../schemas/golden/genesis-ascii-jcs.v1.json) in Rust and Python. It passed 116 Rust and 42 Python tests. `assemble` writes identical bytes from permuted detached inputs under the §6 order (P104 R2). Include a pair of valid CIDs whose ASCII and binary orders differ, and one CID in both classes. `verify` reports the payload and pack digests. Compare exact unsigned bytes, signed-pack bytes and both digests in the Python CLI and Rust loader on one shared fixture. Cover reordered members, escaped ASCII and U+007F in an admitted string. Run RP01–RP03 in both readers. Admit Unicode only at the three presentation leaves. Check the same bytes at the signer boundary. Preserve historical packs and the digest-pinned fixture. |
| P105-004 | Continuity rule in tooling | todo | P105-003; P105-005 | Sign and export C1 for the displayed assignments. Run the [C1 and quorum fixtures](#custody-consent-acceptance) through strict assembly and verification in genesis and predecessor modes. Supply the predecessor review path for SJ02–SJ03. Enforce C4 in `root-draft-from-roster` for org roots. Exercise planned rotation, emergency removal and unreachable thresholds. Supply strict assembly and the shared G4 projection to [RC03–RC05](#combined-acceptance) with separate C5 and service proofs. For proposed P076-048 r2 test a predecessor exclusion quorum separately from selection. Supply [two assemblies of one payload](#nymosium-file) and exercise ordinary Guardian selection rounds after assembly, including proposer loss, a silent double proposer with one or two possible choices and a single reconciliation record across arrival orders. Include every closure required at the disputed position and distinguish a partial comparison from a complete set without startup. Supply late conflicting votes and site evidence for F016. Under F017 withhold attestation of a successor through a missing earlier set. |
| P105-005 | Common root fields, C1 consent, `document-index` and `agora-authority` in revised v1 | in-progress (design candidate 2 and signed examples) | P105-002/003 (input rules), P076-BRAND-001, P076-043/044 (joint shapes), [P076-046](076-federation-identity-and-network-selector.md#distributed-bootstrap) (directory shape); [P076-048 r1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1) (frozen Nymosium design); P104-020 (record profile) | Check the [common candidate](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#acceptance) through Schema Gate, the Node mirror and both reader libraries. Deliver the common RP01–RP10 results and downstream fixtures before integration. Keep deployment gated on P105-016. Require 1–8 entries in `endpoints[]` on each directory, including singletons. Reject flat and mixed entries. Deliver `genesis-ceremony-id`, typed `documents`, `previous-pack-digest`, slug-form `federation-id`, the [org rule collection](#custody-purpose-revision) and the [two evidence shapes and fixtures](#custody-consent-acceptance) under D9/D20. Encode the §3 D9 integer bounds in the revised schema and its mirror. On standalone pack parsing in the CLI and the loader, accept pack version `9007199254740991` and refuse `9007199254740992`. Include the detached [time-receipt vectors](#root-signing-time-acceptance), its canonical signing bytes and pinned witness descriptor for P105-004 and P105-006. Reuse the P076-043 packs with and without extensions for [Guardian review](#extension-review-acceptance). Exercise the index fixtures, a root-only org, root plus Agora and root plus Agora plus the Messaging pair. Exercise both [Agora modes](#agora-custody-rule). Refuse a duplicate or unknown purpose, an unpaired Messaging rule, an empty namespace scope, a nonpositive TTL or an unreachable threshold. Changing only a namespace or TTL invalidates the original pack signatures. Encode the [four closed references](076-federation-identity-and-network-selector/nymosium-policy-references.md#references) in both schemas. Exercise NR01 in both readers and supply signed shape fixtures with and without the set for P112-003, P113-003 and P105-019. These fixtures alone confer no policy authority. Supply the signed fixtures to P105-010, P106-002, P107-001, P104-024 and P076-042. |
| P105-006 | Loader continuity enforcement | todo | P105-005 | Before implementing admission, model in Lean the retention of the last accepted root after an invalid successor and the reachability of a valid successor. Compare both traces with the production Rust transition. Retain the authenticated predecessor, verify the link and run the [C1/C2/C3 fixtures](#custody-consent-acceptance) through startup and restore under their existing pin and version checks. Refuse a link-less pack on a bound data-dir. Exercise the D12 signature and operator paths. Refuse `decision-bundle` and community rotation while disabled. P107-009 owns positive C2′ independently of D9. On fresh installation check the chain to pinned genesis, or report D11 unverified continuity and re-evaluate the assignment difference when the chain arrives. Model the [P076-048 handover](076-federation-identity-and-network-selector/nymosium-policy-references.md#transitions) with explicit validator outcomes. Exercise interruption, missing evidence and older backups in NR11. Supply retained history and the restore path for SJ08. P105-019 reruns startup and restore with the actual validators. For the r2 proposal retain the independently admitted profile with the floor on restore. First exercise continuity with explicit validator results. Under r2 compare the [selected file](#nymosium-file) on first contact, import, startup and restore. Refuse a link through a different assembly. Verify the prior selection mandate and the pre-start digest comparison against incoming assignments. Verify the site keys, purposes and all duties at each position. Require F017 for each historical gap. Verify a single exclusion for succession only. Repeat offline startup outside the offices with one silent front. Replay partial and complete rival sets under F016. Reject known superseded evidence at first contact and on restore, including a late quorum inside a resolved fence. |
| P105-007 | `federation-genesis-core` and genesis host | todo | P105-001; P105-002; P105-003 | Pure core with shared vectors; offline host with identity, signing, workspace and installation owners only; root admission shared with the loader; no network, launcher service or operator-binding publication |
| P105-008 | Genesis wizard UI | todo | P105-007; P105-014; P105-019 | `orbiplex-node-control.py genesis`; Node UI genesis routes; Node Desktop genesis window with file drop verified; screens G0–G9; resumption; abort; EN/PL texts; keyboard and screen-reader access; G5 typed check of sixteen characters; G4 rendering of the P107 powers summary and [localized Ulysses pact review cases](#ulysses-pact-review). Compare the displayed successor rule, cutoff, witness fingerprint and clock-error bound with the signed fields for packs with and without a founding window. Run the [Nymosium review](#nymosium-review) with P105-019 fixtures. Run the [G4/G5 extension review cases](#extension-review-acceptance) with the P105-005 fixtures. |
| P105-009 | Backup verification | todo | P105-007; P105-014 | Profile digest manifest; verification from each medium; software recovery-phrase checks and guidance on printed copies and passphrase separation; hardware recovery capability reported for a supported backend; self-revocation signed at G9 and verified from each medium (P107 D30) |
| P105-010 | Document bundles and document index | todo | P105-005 | Deliver `federation-document-bundle.v1` and `federation-document-index.v1`. Freeze the complete bundle projection and signed HTTPS and [typed locators](#dns-independent-documents) with offline vectors. Accept an index meeting the effective `document-index` quorum and suite. Refuse two policies offering an index rule, an absent or suspended rule, one eligible signer repeated to meet quorum, a root-only signer set, a retired index roster and a locator changed after signing. Check monotonic versions, every anchored role against the effective root and fetched bytes against their digest. Exercise a charter-only root and two communities sharing one root. Verify that even a valid index or a changed anchor leaves each community's adoption to its own act. |
| P105-011 | Index and org-act transport | todo | P105-010; P025 | P025 entry type for signed org acts (index, P107 bundles); homepage and mirror fallback; delivery through AD, INAC and contact attachments; verification independent of the channel (D13) |
| P105-012 | Coordinator mode | deferred | P105-008; D14 | Invitation authoring, enrollment intake, explicit roster confirmation, draft and manifest generation |
| P105-014 | Guardian composite suite and signed pack size | in-progress (software custody qualified) | P104-008 (Genesis derivation slice); P104-012; P104-020; P105-005 (pack-size fixtures) | The offline trial in Node `16228fdb1c18` exercises [software custody](#software-custody) through the Python CLI and pinned Rust helper. OpenSSL independently verifies the enrollment, root and C1 signatures, including a fresh signature after phrase recovery into a separate profile. Wrong passphrase, wrong CID, wrong domain and changed envelope material produce no signature. The custody qualification passed 43 Python, 3 standalone Rust and 23 identity regression tests. Node `85f2d18c8750` reuses the proof format and repeats the custody trial with 45 Python and 3 standalone Rust tests. Its separate P104-020 run verifies the assembled enrollment, root and C1 records in both directions. The [2026-11-29 branch review](104-post-quantum-cryptographic-migration.md#fed-crypto-review-20261129) repeated all 45 Python and 3 standalone helper tests at Node `3e8e36bf2920`. Noncanonical input or a family projection that changes the supplied bytes is refused before the helper opens the encrypted profile. Hardware, host wiring and measured pack capacity remain open. Under R5, use a 256-bit test entropy input and its 24-word BIP39 encoding to reproduce the same software Guardian descriptor in the genesis host and Python tool. Exercise create, lock, reopen, sign and phrase recovery with the versioned software key format, reject a wrong unlock secret and a 12-word Guardian phrase, and distinguish a hardware key reference and its recovery terms. Under R2, verify both components of a dual-role Guardian's root authorization and C1 consent in their respective domains. Refuse duplicates within either class and count only the root authorization toward quorum. Measure signing time and deliver the signed [pack-size fixtures](#pack-size-acceptance), counts, lengths and pins to P104-019 for startup and archive restore. Measure the signed [SJ10 composition](076-federation-identity-and-network-selector/service-evidence-integration.md#limits) with nested signatures, retained withdrawals and SE10 reserve. Keep the P076-051 external budget separate. Hand complete sizes to P104-019. Repeat on the [RC10 composition](105-swarm-genesis-founding-ceremony/root-pack-integration.md#budgets) and deliver the root report independently of hardware trials. |
| P105-015 | Coordinator presets for Guardian powers | todo | P107-002 | `--powers technical|intervention|<file>` in `root-draft-from-roster`; refusal below P107 class minima; vectors |
| P105-013 | Documentation and charter alignment | todo | P105-004 | Ceremony HOWTO (EN/PL) gains the genesis path, mesh exchange and C1–C4; `DIA-ROOT-001` amendment proposal for §6–7; glossary entry for *Key Guardian* versus *custodian* |
| P105-016 | [Verify the combined root before D9](#combined-acceptance) | todo | P105-004, P105-005, P105-006, P105-017, P105-019, P076-051, P076-052, P054-14 (RP08), P106-002, P107-001, P107-003/004 (C5), P105-014 and P104-019 (root measurements) | Pass [RC01–RC10](105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance) with the signed minimal and all-purpose controls. Join RP01–RP10, [SJ01–SJ10](076-federation-identity-and-network-selector/service-evidence-integration.md#handoff) with P076-049 r3 SE01–SE10, OA01–OA10 and the [SI01–SI10 manifest](076-federation-identity-and-network-selector/service-evidence-implementation.md#case-manifest), and P105-019 NR01–NR11. Trace each isolated input to its verified replacement. Replay candidate 2 signed ranges, owner commits, nested member controls and cross-reader partials. Repeat on the combined schema, mirror, ceremony CLI, G4 projection, loader and restore. Verify purpose selection, C1–C5, explicit null, independent org and P107-014 voting, timed handoff, withdrawal, one weight across aliases and independent policy activation. Require measured SE10 reserve, SJ10, [NR09](#nymosium-measurements) and combined limits. Retain the [replay evidence](105-swarm-genesis-founding-ceremony/root-pack-integration.md#handoff) for coordinated schema, readers, bundled pack and pin replacement. |
| P105-017 | Integrate the federation's schema endorsement mandate into Genesis | todo | P105-005; [P076-045](076-federation-identity-and-network-selector.md#artifact-definition-mandate) | Complete P076-045 and run the [CLI and offline acceptance](#artifact-schema-mandate-acceptance) with its fixtures. Supply both the minimal pack and the pack carrying the mandate to P105-016. |
| P105-018 | Retrieve normative texts through Agora and Artifact Delivery | deferred | P105-010, P104-023 vectors, P035, P042 / S017, S023 | Specify the shared content profile, bind both readers to one verifier and pass [DR01–04](#document-retrieval-acceptance). P105-011 carries the index. [P110-007](110-dns-independent-federation-bootstrap.md#document-retrieval) covers live DNS-free retrieval. |
| P105-019 | Review Nymosium mandates and measure offline evidence | todo | P076-048 r1, P105-004, P105-005, P105-006, P112-003, P113-003 | Assemble signed test packs from the [shared inputs](076-federation-identity-and-network-selector/nymosium-policy-references.md#handoff). Run [offline review](#nymosium-review) and the applicable NR01–NR11 checks with N01/N16 and AP01–AP02. Compare stage-specific decisions, reason and remaining authority in CLI, G4 projection, loader and restore. Use predecessor mode outside the Genesis wizard. Verify the independent r3 view and r4 marker continuity, clocks and disjoint inputs across successors. Deliver the [NR09 measurement report](#nymosium-measurements) for each J limit and required variant to P105-016. Supply the same fixtures and projection to P105-008, P105-016 and P113-004. Repeat with the [joint chain](105-swarm-genesis-founding-ceremony/root-pack-integration.md#chain) for RC08–RC10 without charging service-only inputs to J. For the r2 proposal repeat [NR01–NR11](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests) and report separate r4 measurements, including staged grant checks and the [NR09 costs of both recovery paths](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests), with joint J1 signatures, explicit late skip authority and retirement evidence. Compare [empty epochs under continuous and resumed service](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests) and [late starts, returns and succession](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests). Distinguish the planned controls from terminal heads, proofs of exclusion and live writer checks at recovery. Repeat [the two preconditions and file controls](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests) with RC08–RC10. Report the direct and corrective budgets before D1 and the actual costs at admission, including selection votes, site statements, reconciliation and the independent P015 order evidence at their respective stages. Repeat with four and five sites, including each intermediate comparison, single exclusion, loss and recovery evidence on first startup and restore. |
