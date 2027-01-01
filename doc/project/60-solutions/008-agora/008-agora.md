# Orbiplex Agora

`Orbiplex Agora` is a Node-attached solution component that provides a
**topic-addressed, content-addressed, signature-verified record relay** and
shared record substrate for the swarm. It is the common ground under multiple
existing record families — resource opinions, comments, whisper signals,
seed-directory announcements, federated offer listings — that today each
invent their own bespoke store.

Agora does not own the meaning of any particular record kind. It owns the
envelope, the topic shape, the canonicalization rules, the signature domain,
the content addressing, and the ingest/query/subscribe surface. Per-kind
semantics (what a `resource-opinion.v1` *means*, what a `plain-comment.v1`
answers) live in their own proposals and schemas and travel as
`content/schema` + `content` inside the Agora envelope.

The v1 deployment attaches as a supervised `channel_json` middleware service and
retains an independently authenticated product relay API on loopback. Clients
discover relay capability through the Node host under capability id `agora.relay`;
the product listener is not a middleware executor endpoint.

Hard-MVP closure note: the public record relay, content addressing,
signature verification, local store, subject index, SSE subscription,
Matrix-backed relay, Agora Vault, daemon supervision, and Story-008 resource
opinion path are implemented in the reference Node runtime. Aggregate status
surfaces and hot-path optimizations remain product-layer or scale-driven
extensions; they are not prerequisites for the hard-MVP Agora deployment.

Agora also exposes a separate **Agora Vault** surface for encrypted opaque
artifacts. Vault entries are not ordinary `agora-record.v1` records: they do
not publish author, participant, nym, topic, or domain metadata. The public
outer shape is `agora-vault-entry.v1`; it exposes only opaque artifact ids and
the cryptographic envelope. Scoped list/get/delete are controlled by
`agora-vault@v1` authority over an opaque `vault/subject`.

## Public history snapshots (2026-12-26)

[P035 revision 2](../../40-proposals/035-agora-topic-addressed-record-relay.md#bounded-public-snapshots)
assigns the local history owner the time index, visibility markers, loss facts,
plans and final release barrier. SQLite and the local Matrix projection share
this owner. The memory reference starts a new generation on restart.
The authenticated loopback API computes a complete cut separately from the
guarantee against late arrivals. Export needs its own grant and P104-013
signer. Historical topic permissions alone grant neither enumeration nor
export. The [local qualification](../../40-proposals/035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26)
covers P035-016 and P035-017 on the opt-in port. A test signer exercised
portable export. New production exports refuse until P104-013.

## Purpose

The component is responsible for the solution-level execution path of:

- accepting signed `agora-record.v1` envelopes from local authors (host signer
  binding the author's primary participant key),
- validating envelope structure, content-schema conformance, topic ACLs,
  content-addressing, and signature domain,
- persisting accepted records in a local-first backend,
- serving record-by-id, topic listing, subject-index (`record/about`)
  listing, and SSE subscription surfaces,
- federating over a Matrix-based relay transport for canonical / cache / origin
  relay roles,
- honoring per-topic retention policy with a periodic sweep,
- being discoverable through the node's capability-routing surface under a
  uniform capability id (`agora.relay`), with optional `agora.relay` capability
  passport for federation discoverability.

Public contract artifacts:

- `doc/project/60-solutions/008-agora/agora-record-relay.v1.openapi.yaml` is
  a legacy test/reference fixture for the pre-P068 standalone Agora HTTP
  surface. Canonical OpenAPI projection is daemon-owned and served through
  `GET /v1/openapi.json`.
- `agora-vault-entry.v1` and `agora-vault-ref.v1` define the generic encrypted
  artifact vault and its sealed recovery reference.
- `doc/project/60-solutions/008-agora/008-agora-backlog.md` is the granular
  solution-local implementation backlog for P-items that are too detailed for
  this overview.

## Agora Vault

Agora Vault is the encrypted-artifact sibling of the public Agora record
relay. It is used when a component needs durable, admission-controlled storage
and lookup by an opaque artifact id, but ordinary `agora-record.v1` would leak
too much by design: author identity, participant or nym ids, topic keys, and
domain metadata.

Vault entries are schema-gated as `agora-vault-entry.v1`. The outer entry is
intentionally small and may expose only:

- `vault-entry/id`;
- opaque `artifact/id`;
- generic `artifact/kind`;
- encryption envelope metadata;
- ciphertext.

The encrypted payload contains the artifact itself and all domain metadata.
Agora MUST reject a vault entry that is not valid JSON, does not validate
against `agora-vault-entry.v1`, contains plaintext payload fields, lacks
ciphertext, or lacks at least one key envelope. The runtime currently accepts
`xchacha20-poly1305` entries and validates the envelope at ingest and export
boundaries. The historical MVP recorded-message writer emitted `key-wrap =
"dev-key-commitment"`; that value is a non-recoverable development custody
commitment to the discarded symmetric key, not recipient key wrapping. The V1
schema names `x25519-hkdf-sha256+xchacha20-poly1305` as a possible recoverable
wrap, but no authentic entry or KDF/AAD contract for it has been found.
P104-006 uses the separately versioned
`x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1` wrap for new entries. Its selected KEM is X-Wing. The HKDF in the wrap
name derives the envelope key from the KEM output and the authenticated
context. P104-003 and P104-008 own the [suite freeze criteria](../../40-proposals/104-post-quantum-cryptographic-migration.md#xwing-freeze).
Live acceptance of the X25519-only wrap ends at the dated cutoff. An authorized
operator may still recover and re-seal a stored entry locally while the necessary keys exist,
including after that cutoff. See [P104 R6](../../40-proposals/104-post-quantum-cryptographic-migration.md#review-decisions-r1-r7).

The former V1 recorded-message writer discarded the content key and emitted only
`dev-key-commitment`. As of 2026-12-03, the repository and owner archive
reviews have found no retained X25519-wrapped V1 entry or exact KDF/AAD
contract for one. The original Node writer commit `eb6ba9068` names X25519
wrapping as future work and emits only a digest of the discarded key. The
schema's permitted value alone is not evidence that a recoverable V1 entry was
produced. A V1 reader needs authentic historical bytes and their exact
contract before it can claim compatibility. This conditional V1 reader gate
does not block the separately versioned V2 recording path. P104-006 requires
an explicit non-recoverable outcome for the known commitment.
Since the 2026-12-03 P104-006 runtime change, ordinary Messaging no longer
constructs that entry. Both legacy Agora HTTP PUT routes reject a new
`dev-key-commitment` entry with `422 new-dev-key-commitment-write-refused`.
Stored historical entries remain readable as ciphertext and retain the
explicit non-recoverable outcome. The schema still accepts their bytes for
historical validation; this does not authorize a new write.

The public lookup surface is:

- `GET /v1/agora/vault-artifacts/{artifact_id}`.

It returns ciphertext-bearing entries for the opaque artifact id and reports
the public metadata class as `artifact/id`, `artifact/kind`, `vault-entry/id`,
`encryption`, and `ciphertext`. It MUST NOT return `vault/subject`,
participant ids, nym ids, author ids, topic keys, or plaintext payload
metadata. The reference service filters public lookup entries to that public
field set even though ingress schema validation already rejects known
identity/topic metadata keys.

**Public v1 pages.** The optional `limit` is a positive decimal integer
bounded by the lesser of 10 and the configured query ceiling. Omission
selects that ceiling. The service orders live entries by descending storage
time and breaks ties by a descending opaque per-write token. A full page
includes `next_cursor` only if a further live entry exists. Supply it as
`cursor` on the same artifact to resume strictly after the last result.
The last page omits this field, even when full. The cursor carries neither
a subject nor a timestamp. It is an unpadded base64url encoding of 16 bytes.
It provides no access to scoped operations.

Each page observes one read transaction. A soft deletion hides the entry
and preserves its position for continuation across restart. A replacement
PUT assigns a fresh token. If it replaces the boundary, restart from page
one. Invalid, stale or cross-artifact cursors, invalid limits, duplicate
parameters and unknown parameters return HTTP 400. Concurrent updates
can change the result between pages. Only a stable set permits a claim of
complete enumeration.

Scoped vault operations are:

- `POST /v1/agora/vaults/{vault_subject}/artifacts`;
- `GET /v1/agora/vaults/{vault_subject}/artifacts`;
- `GET /v1/agora/vaults/{vault_subject}/artifacts/{artifact_id}`;
- `DELETE /v1/agora/vaults/{vault_subject}/artifacts/{artifact_id}`.

`vault_subject` is opaque and currently must use the `agora-vault:` prefix
with safe id characters. In the supervised local runtime these endpoints are
gated by the Agora client token. Remote/provider deployments bind the same
semantic operations to the `agora-vault@v1` capability/passport profile,
scoped to the opaque `vault/subject` and allowed operations.

The supervised service also exposes daemon-dispatchable host capability
handlers:

- `agora.vault.put`;
- `agora.vault.list`;
- `agora.vault.get`;
- `agora.vault.delete`.

The reference implementation stores entries in `agora-vault.v1.sqlite` with
`(vault_subject, artifact_id)` as the scoped uniqueness boundary. Deletion is a
soft delete: scoped get/list and public lookup ignore deleted entries. The
same `artifact/id` may exist under more than one `vault_subject`; scoped
list/get/delete remains subject-bound, while public lookup by artifact id may
return ciphertext entries from every non-deleted matching subject without
revealing those subjects.

The public HTTP lookup above reads the v1 store. In the current
implementation a [private v2 PUT](#vault-entry-v2) creates no public
entry. Knowing its opaque artifact address alone gives no authority
to read another partition. See [private recording grants](#private-vault-grants).

Two private owner partitions can each store a different first version
at the same address. Each has its own content anchor, version chain and
storage charge. A scoped GET for an absent version returns `NotFound`
even if another partition holds that version. The
[hosted restart check](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-recording-partitions)
also covers exact PUT retries and the empty v1 projection.

Recovery metadata is not stored in public Agora records. A node that needs to
recover vault access seals `agora-vault-ref.v1` records into the Pseudonym
Vault. Those refs bind a recovered participant or nym context to the opaque
provider, `vault/subject`, capability references, and allowed artifact kinds.
Possession of only a public participant id is not sufficient for list/get/delete.
Recovery requires restored key or recovery material that can open the sealed
vault reference.

Recorded messaging V2 is the first recoverable profile using Agora Vault.
The daemon prepares the encrypted entry under the current private authority;
Messaging retains its exact bytes and decision, then submits to the private
provider with bounded retry and reconciliation. Message delivery remains
best effort and is not rolled back by a Vault failure. Messaging exposes
`vault.pending`, `vault.stored` and typed failure states. A historical V1
job using `dev-key-commitment` is terminalized without a new PUT.

### Private provider authority {#private-provider-authority}

P104-004 and the [P059 recovery contract](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recovery-authority)
assign private line authority and private vault authority to this provider
when both resources are admitted in its auditable scope. The provider
pins two separate ceremonial owner keys for the ordinary owner. It
adopts the S014 separation of proof, scope, trust and freshness.
A shared delegation law applies to the line writer and the vault
operator. The provider accepts the appropriate proof for each owner
and scope. It issues a short-lived passport bound to the vault
delegate's key, generation, audience and allowed operations.

For every operation, resolve the exact delegation, verify holder proof,
bind the request to the audience, resource, action and prepared bytes,
then check the current generation, cut facts and validity interval
`[not-before, not-after)` on the provider's observed clock. A vault
grant further narrows private vault operations. A valid passport with
a stale delegation is refused. Provider-private device references
belong to an authenticated authority set and are unique within this
provider. The owner authorizes cutover with both relevant ceremonial
proofs bound to the current authority revision. A grantee's ceremony
uses its own owner proof and device reference.

The [hosted issued-passport probe](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-unreadable-head-and-issued-passport)
verified the same in-window passport before and after the cut.
After the provider restarted, all four operations withheld effects.
The entry and tombstone counts were unchanged.

Store the cut fact and its updated authority projection atomically.
Authenticate and recheck pending writes at commit, in the same
transaction as the provider effect. Recheck private reads and passport
refresh at their authorization point, including each requested page.
After restart, apply the same durable cut facts before accepting new
effects. Bytes released by a read authorized before the cut can
already be in the caller's possession. An authorization refusal has no
effect. If the response is lost, the caller reconciles against current
authority and the exact committed operation before retry. The provider
issues positive confirmation only after durable commit. A stale cut
request cannot overwrite the current authority revision.

M1 supplies the closed records and wire profiles for these operations.
The provider contract distinguishes admission, cryptographic proof
verification, current authorization and the resulting storage effect.


An enrolled caller supplies its two device descriptors through the
[P059 ceremony](../../40-proposals/059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication).
The admitted descriptors enter the provider's local registry before
the caller can confirm them through the private authority query.
The caller publishes only its opaque capsule. Admission and limits
remain responsibilities of the provider.

### Private Vault passport issuance {#private-vault-passport}

The provider operator binds exactly one owner partition to an
admitted recovery line using `recovery-line bind-vault --data-dir DIR
--request FILE` while Agora is stopped. The owner-private
`agora-recovery-vault-partition.local.v1` request names
`provider/key/id`, the opaque `line/id`, the independently allocated
`vault/subject` and a nonempty unique set drawn from `put`, `list`,
`get` and `delete`. Subjects use `agora-vault:p059-v1-u` followed by
43 unpadded base64url characters encoding 32 bytes. A binding is
unique per provider subject and line. Admission charges one 4096-byte
metadata allowance and retries of the exact binding do not charge
again. A grantee uses a separately admitted read-only partition, with the
same passport format and independent device authority.

The holder sends
[`agora-vault-passport-request.v1`](../../../schemas/agora-vault-passport-request.v1.schema.json)
on the pinned private TLS listener. The signed request binds provider,
line, subject, current generation, holder key, nonce and deadline.
The ingress chooses the Vault delegate descriptor from the admitted
authority. The provider checks the current generation, same holder,
exact partition and validity inside the transaction used for the cut
and its monotone provider clock. The sealed response signer signs
[`agora-vault-passport.v1`](../../../schemas/agora-vault-passport.v1.schema.json)
after that check. Issue and refresh use the same proof and transaction.
A request permits at most 120 seconds, and a passport expires at the
earlier of that request deadline and the delegate's expiry. Replaying
the request cannot extend that upper bound.

At the deadline the provider refuses both use of the expired passport
and the expired issuance request. A fresh request from a still admitted
device may obtain a new passport in the same generation. It leaves the
original deadline unchanged. A definitive authorization refusal in
either transaction uses the [private transport refusal frame](#recovery-private-transport).
The transaction can still commit the provider clock floor. Storage
failure or failure to produce a reply leaves the outcome unknown.

The passport copies the provider-admitted operation set and binds
the exact signed request by digest. `passport/id` uses
`passport:capability:u` and the base64url SHA-256 of the JCS claims
before adding the identifier and proof. The client checks the
result against the exact request and the pinned provider. The wire
records are private, and carry neither a participant ID nor a nym ID.

The local client-token HTTP and host-capability routes refuse the entire
reserved subject namespace. The holder presents the exact passport with
a separate
[`agora-vault-operation.v1`](../../../schemas/agora-vault-operation.v1.schema.json)
proof. Its P104 §7.2 signature covers the JCS record without `proof` in
the schema domain, with the holder's CID in the signature context.
The signed record binds provider, line, the SHA-256 digest of the exact
passport bytes, the live TLS channel binding and one operation selector.

| Action | Authenticated selector and attachment |
| --- | --- |
| `put` | Artifact ID, version and SHA-256 plus length of the exact attached encrypted entry. |
| `list` | The exclusive cursor `(artifact/id, version)` or null for the first page, and a limit from 1 to 64. |
| `get` | An exact artifact ID and version. |
| `delete` | An expected head, the SHA-256 of its exact stored entry bytes and the current visible retention revision. |

V2 artifact IDs use `agora-artifact:v2:u` and the 43-character
unpadded base64url encoding of the 32 opaque address bytes. Order
pages by the decoded artifact bytes and the numeric version within
the currently authorized recording view. Every page is a new request with
a new channel binding. Only PUT carries a request attachment.

The provider checks the durable generation, holder, validity and
current partition grant in the same SQLite immediate transaction
that writes or reads the entry. A cut commits through this same
transaction boundary. Every new operation checks current authority,
including a retry of a committed PUT and every page of a list.

### Recording client scope and exact readback {#private-recording-client}

The recording host obtains its provider and opaque partition from a
checked private
[`agora-vault-ref.v1`](../../../schemas/agora-vault-ref.v1.schema.json)
which permits `message-envelope.v1`. The private form uses the
provider key ID and canonical `agora-vault:p059-v1-u…` subject. The
provider ID must match the independent pin in the participant's
installed device record. Passport references in the Vault record are
inventory handles. The host opens the sealed device record for a
short operation and expands the separate Vault delegate to obtain a
fresh passport. The passport and proof stay within the provider
client. The provider reevaluates generation and scope for every
effect.

The client verifies the locally signed request against the expected
operation and attachment before transmitting it. Pinned TLS binds the
response to that exchange. The closed response is then checked
against the exact selector. GET checks the returned attachment digest.
Recording writes and returned entries must have the
message-envelope.v1 artifact kind.
LIST requires strictly increasing entries beyond the exclusive
cursor and a continuation matching the final entry of a full page.
An inconsistent response after transmission leaves the outcome
unknown. The signed LIST selector can restrict the page to one
`artifact/id`. Its cursor must name the same artifact. A filtered page
contains only versions visible under the same partition and scoped
grant rules as the original LIST. The client also checks the filter
on every returned selector.

The provider finishes the cursor's artifact before moving to larger
addresses. It orders by the 32 artifact bytes, then by numeric version.
A continuation requires at least one further visible version. Prior
grant revisions can identify a candidate address. Only the newest grant
determines the readable prefix, including when that grant has expired,
has been recalled or has yet to take effect. A cursor confers no rights.
The provider checks the same source and retention facts for a selected
page and an exact GET inside each operation's authorization transaction.

The recording producer submits immutable ciphertext. Reconciliation
reads the exact version. Matching bytes preserve the prior acceptance
even when the recording decision has since changed. A different stored
version digest gives a conflict. A missing visible entry leaves the
possible effect unresolved. PUT requires an explicit first-disclosure
attempt and its current authority. A tombstone fences any such PUT
inside Agora. The client checks disclosure again on the authenticated
connection immediately before signing a PUT. The pinned provider's
own authority check applies at the effect transaction. The exact
response or verified readback identifies the accepted version and its
ciphertext digest.

### Delegated recording deletion

The active operator can submit
[`agora-recording-delete.local.v1`](../../../schemas/agora-recording-delete.local.v1.schema.json)
by POST to `/v1/operator/identity/p059/recording-delete` at the
daemon's authenticated loopback endpoint. The daemon checks the
current operator binding and the retained owner index for the
requested provider, partition and artifact before opening its installed
Vault delegation. It verifies the operator again at signing. The
protected passport must include `delete`. The isolated P104 recording
profile admits this operator path.

The selector contains the exact version, head digest and live visibility
revision. Use zero for the initial visibility revision. A successfully
restored marker supplies its new revision. Agora checks all three values
in the same transaction that checks current device authority and commits
the tombstone. A different head or revision gives a conflict. An exact
retry while the same marker and delegation remain valid returns the
original deletion result. In an ambiguous transport failure, retain the
same selector for reconciliation. The local response identifies the
hidden head, deletion time and recovery deadline.

### Recording retention from the owner ceremony {#recording-owner-retention}

A successful delegated delete hides the current artifact and retains
the exact version chain for the admitted recovery window. The marker
identifies the deleted head and digest, retention revision, deleting
device and generation, deletion time, and recovery deadline. Restore
reopens the same ciphertext under a new visibility revision. Extension
moves the deadline later. Owner finalization or expiry releases the
retained entry bytes and keeps the terminal marker to fence reuse of
the artifact identifier.

The deadline runs from delegated deletion. A device cut, repair of
the recovery line or renewal of the repair authorization leaves it
unchanged. Check the marker before waiting on a repair. An owner who
needs more time can request an extension while the marker is still
hidden. The [interrupted repair trial](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-interrupted-repair)
observed successful repair reconciliation with an already finalized
recording.

The stopped-profile operator uses
`orbiplex-node-daemon profile-recovery provider-device recording-retention`
with `--data-dir`, `--participant`, `--request`, `--signed` and
`--mnemonic-stdin`. The private request uses
`p104-agora-recording-retention.local.v1` with `provider/key/id`,
`vault/subject`, `operation/id`, `request/not-after` and `action`.
Use a canonical multibase base64url operation ID of 32 decoded bytes
and a UTC deadline at most five minutes ahead. The mnemonic derives
the Vault owner for the independently pinned provider and opaque line.

A list action selects `op: list`, an exclusive `after` artifact or
`null`, and a `limit` between 1 and 16. The provider signs the exact
page and continuation. A restore, extension or finalization takes
the unchanged `target` from the last applicable marker. Extension
also takes `recover/until`. The provider checks the exact head digest,
marker revision and provider time in the transition transaction.

On a stopped replacement profile, obtain `vault/subject` from the
selected base's private `recordings/writer-review` → `base/vault-subjects`
or an independent owner reference. Review each partition separately.

Use `review-recording-retention` with the same arguments to show the
remaining recovery window. Only `list` is accepted. Other operations
are refused before signing. The local `p104-agora-recording-windows.local.v1`
view carries the verified page in `provider/receipt`. Use its signed
`result.next` cursor and a fresh request for the next page. In the
same order, `windows` gives each `artifact/id`, `state` and
`remaining/seconds`. A hidden marker has `recover/until` minus the
provider's `observed/at` in seconds. A finalized marker has zero even
if the owner finalized early. The outer view is unsigned. Time spent
in transit or reading the report consumes part of the window. Only
a separate owner act can change the marker. The original
`recording-retention` command still returns the exact signed bytes.

The command creates the owner-signed
[`agora-vault-retention-request.v1`](../../../schemas/agora-vault-retention-request.v1.schema.json)
in a private file outside the profile before sending it. Keep the
same private request and signed file if a reply is lost. A changed
intent cannot reuse that file. A retry sends the original signed bytes
and verifies the pinned provider's signed
[`agora-vault-retention-result.v1`](../../../schemas/agora-vault-retention-result.v1.schema.json)
against that request. An exact committed mutation can reconcile after
its request deadline while its receipt remains the current marker
transition. Retain the verified response for audit. An incomplete
exchange leaves the outcome unknown.

The [hosted recording retention readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-recording-retention-timing)
exercised extension and byte-identical restore after the original
deadline. Early owner finalization and expiry through the provider
worker each released the stored entry bytes and kept the terminal
marker across restart. The
[expired PUT readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-expired-recording-put)
repeated the original ciphertext under a still-valid passport after
restart and observed a typed conflict with no change to the terminal
marker or partition charge.

The [current-runtime retake](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-current-retention)
repeated all three retention outcomes through ordinary Messaging and the
independent provider. It also obtained a typed HTTP 403 from the cut A after
provider restart. This remains a scoped diagnostic, not full M2 admission.

#### Reviewing recording versions after a cut {#recording-owner-history}

Use the same owner command and a fresh operation ID for each page.
Start with `{"op":"history","after":null,"limit":16}`. The command
returns the pinned provider's signed `history` result for the exact
owner request. Copy `next` into `after` until it is null. The cursor
is the last returned `artifact/id` and `version`. It is exclusive.
Order is by decoded artifact bytes and then increasing version.
A continuation requires a full page of 1–16 records.

Compare `accepted/at`, `device/generation` and `device/vault/key/id`
against the incident window and the delegations under review. Each
row identifies the exact accepted version by `sha256` and its fixed
content block by `content/sha256`. These are provider observations.
They cannot identify the person operating the device. Hidden versions
and entries missing from the recovered local index are included. The
request returns no payload. It follows no grantee pointers.

Each page observes the owner's partition in one transaction at
`observed/at`. The usual provider clock floor advances. Review changes
no grants, visibility, quotas or deadlines. A sequence of pages can
span changes. Review promptly after cutting the old delegates and
before admitting new writes. A row awaiting an expiry sweep can still
appear here after restoration has closed. Finalization removes its PUT
metadata along with the ciphertext. The terminal marker retains the
head reference and deleting device. Consult markers separately for
deletions, even if the history page is empty.

### Exact recording preparation and disclosure {#exact-recording-disclosure}

Before returning a preparation, the device seals an opaque decision
reference and generation under the owner and provider partition. The
private record binds the canonical signed source digest, exact
artifact version and ciphertext digest, policy revision, ordered
outcomes and actual wrap slots. The Messaging retry owner retains the
ciphertext. The device-local record has the 30-day retry window from
preparation and a bounded capacity. The current component retains up
to 128 decisions per device partition.

Submission matches the exact local intent before opening a provider
session. A new PUT also needs current owner authority, the same
effective policy and exact current bindings for every actual wrap.
The check uses the fresh catalog observation and the durable clock.
It runs again on the authenticated connection before signing the PUT.
Changed local writer evidence, an expired witness, a displaced or stale
grant, an expired binding, a newer preparation for the same artifact,
or an insufficient suite withholds new disclosure. The first family
uses Category 3 in the isolated profile. Its operator pin binds the
exact active signed federation root and stays in excluded device custody.

A first submission can return `provider-unavailable-before-disclosure`
when its current writer catalog or provider session is unavailable.
This result attests that the host stopped the correlated invocation
before any PUT. It carries no authority for a new attempt.

A reconciliation with the same bound intent reads the exact provider
version. Matching accepted bytes acknowledge the prior effect. A missing
version leaves the effect unknown. Different bytes give a conflict. Only
an explicit first-disclosure attempt can issue a PUT. The provider verifies its
device delegation independently and commits the exact-version effect
under the existing [private operations](#private-provider-authority).

### Historical owner recording catalog {#recoverable-owner-recordings}

The protected writer records an owner slot after accepting an exact
receipt or a matching readback. The first slot fixes the provider,
partition, artifact, exact first-version digest, content anchor and
acceptance time. Each accepted rewrap adds its exact version digest,
predecessor digest, acceptance time and private slot for the same
owner. The role, agreement key ID, derivation index and hint identify
each historical recipient. Local catalog persistence precedes success
reported to the retry owner. An exact replay preserves the same slot.
An incompatible anchor or successor refuses the update. If local
persistence fails after provider acceptance, the prepared intent
remains available for exact reconciliation.

The daemon seals the local catalog under the participant and provider.
The confirmed P059 capsule carries the catalog inside its encrypted
payload. The [stopped-profile repair ceremony](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recovery-owner-repair)
installs the selected catalog from the exact repaired capsule after
persisting its checked provider receipt. If the local merge fails,
retrying that approved repair finishes from the receipt and capsule
in the journal. The merge preserves accepted anchors and refuses
a conflict. The new profile uses its own scoped passport to
retrieve the retained chain and rederives the key for the highest
authorized and visible wrap. The reader checks the accepted version
digests, content anchor and recipient key ID before releasing bytes
locally. An older catalog with only the first slot still supports
that slot. Current bounds are 1,024 anchors and 2,048 successor slots
per provider. Agora admits new versions up to the shared reader limit
of 64 versions per recording and 176 KiB per encoded entry. Production
admission requires slot retirement coordinated with provider expiry. The catalog conveys historical
facts. Current provider rights require independent authorization.

### Installing the private owner reference {#operator-owner-reference}

The stopped-profile operator can adopt an owner `agora-vault-ref.v1`
in an owner-private request file with this command.

```text
orbiplex-node-daemon profile-recovery provider-device install-recording-reference \
  --data-dir PROFILE --participant ID --request REQUEST --mnemonic-stdin
```

The mnemonic must recover the expected participant. The reference
names the provider key of the enrolled pin and the exact private
partition. It must permit `message-envelope.v1`. The current device
obtains a fresh scoped passport with PUT, LIST, and GET rights and
performs a one-entry LIST before retaining the reference. If that verified
passport's signed `valid/from` is ahead of local UTC by at most one second,
the stopped operator command may wait once on the same passport. It samples
local UTC again, and the device checks current scope, delegation and the
signed half-open interval when signing LIST. A larger gap, missing authority
or expiry refuses installation. The probe checks current provider authority
before any local catalog update.
A device holding a read-only grant uses the grantee pointer instead.

The sealed recording catalog holds the validated JSON document as
one owner reference per partition. Exact replay preserves the
existing value. Different contents at that partition or a reused
reference ID at another partition in the same provider catalog give
a conflict. The bound is 64 documents per provider and 4 KiB per
encoded document. The document carries historical addressing and
capability handles. Every live operation obtains its own scoped
authority. The confirmed P059 capsule carries the document beside
the recording anchors and successor slots.

### Finding retained recording selectors {#operator-recording-catalog}

After recovering the private recording catalog, list its selectors with
the stopped-profile CLI.

```text
orbiplex-node-daemon profile-recovery provider-device list-recordings \
  --data-dir PROFILE --participant ID --mnemonic-stdin
```

The operating-system owner must hold the stopped-profile lease and enter
the phrase for that participant. The command authenticates the locally
sealed catalog for the enrolled provider and reports
`status: recording-catalog`, `provider/key/id`, and `recordings`. Each
row includes `vault/subject`, `artifact/id`, and a `history` object.
An owner row carries `kind: owner`, `recipient/role`, and the first
acceptance time in epoch seconds as `first/accepted-at`. A grantee row
carries `kind: grant`, `grant/revision`, and `granted/version`. Rows
are sorted by the stored canonical partition and artifact identifiers,
with the owner first and grants in ascending revision for an equal
selector. The catalog bounds the list to 1,024 owner anchors and
64 grant pointers per provider.

The local projection also works while the provider is offline. It
carries selectors and historical facts only. Use the exact partition
and artifact together when preparing an open request. A grantee still
supplies the independently checked source context from the controlled
exchange. The provider determines current visibility when admitting
the scoped LIST and GET required by `open-recording`.

### Opening a retained recording as the local operator {#operator-recording-recovery}

Run this command with the daemon stopped. The CLI acquires the exclusive
profile lease and checks the operating-system owner.

```text
orbiplex-node-daemon profile-recovery provider-device open-recording \
  --data-dir PROFILE --participant ID --request REQUEST --to OUTPUT \
  --mnemonic-stdin
```

The owner-private request uses the closed
`p104-agora-recording-open.local.v1` shape. It names
`provider/key/id`, `vault/subject`, and `artifact/id`. Those selectors
address the installed historical catalog and enrolled provider.
The `reader` object accepts these two forms.

- `kind: owner` selects the exact owner entry and its verified
  successor slots. The recovered document supplies the provider and
  partition. Older catalogs can resolve the same scope from the
  accepted owner anchor.
- `kind: grant` also carries the positive `grant/revision`,
  `source/line` as a multibase base64url value, and the independently
  checked `source/owner/key-id` and `source/owner/descriptor`.
  The installed pointer supplies the reader's scoped Vault reference.
  Verify the source line and signing descriptor through the grant's
  controlled exchange before preparing this request.

The `seed` object selects `kind: participant` for derivation from the
entered phrase. For `kind: nym`, supply `nym/id`, the positive
`repair/generation`, and `repair/head` with its exact `version` and
`ciphertext/sha256`. The latter selects the locally journaled accepted
P059 repair. The operator can read an authenticated retained seed
marked `Retired`. Its status appears as `retired` in the report.
Other successful reads report `recovery-only` under `custody/status`.

The provider authorizes LIST and exact GET under the installed
device's current read passport. The reader uses the V2 entry decoder
and authenticates the complete visible predecessor chain and its
selected wrap. The phrase and role seed stay in the local process.
Success creates a private file outside the profile, preserves any
existing destination, and reports only the result and selected version
with the custody status. No plaintext goes to the ordinary daemon API.

### Private recovery pointer for a granted recording {#recording-read-pointer}

After the provider confirms the exact positive grant, the ceremonial
Vault owner can export an
[`agora-recording-read-pointer.v1`](../../../schemas/agora-recording-read-pointer.v1.schema.json).
The P104 composite signature binds the provider, source line and
partition, grantee access partition, artifact, immutable content anchor,
first accepted digest, exact grant stamp and digest at the granted
version. It also binds the historical role, agreement CID, derivation
index and private hint for that version. A different grant ceiling or
artifact refuses export.

If an earlier grant submission has an ambiguous result, the owner can
send a new signed, read-only inspection with a fresh nonce and a short
deadline. The pinned provider's reply is bound to the exact inspection.
The original signed grant fixes the source, grantee, artifact, revision,
request digest, ceiling and effective interval. The reply confirms the
grant only if that exact fact remains effective at the observed time.
The original submission deadline can elapse while the accepted grant
remains effective. A missing, revoked, replaced or expired fact withholds
a new pointer. The reader still needs admission under current provider
policy.

The owner selects the recipient's independently checked P059 recovery
descriptor through controlled exchange. The prepared P059 capsule
uses a recording-grant audience scoped to the pinned provider and the
grantee access partition. The hint and the recipient key identifier
stay inside the capsule. Admission retains the exact verified
ciphertext with its checked `agora-vault-ref.v1` document in the
recipient's private recording catalog. The confirmed P059 snapshot
carries both. Exact retry preserves the prior record. A different
capsule or reference at the same provider, partition, artifact and
grant revision refuses the update. The component bounds the catalog
to 64 grantee records and 512 KiB of capsule and reference bytes per
provider, with at most 4 KiB per reference.

#### Reviewing and approving a new wrap set {#operator-recording-rewrap}

Run both commands from a trusted P059 ceremony with the participant
owner's profile stopped. The same isolated federation admission, current
device and participant unlock as for a current owner read are required.
Supply the mnemonic and unlock passphrase on separate lines through
standard input. Keep the request and review private.

```text
orbiplex-node-daemon profile-recovery provider-device review-recording-rewrap \
  --data-dir PROFILE --participant ID --request REQUEST --credentials-stdin
orbiplex-node-daemon profile-recovery provider-device rewrap-recording \
  --data-dir PROFILE --participant ID --request REQUEST \
  --approve-sha256 DIGEST --credentials-stdin
```

The closed local request has the following fields.

| Field | Operator source |
| --- | --- |
| `schema` | `p104-agora-recording-rewrap.local.v1` |
| `provider/key/id`, `vault/subject`, `artifact/id` | One participant owner row and its provider from [the private catalog](#operator-recording-catalog). |
| `grantees` | An explicit array of up to 15 distinct pairs of `role` (`participant` or `nym`) and `signer/key-id` from controlled exchange. Choose only current recipients of this thread. An empty array keeps only the owner in the new version. |
| `not-after` | An exclusive UTC epoch second chosen by the owner at most 300 seconds ahead. |

Review opens the exact accepted head internally and reads its thread.
A newer unindexed head prevents approval. The command displays
`decision` and its JCS SHA-256 as `approval/sha256`. Compare the request,
thread, content and predecessor digests, next version, device delegation
generation, roster revision and every selected signer and agreement
binding. The participant owner is always included. Review neither
stages a version nor releases the message or its content key.

For approval, pass the reviewed digest and unchanged request. A fresh
PUT requires the same decision at disclosure. Save the private review
and the returned `entry` together. The latter supplies the exact version
and digest for [sharing](#operator-pointer-share). Replacing wraps
leaves earlier ciphertext accessible under earlier grants. Share a
new pointer separately to authorize retrieval through the new version.

An identical retry of a retained operation only requests the prepared
version by scoped GET. Exact bytes allow local indexing even after
the approval expires. Missing or different bytes leave the operation
unconfirmed. Keep the original request for reconciliation. A retained
attempt occupies that successor slot until it expires. Review the
current head again before any new attempt. A head absent from the
private owner index requires recovery of that index.

The [middle-version trial](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-middle-version)
started with an owner-only recording. The owner added a recipient in
version 2 and omitted that recipient in version 3. A later pointer for
version 2 let the recipient open exactly that version after restart.
The owner opened version 3. Both retrieved the same signed message.

#### Sharing a recording from the stopped owner profile {#operator-pointer-share}

```sh
orbiplex-node-daemon profile-recovery provider-device share-recording \
  --data-dir PROFILE --participant PARTICIPANT \
  --request PRIVATE_JSON --to CAPSULE --mnemonic-stdin
```

The private request uses `p104-agora-recording-share.local.v1`. Its
`vault/ref` contains the owner reference. The operator fixes
`grantee/subject`, `artifact/id`, the positive `version` and
`entry/sha256`. `grant/previous` is absent, null, or the exact
`{revision, sha256}` stamp to replace. The three epoch-second fields are
`grant/not-before`, `grant/not-after` and `request/not-after`. Choose a
fresh 32-byte multibase base64url `operation/id` and keep the request
unchanged for retries. The grantee supplies `recipient/role`,
`recipient/signer/key-id`, `recipient/agreement/key-id`,
`recipient/agreement/key-index`, `recipient/recovery/key-id` and
`recipient/recovery/descriptor` by controlled exchange.

The owner catalog supplies the accepted version and content anchor. The
local writer index supplies the matching grantee wrap and its private
hint. If that index has aged out, the owner prepares and accepts a new
rewrap. Use the trusted P059 ceremonial environment for the phrase. The
private device-local journal bounds retained attempts to 32 per owner
partition and removes expired attempts when staging a new one. It
commits the exact signed grant before submission
and the exact capsule before writing a new private file outside the
profile. The existing output is preserved. A matching prior file can
be acknowledged while its attempt is retained. A fresh export, including
retry to an absent path, requires an effective exact grant at the pinned
provider. The output report carries the grant stamp for the recipient's
independent import request. The grant stamp and capsule carry distinct
evidence of authorization and the historical wrap.

#### Importing a pointer through controlled exchange {#operator-pointer-import}

The recipient saves the received capsule as a private binary file
and prepares a separate owner-private request using facts checked
through the controlled exchange. The stopped-profile command is

```text
orbiplex-node-daemon profile-recovery provider-device import-recording-pointer \
  --data-dir PROFILE --participant ID --request REQUEST --capsule CAPSULE \
  --mnemonic-stdin
```

The closed `p104-agora-recording-pointer-import.local.v1` request
contains `vault/ref`, the intended recipient's `agora-vault-ref.v1`
document, and `artifact/id`, `grant/revision`, and `grant/sha256`.
It also contains the independently checked `source/line` as a
multibase base64url value, `source/owner/key-id`, and
`source/owner/descriptor`. The expected grant digest is the
SHA-256 of the exact accepted grant request in prefixed base64url
form. The separately adopted provider pin must match the Vault
reference. Supply the original capsule bytes.

The operator mnemonic must recover the expected participant.
The command decrypts the capsule, verifies the expected owner,
line and partition, and matches the signed artifact and exact grant
stamp before merging the document and ciphertext into P059 custody.
It can use a prepared pin before the provider issues the device
passport. This local effect retains historical provenance. The
provider authorizes each later read under a current passport.

Publish the grantee catalog to the grantee's enrolled line after the
initial controlled import. On a replacement profile, install the catalog
from the authenticated, approved recovery snapshot. The selector and
capsule travel in that snapshot. Supply the expected source line and
owner descriptor from the independently checked exchange again at open.
The capsule reader matches the signed artifact, version and grant stamp
to the retained locator. A wrong phrase, expected owner or access
partition causes refusal. The replacement uses its own newly enrolled
device delegate and a current passport for the grantee partition.

The recovered index directs the historical reader to one exact
version. The reader rederives the agreement key from the recipient's
own role material and compares its CID before provider I/O. It
compares the signed version digest with authenticated LIST before
fetching attachments. The historical grant stamp records provenance.
Access still requires an authorized local read and a current
passport for the grantee partition. A recall withholds remote
versions even when the recipient can still open the pointer.

#### Joined recording recovery diagnostic {#joined-recording-recovery-diagnostic}

The installed diagnostic used the ordinary Messaging artifact acceptor and
worker. The worker retained the original attempt, recorded a possible
effect and read back a stored opaque artifact ID and entry digest from
its durable job. Agora ran independently. The operator shared a private
pointer with a grantee outside the conversation and the grantee published
its recovered catalog to its own line.

Fresh owner and grantee profiles recovered their separate lines. Each
enrolled a generation-three device with the original provider registry
intact. After provider restart, both used authenticated LIST and exact GET
to open the same 1,140 bytes into mode-0600 files. The grantee replacement
read the original pointer from its provider snapshot using the separately
checked source authority. Both prior devices were refused before their
original delegations expired.

The private acceptance workspace holds
`fed-crypto/p104-m2-joined-owner-grantee-v2/joined-evidence/manifest.sha256`
(SHA-256 `b3ff4fefdee6fc833a00eeeee4c6b796a68fe8f42985d8384ffabe1cb37bc7c9`).
This diagnostic covers the historical operator read. Live authority,
optimized timing and the fresh isolated campaign have their own criteria.

A separate diagnostic and fresh retake on 2026-12-02 used the corrected
Node `3bdbbb8de` binaries. The ordinary worker wrote once, and clean B and C
recovered the same 1,140 bytes after their own line repairs, generation-three
device enrollments and provider restart. Both old devices were denied before
their original expiry. The fresh private collection
`fed-crypto/p104-m2-joined-current-head-fresh/scoped-evidence/manifest.sha256`
(SHA-256 `b0e9306fbaf145659cb4c4cd57d4498f67053c7afe96d873f965978b7a332807`)
retains the scoped result and recipe. This positive case complements the
separate unavailable-head refusal; it is not the complete M2 campaign.

The 2026-12-02 [joined tombstone readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-joined-retention-readback)
then combined the ordinary worker and independent grantee with an actual
delegated hide and owner restoration. The current grantee received a typed
`recording-recipient` refusal without a file while hidden. After the owner
cut and restoration, clean owner and grantee devices reopened the exact same
1,140 bytes; the prior devices were refused before delegation expiry. The
private fresh manifest
`fed-crypto/p104-m2-joined-retention-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `3a15310966bacf7df7ecfe0bbabd611d430d5674f6c518b96db811e125a453e0`.
The quota and missing-head faults remain separate evidence.

The 2026-12-02 [joined head-loss readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-joined-gap-readback)
then combined the normal worker, grantee, delegated hide, exhausted owner
line and loss of the accepted head's ciphertext in one isolated history.
Clean B repaired from version two against accepted head six, restored the
recording after cutting A, and both replacement readers opened the exact
1,140 bytes. A's old delete returned 503 without a positive effect; it is
not a typed admission refusal. The private five-member manifest is
`fed-crypto/p104-m2-joined-gap-fresh/scoped-evidence/manifest.sha256`
(SHA-256 `b28ecac4e77db759105059cbf54bc59ae396a926b6a6a6d1f1a569d88f171213`).
The full family fault matrix and production admission remain open.

The later [typed-HTTP head-loss retake](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-typed-http-head-loss-retake)
repeated the loss of accepted head six with the corrected private
transport. After cutting A and restarting Agora, the ordinary operator
DELETE on A returned HTTP 403 `recording-delete-authority` while its
passport was still in-window. B repaired from readable base two, and
both the owner and independent grantee opened the original 1,140 bytes.
The recovered participant and stale writer remained unable to act live.
The private 13-member manifest is
`fed-crypto/p104-m2-typed-head-loss-v3-fresh/scoped-evidence/manifest.sha256`
(SHA-256 `c6cb4f88e6571b180ce782e043114cad6506d3a33033b301d51a3159f958185f`).
This is one joined isolated path with synthetic incident observations;
the complete old-device HTTP matrix and production qualification remain open.

The [current-source full retake](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-current-head-loss-retake)
repeated the whole path on Node `576c794886` and Orbidocs `f191338f`.
The Agora binary was unchanged; daemon and Messaging were rebuilt. The accepted
head-six blob alone was lost, B reviewed and repaired from base two into head
seven, and both owner and independent grantee recovered the same original
1,140 bytes with local `recovery-only` custody. The old A's ordinary DELETE
returned HTTP 403 after the provider restart, while B's participant activation
and stale recording writer were refused. The private 13-member manifest is
`fed-crypto/p104-m2-head-loss-fixed-agora-20261202/scoped-evidence/manifest.sha256`
(SHA-256 `98e9587820814bf85c45540faadc8bd3a2c83b8016a74579165feb98f4ac5ba6`).
Synthetic incident observations and the remaining production gates retain
their earlier limits.

The [separate prepared-submit test](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-prepared-submit-after-cut)
kept the recipient key active and retained a second, unpublished preparation
before B cut A. After provider restart, A's module-authenticated first
disclosure returned `policy-changed` and added no Vault artifact. The current
writer-catalog observation refuses the old generation before disclosure.
The private seven-member manifest is
`fed-crypto/p104-m2-stale-submit-policy-20261202/scoped-evidence/manifest.sha256`
(SHA-256 `6d29a693dd886fccc248fa76066d0241c1b5d3ba49d51f945230e4538d46ab3f`).
The test does not establish a signed portable denial or production admission.

### Opening the visible recording chain {#opening-visible-recording-chain}

The historical reader takes an independent first-version anchor,
a private recipient index and the reader's provider reference.
It verifies the provider and access partition against the passport
before requesting a page. An absent local index withholds the read.
Provider scope permits LIST and exact GET. Reading a grant uses the
grantee's own partition and the provider's authorized version prefix.

The reader obtains the ordered catalog for the selected artifact,
in pages of up to 16. The current component bounds a single read to
64 exact versions, each subject to the recording entry byte limit.
Every GET must match its corresponding LIST entry, including
acceptance, digest and visibility revision. A deletion or restoration
observed between the two operations invalidates the read. The current
grant may limit the catalog to an older prefix of the artifact.
Slots outside that visible prefix stay local. The application codec
verifies the complete predecessor chain and immutable content anchor,
then authenticates the highest visible version for which the local
index supplies a wrap. A missing wrap index gives no access. An
inconsistent indexed wrap or broken chain yields an integrity error.
Local authority is rechecked before releasing bytes.

### Current recording recipient bindings {#current-recording-recipient-bindings}

Preparing a recording and changing its wraps both use independently
authorized recipient scopes. Each expected participant or nym signing
descriptor comes from the daemon's private decision. The signed
agreement record must name that subject and the `agora-vault` purpose,
and its X-Wing descriptor must match its own key ID. The same
verification boundary authenticates revocations. Facts in different
subject, purpose or suite streams cannot fill a history gap or revoke a
key in the selected stream.

A new write requires a durable family basis. The basis records the
effective clock and, once known, the generation and exact signed-body
digest. The daemon owns the clock fence, including evaluations that
refuse a write, and serializes the persisted basis against concurrent
policy or history changes before disclosure. Prepublication does not
advance the selected generation before its time. A remembered
effective generation prevents use of an older binding after clock
rollback; expiry, revocation or conflicting content closes that path.
Only the X-Wing profile is admitted for V2. A category-5 minimum
refuses the write before encapsulation. An unavailable owner key
blocks recording, while a grantee with an unavailable binding receives
no wrap. Recovery and historical readback keep their separate custody
and authorization.

The daemon's local write projection is separately sealed for the
participant, pinned provider and opaque partition. The same owner lock
covers reading the prior fence, selecting the recipient keys and
replacing the projection durably before returning a result. An
authenticated effective head is recorded even if it is expired or
revoked and the write is refused. Reopening with only an older binding
cannot satisfy that floor. A corrupt projection withholds preparation.
This device-local projection is excluded from profile archives. It
requires independent family authority and the authenticated recipient
facts on each use. A restored profile establishes new authority through
the recovery ceremony. Copying an older complete custody directory is
outside the local clock fence's protection.

### Forward recording recipient policy {#forward-recording-recipient-policy}

The daemon admits a complete
[`agora-recording-recipient-policy.v1`](../../../schemas/agora-recording-recipient-policy.v1.schema.json)
for one thread, expected owner role and signing descriptor, pinned
provider and private partition. The P104 composite proof signs the
canonical JSON body under the schema's domain. Each additional
recipient names an independently checked signing identity and role.
Its half-open grant window lies within the policy window. The maximum
window is 365 days. The closed roster allows up to fifteen additional
identities, in the owner's signed decision order.

The device seals the highest effective policy generation and exact
signed-body digest before releasing prepared ciphertext. A new
generation links to the previous exact revision. An exact replay
preserves the prior revision. Conflicting content, a gap or an older
revision withholds preparation. A future roster leaves the current
revision available until the new roster takes effect. An expired
effective revision still fences older grants. The initial local
default admits only the independently authorized owner. After the
daemon has observed a signed roster, omission of that roster withholds
new recording until an admissible policy is supplied.

An active grant with no usable binding yields an explicit partial
result. A binding supplied for an identity absent from the active
roster adds no wrap. Removal affects future preparations. Historical
sharing and changes to existing wraps require separate authorization.
The provider's exact artifact-prefix access grant governs LIST and GET
independently. The private roster and thread remain within custody.

### Private recording writer catalog {#recording-writer-catalog}

The stopped profile's operating-system owner can run
`profile-recovery provider-device stage-recording-writer` with the profile,
participant, private `--request` file and `--mnemonic-stdin`. The
`agora-recording-writer-authority.local.v1` file fixes the provider key,
opaque Vault subject and thread. It carries the participant owner's
signing descriptor, the indexed key IDs, the existing signed binding
and revocation records, the complete signed roster records and any
controlled-exchange grantee records. The request names the scope in
`provider/key/id`, `vault/subject` and `thread/id`. In `owner`,
`signer/key/id` and `signer/descriptor` identify the expected signer.
Each `keys` item pairs `key/id` with `key/index`. A `facts` item
contains `kind` (`binding` or `revocation`) and the signed `record`.
Each `grantees` item specifies `role`, signer ID, signer descriptor
and facts. The `policies` array carries complete signed rosters. An
owner-only roster explicitly authorizes an empty grant set.

The ceremony matches the supplied
partition with the locally installed owner reference and verifies the
participant against the phrase. It independently derives the owner
signing descriptor and indexed `agora-vault` key IDs. A grantee's
descriptor and role must match the signed roster before the shared
agreement record verifier admits facts for that subject.

The device keeps a sealed writer catalog per participant and provider.
An owner or grantee history is shared by all enrolled threads in that
provider. The rosters remain scoped to partition and thread. A retry
of identical facts preserves the stored record. An incoming history
must preserve the preceding signed facts, including revocations.
Adding a thread uses the same owner history. An update of one grantee
preserves the histories of other grantees. The store bounds the number
of scopes and facts admitted through a command and the total catalog
size. Profile archives exclude this device-local catalog. The normal
P059 publication carries its facts inside an encrypted capsule. Payload
v5 includes the private addressing state of the enrolled partitions.

This ceremony stages the participant owner scope. Participant and nym
grantee records can be staged under the participant owner's signed
roster. A nym owner needs a custody proof for that role.

The writer's currency check requires a fresh nonce-bound observation
that confirms the exact staged delegated CAS at the current provider
head. It compares the sealed digest with the local catalog again after
the round trip. A different head, a restaged catalog or the absence of
a current delegate prevents the writer from acquiring a witness. A
stored receipt remains evidence of the original effect. The witness
expires at the earlier of the query lifetime and the end of the
delegation.

A verified head can report an observation time slightly ahead of local
UTC. For the recording writer, first check the signed response against
the outstanding challenge, the installed delegation interval and the
local publication for the exact catalog digest. If the interval has yet
to start, the daemon may wait once for the difference, up to one
second. It must release the publication lock before waiting.
The provider pin, line, delegation, writer key and local evidence for the
same accepted publication must still match on return. Sample UTC again
and reopen the catalog. An unavailable journal, withdrawn authority,
another early sample or expiry prevents use. The original observation
time fixes the deadline, even when waiting. Passport validation and
authorization at disclosure remain separate requirements.

The initial stopped ceremony can adopt the exact effective owner
binding under the first enrolled delegation. The adoption stays in
local device custody. An earlier catalog format is readable and needs
an explicit restaging ceremony before any initial adoption. A later
delegation requires successor adoption through the recovery ceremony.
Recovering or republishing an earlier signed catalog preserves its
facts for review and historical use.

For a replacement device, the same stopped command accepts
`p104-agora-recording-writer-replacement.local.v1` with `provider/key/id`,
`vault/subject`, `thread/id`, the exact repaired `head`, `not-before`
and `not-after`. The repaired floor must be eligible under
[P059](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recovery-authority).
The ceremony uses the phrase to issue one distinct recipient binding.
It retains the existing proof bytes on an identical retry. The first
publication resolves a fresh repaired-head comparison through the
provider CAS. The daemon still requires the separate current-writer
check against the accepted new catalog before preparation.

Choosing an older content base retains only grants that survive every
verified later roster in that scope. A removed recipient is absent from
the repaired roster even when a later observed revision names it again.
The ceremony signs the narrowed successor to the latest linked policy.
A grant first observed after the selected base stays on the operator's
approval list. This limits future wraps while earlier exact ciphertext
and wraps retain their historical semantics. A provider-pruned version
can contribute facts when the owner review authenticates its retained
capsule against the exact signed acceptance. Pending changes and
unresolved gaps in authority leave new writes withheld.
[P059 recovery review](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recovery-base-review)

The stopped command also accepts
`p104-agora-recording-address-rotation.local.v1` with `provider/key/id`,
`vault/subject` and `predecessor/operation-id` taken from the confirmed
catalog publication. It verifies the owner phrase and the exact
current provider observation before generating a new key for that
partition. An identical request returns the retained local result.
New preparations use the rotated key after provider confirmation.
Existing preparations keep the original artifact, version and bytes.

Preparation resolves the exact owner key and its private index under
the adopted revision floor and the confirmed catalog window. The
thread roster follows its authenticated effective chain, including the
last saved revision. A prepublished roster leaves its predecessor in
effect until the transition. A gap or conflict in the effective chain
withholds preparation. Expiry of the effective head keeps the old
roster displaced. The writer also refuses an earlier clock sample
than its durable floor. Current message authorization still governs
the Messaging ingress and the first disclosure.

### Private recording grants {#private-vault-grants}

A grantee admitted to an independent private line with exactly the
LIST and GET operations starts with an empty view. The source partition's
ceremonial Vault owner signs an
[`agora-vault-grant-request.v1`](../../../schemas/agora-vault-grant-request.v1.schema.json)
for one opaque artifact address and one such grantee partition. The
request is scoped to the pinned provider, source line and source
partition. The signed request carries a nonce, an exclusive deadline
within 300 seconds of provider time and a closed action. Both request
and reply use their schema identifiers as P104 §7.2 signature domains.
The private TLS frame uses operation kind 10 with an empty attachment.

| Action | Durable effect |
| --- | --- |
| Inspect | Read the latest grant stamp in the exact source, grantee and artifact scope. |
| Grant | Compare the exact preceding revision and request digest, or require absence for revision 1. Install access through an existing visible version with the stated exact digest. The grant is effective in its half-open validity interval, bounded by 365 days. |
| Revoke | Compare the exact current live or expired grant stamp and advance to a terminal revision for that grant. A later grant requires a new owner decision against the revocation stamp. |

The pinned provider signs
[`agora-vault-grant-result.v1`](../../../schemas/agora-vault-grant-result.v1.schema.json)
against the exact verified request. The response reports provider time and the
current or applied fact. Exact retries of the latest mutation return its
original logical result. A superseded request cannot reinstate access.
Grant and recall are durable external effects. A fresh inspect can
reconcile an unknown result before the owner signs another act.
Each new grant charges the source partition's ordinary capacity for its
durable metadata and future revocation. Inspection and revocation consume
no new grant storage. The artifact address in a given grantee view is
bound to its first source partition across grant revisions.

The provider authorizes a grantee's LIST page or exact GET in one
transaction against the current device passport, current unrevoked grant,
provider time, authenticated version ceiling and source retention marker.
It returns the original ciphertext and unchanged version metadata for
only the admitted prefix. New versions above the ceiling remain outside
the view. Expiry, recall and hidden or finalized source entries suppress
access, including when the grantee passport remains valid. Older grants
cannot become current through expiry or recall. Cutting the grantee
device removes its access and preserves the owner's grant.
The provider stores one ciphertext copy and keeps recipient key
identifiers outside this protocol. Past copies already received by the
grantee remain outside provider control.

This grant controls ciphertext retrieval. The private authorization
index and the independently selected agreement key control successful
opening. In the isolated custody profile, the stopped grantee stages
the controlled encrypted pointer with the recovery phrase and an
ordinary operator unlock. The daemon seals a current index scoped to
the pinned provider, grantee partition, artifact, exact grant revision
and installed device generation. Historical admission alone leaves
that index absent. Replacement devices stage it under their own grant
authority after independently restoring access.

A current read uses the ordinary operator passphrase, a finite signer
lease and a fresh List/Get-only passport. The provider checks current
retrieval authority, while the daemon matches the admitted version
and wrap against the sealed index. A nym read also requires the exact
active entry in the local private Vault. The daemon rechecks the
local lease and custody before publishing an owner-only file. The
historical R6 path retains its separate unlock and local authority.

The current owner, grantee and historical operator readers, along with
the stopped owner-reference installer, use the same local preflight before
their first LIST or GET. When the verified passport's signed start is ahead
of local UTC by at most one second, the caller may wait once on the same
passport. It then samples local UTC and the applicable authorization again.
Use starts at `valid/from` and ends before `valid/until`. The usual
per-request signing and provider authorization still apply. The wait counts
toward the reader's local cost.

Hosted recording submission uses that preflight before signing the first
PUT or the exact GET used in reconciliation. After any wait, the daemon
rechecks the current caller and profile. Before a first PUT it also
re-evaluates the private writer catalog and recipient binding. An expired
passport or a lost authorization withholds the operation. Reconciliation
can only read the prepared version and requires matching bytes to settle
its possible effect.

### Versioned private Vault entries {#vault-entry-v2}

[`agora-vault-entry.v2`](../../../schemas/agora-vault-entry.v2.schema.json)
contains one opaque content block and up to 16 recipient wraps. Each
wrap has a distinct opaque hint within its entry. Content AAD is JCS
of `{profile, "artifact/id", "artifact/kind"}` using the content
profile `agora-vault-entry.content-xchacha20-poly1305.v2`.
`content/sha256` hashes JCS of `{aad, content}` with the derived
AAD object and the closed content object containing profile, nonce
and ciphertext. Agora recomputes this anchor and checks the closed
entry at ingress and egress. It handles ciphertext and holds no
recipient key.

#### V2 recording keys and recipient selection {#vault-recording-wrap-v2}

The V2 daemon custody codec encrypts the exact bytes of the
`message-envelope.v1` payload once with a random 32-byte content key
and a random 24-byte nonce using XChaCha20-Poly1305. The nonce and
ciphertext are carried in the immutable block. A new random 24-byte
nonce and 16-byte opaque hint belong to each recipient wrap. The
artifact address bytes are HMAC-SHA-256 under the private scope
addressing key over `orbiplex/agora/vault-recording/address/v2`,
one NUL byte and the UTF-8 message ID. The daemon generates the
32-byte key during the first enrollment of the owner partition. The
provider and partition select its device-local sealed custody. A
confirmed P059 recovery capsule preserves the key after loss. Repair
after theft introduces a fresh random key under that repair's
generation before CAS. The addressing generation identifies this
transition independently of the agreement key index. The former
device's key cannot derive the new addresses. The daemon resolves the
address internally from the verified envelope and current partition.
A prepared retry uses the original address and exact entry bytes
when the same source remains eligible. Historical readback uses the
exact retained address even after a binding or policy change.

Each wrap encapsulates to the checked X-Wing agreement descriptor
selected for that recipient. The closed P104 §3.2 context has
`suite`, `domain`, `recipient/key/id`, `artifact/id`, `version` and
`content/sha256`. Use suite
`x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1` and domain
`orbiplex/agora/vault-recording/wrap/v2`. The recipient ID comes from
the selected local agreement binding and stays outside the entry.
The wrap AEAD AAD is JCS of the closed object with `domain`,
`artifact/id`, `version`, `content/sha256`, `previous/sha256` and
`wrap`. The `wrap` object contains suite, hint, KEM ciphertext and
nonce. The detached context and AAD are frozen by the independent
[Python/libsodium vector](../../../schemas/golden/p104-agora-vault-recording.v2.json).
The fixture's `successors` map holds four candidates for version two.
It is local test data outside the wire entry. Each wrap opens under
its own context. The
[hosted chain check](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-006-recording-chain)
requires both the exact predecessor and unchanged encrypted content.
Two candidates meet both conditions. The
[competing requests](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-recording-write-races)
check that only one can extend the head and that a concurrent delete
must still identify the current head.

The reader checks exact recorded first-entry and content digests and
the authenticated provider head, including every preceding version.
The private authorization index supplies a version's expected hint
and its locally selected recipient CID. Choose the highest authorized
wrap in the complete verified chain. With no authorized slot, return
an explicit recipient-absent result. A missing expected hint or
failed authentication is an integrity refusal. A bad newest wrap
cannot trigger a read of an older wrap. KEM and plaintext release
follow chain validation. Authorizing rewrap is a separate owner
decision. Rewrap uses a short-lived content-key lease, unchanged
content block, exactly approved predecessor and newly generated wraps.
Staging checks that the predecessor has an accepted owner slot.
The writer stages the exact bytes with the same stable operation ID
and durable binding decision before any PUT. A fresh disclosure
requires the same scoped approval and current bindings at effect
time. Reconciliation first reads the exact version. Identical bytes
settle a prior acceptance, and absent bytes still require current
approval before disclosure. The component retains up to eight staged
operations and 768 KiB of encoded rewrap entries per writer scope
within the local retry window. The [stopped owner ceremony](#operator-recording-rewrap)
uses a separate approval. Automatic rewrap from the Messaging outbox
remains outside this path.


The first PUT has version 1 and a null predecessor. Each new version
must follow the current head, name the SHA-256 of its exact bytes and
preserve the first content anchor. The stored head is the highest
accepted version for the admitted partition and artifact. Agora
returns the original result for an exact live retry, even if a later
version has committed. A different digest at the same version
conflicts. Before returning that original result, Agora compares the
retained entry bytes with the retried attachment in the same writer
transaction; a damaged blob cannot produce a positive replay receipt.
A scoped GET retrieves the exact stored bytes. Each list
page presents bounded version metadata in the order defined above.

A delegated delete names the exact head and current visible revision.
GET and LIST supply `live/revision`, with zero for a recording yet to
be restored. The deletion marker retains provider time, delegation
generation, holder and the end of the line's recovery window. It hides
all versions from live GET and LIST and blocks ordinary PUT while
hidden or finalized. An exact authorized delete retry returns the
original deletion result. Restoration advances the visible revision,
which fences a repeated DELETE prepared before restoration. PUT
receipts retain the original version, acceptance time and digest.

#### Owner retention transitions {#private-vault-retention}

The pinned ceremonial Vault owner signs
[`agora-vault-retention-request.v1`](../../../schemas/agora-vault-retention-request.v1.schema.json)
for the exact provider, line and partition. The capped request validity
uses the private recovery provider clock. The separate Vault delegate
and line writer have no right to make these transitions.
The owner can list current hidden and finalized markers in pages of
up to 16, ordered by decoded artifact ID. The marker identifies the
head by version and exact digest, the retention revision, the
deletion device and time, and the current exclusive recovery deadline.

An owner mutating request names the exact marker revision and head.
Before the deadline the owner may restore visibility, move the
deadline strictly later, or finalize deletion immediately. Each
accepted transition advances the revision in the same write
transaction. The exact latest request can recover its committed
result. A superseded request must read the current marker before
another decision. The provider signs
[`agora-vault-retention-result.v1`](../../../schemas/agora-vault-retention-result.v1.schema.json)
over the digest of the exact owner request and the resulting marker
or catalog page. The client verifies that proof and the matching
request scope.

In the [retention races](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-retention-races)
the provider serialized all nine ordered pairs of owner actions and
three expiry-first cases. A different request against the consumed
revision conflicted even if its operation matched. After the extended
deadline the sweep advanced the marker again, so the former extension
could no longer recover its result.

The [combined protected-theft readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-combined-protected-theft)
observed a delegated tombstone, an owner repair at the ordinary line
version quota, and an exact owner restore through separate Agora and
Node processes. A separate fresh run reached the ordinary byte limit
with version slots available and completed the same owner repair and
restore transitions. The recovered device read the original recording
after provider restart in both runs.

At the recovery deadline restoration and extension are refused.
The catalog reports terminal expiry even while byte disposal is
pending. The supervised provider sweeps bounded batches using its
trusted time and the durable line clock floor, including after
restart and during idle periods. Finalization removes the encoded
versions and releases their logical quota in the marker transaction.
A terminal marker keeps one metadata reservation and continues to
fence stale PUTs. Agora confirms the required SQLite settings,
including secure deletion, before opening the primary store for use.
Backups and replicas require their own custody and deployment evidence.

#### Managed copy disposition {#private-provider-managed-copy-disposition}

The initial design covers non-serving copies of exact ciphertexts. A copy can
supply historical bytes subject to primary retention and exact-digest checks.
Only the current primary can establish a head or delegate authority. A
whole-database snapshot with old authority requires an independent current
fence before it could serve as a provider.

The primary owns the inventory and the retention decision. Each managed
location has an enrolled backend identity. Each copy identifies its backend,
object scope, version, digest and byte count. Reserve and charge the copy
before its first write. Verify the current primary retention decision and exact
bytes before making the copy available. Record the applicable protection or
deadline using the existing owner base, head, generation boundary and
recovery-window rules. A terminal recording marker
continues to block disclosure and delegated writes while deletion is pending.

Commit the copy removal intent with the primary's disposition, binding it to
that exact copy and removal revision. Serialize delayed copy publication with
that transition. Reconcile removal idempotently after restart. Release the
copy's charge after durable absence of published and staged bytes is observed
at that exact enrolled backend and the copy writer is fenced.
A missing or unexpected backend leaves removal pending. Prior recipient copies
and filesystem or system backups outside the managed inventory have separate
custody. State the claimed boundary of physical disposal for the backend used.

The first Node adapter uses one explicitly configured filesystem directory
per provider. The stopped provider operator selects exact accepted versions
and the live SQLite owner retains the inventory. Authorized owner history
can use a line copy when the primary ciphertext is missing. Vault GET can
use a retained copy when its primary payload fails validation. The
transaction still requires current read authority, a visible marker and the
exact primary acceptance. Verify the copy against the accepted digest,
recording version, content anchor and response limit before disclosure. The
filesystem adapter demonstrates durable absence of entries and their
staged names after a restart. Its sweeper requires the provider to run.
Other backups and system snapshots retain separate custody and evidence.

The model is in `node:identity/lean/ProviderCopyRetention.lean`. Qualification
requires a deployed backend and independently observed readback across restart,
including a protected base still readable, a finalized recording fenced, and
expired managed bytes absent at the enrolled location. Pause a copy after
staging and overlap it with finalization. Verify that delayed publication
cannot recreate the copy and that quota is released once after the restart
and readback.

The [release retake and staged-file regression](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-agora-release-managed-copy-expiry)
observed these decisions for the first filesystem adapter. One isolated
provider retained its protected bases and original recording while finalizing
an older line copy and a distinct deleted recording. A separate local
regression reproduced interrupted publication at the staged-file boundary.

The [joined recovery and carrier trials](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-joined-managed-disposition)
repeated expiry with two independently enrolled directories. While
the backend marker was unavailable, both expired copies remained
charged. Two restarts after its return released their payload bytes
once. The original recording remained readable. The observations
cover only the enrolled directories and ordinary process restarts.
The [replacement matrix replay](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-managed-retention-basis)
also compared the timer origin with the accepted successor and the
surviving generation boundary and repair with the owner's cut history.

The [two-filesystem check](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-copy-process-exit)
reopened the enrolled backend after a test writer exited with a
synchronized stage. The separate hosted run checked all remaining names
and exact bytes after the provider stopped and refused another copy
request. The mounted filesystem kept its identity throughout the run.

#### Capacity and operation results

Each version charges its encoded size and one 4096-byte record
allowance. The first record allowance covers the deletion marker.
The partition limit uses the line's admitted ordinary byte ceiling
as a separate Vault bound. Both contribute to provider capacity.
Vault PUT charges only unreserved provider capacity after accounting
for line admission and repair reserves. An exact retry charges zero.
Read and delete remain possible when the partition reaches its limit.

The closed
[`agora-vault-operation-result.v1`](../../../schemas/agora-vault-operation-result.v1.schema.json)
response travels over the pinned connection. Each applied PUT or GET
returns the stored version and exact digest. Only applied GET includes
the exact entry attachment. The response distinguishes invalid entries,
conflicts, missing entries and capacity limits after authorization.
Authorization failure closes the private exchange without a positive
effect result. The caller reconciles any unknown PUT outcome by exact
artifact, version and digest under current authority.

### Private recovery control ingress {#recovery-private-ingress}

The provider ingress selects the authority lookup, cut, head or CAS
reader for the corresponding operation and the requested opaque line.
It takes the provider identity from the protected response signer and
reads the established owner pair and line writer pin from the admitted
store. Resolve public descriptors from local installed material by
those exact CIDs. Carried signatures must match the selected family,
provider, line and admitted proof roles. Bound the control and CAS
snapshot to their declared ceilings. Verify the exact ciphertext
digest before passing a CAS into the transaction.

An admitted descriptor can become stale while a proof is being
verified. Recheck authority in the effect transaction. A cut that
commits during descriptor resolution prevents the old writer from
obtaining even an original receipt by replaying a committed request.
The enclosing transport must enforce confidentiality and its own
streaming limits before dispatching to this ingress.

### Private recovery transport {#recovery-private-transport}

The private recovery socket runs TLS 1.3 with the Orbiplex
`X25519MLKEM768` group and ALPN `orbiplex-agora-recovery/1`. Use a
dedicated listener. At enrollment the caller independently adopts
the address, server name, trust anchor, SHA-256 leaf fingerprint and
provider response KeyId. Verify the TLS route, certificate chain,
name and fingerprint before transmitting private data. The
provider verifies the admitted application proofs inside the private
ingress. The caller checks the response against the independent
provider KeyId and original request. The TLS credential and
the provider response signer have separate custody.

Each connection accepts one request. The 41-byte header consists
of a one-octet operation (1 for authority, 2 for cut, 3 for head,
4 for CAS, 5 for history read, 6 for successor installation, 7 for Vault
passport issuance or refresh, 8 for a Vault operation, 9 for an
owner retention control, 10 for an owner grant control and 11 for
same-device renewal), the 32 raw octets of the opaque line, the unsigned 32-bit control length and the
unsigned 32-bit attachment length. Both lengths use big-endian order.
The ordinary signed control is followed by the exact nonempty snapshot
for CAS. Opcode 8 uses a two-octet big-endian passport length within
the control, followed by the exact passport and operation proof. Both
records must be present. The optional kind-8 attachment carries the
exact PUT entry. Kind 6 can carry the two canonical
[successor blocks](#recovery-device-successor). All other request kinds
carry no attachment.

Each side derives the Vault channel binding from its negotiated TLS
1.3 connection using the label
`EXPORTER-orbiplex-agora-vault-operation-v1`, an empty context and a
32-octet output. The caller signs after independently verifying the
TLS pin, and the provider checks the proof against its own exporter.
Retry on a fresh connection requires a fresh holder proof and preserves
the exact prepared PUT entry. One request per connection prevents
reusing the proof within a connection.

The receiver checks the header and the 16 KiB control limit before
allocation. CAS and Vault attachments use the configured size ceiling.
The admitted line policy can further narrow the CAS snapshot ceiling.
The successor block pair has its own 7258-byte ceiling. The host bounds concurrent
connections and applies an absolute network deadline covering
handshake, signing and incremental reads.

History-read and Vault-operation responses start with two four-octet
big-endian lengths for the control and its attachment. A zero
attachment length means that no octets follow the control. Apply the
same two ceilings before allocation. Other responses keep their
four-octet control length and signed result. The connection closes
after one response.
An ingress refusal before the requested effect uses a reserved zero
control length over the already pinned TLS connection. History-read
and Vault-operation refusals also carry a zero attachment length.
No successful control can have zero length. A complete refusal frame
is a typed local denial, not a portable signed proof. A truncated
frame, missing second length or failure after the requested effect
leaves the outcome unknown. Older clients fail closed on the zero
length and must not infer that the provider accepted the request.
A verified delegated append uses this frame when the store refuses it
at the ordinary version or byte quota before accepting a new version.
The store checks exact accepted replay before applying this quota.
Indeterminate storage, commit and receipt failures still leave the
outcome unknown.
Before a CAS, the client checks the signed input against the exact
snapshot. A receipt confirms a CAS only if the pinned provider's
signature covers the same scope, operation, authority generation,
predecessor, ciphertext digest, byte count and append lane.

A typed refusal gives the caller no positive proof and permits a
local authorization error. A truncated or lost exchange, and a signed
receipt for another write, leave the outcome unknown. Once the request
starts transmission, reconcile an unknown
result using the original signed operation and the current provider's
attested view. An effect that crossed the durable commit boundary
survives a timeout. An exact retry uses the original signed
control and ciphertext under the current authority check. The
[P059 device journal](../../40-proposals/059-participant-and-nym-key-role-derivation.md#device-local-publication-journal)
preserves those bytes on the caller side.

The local
[`agora-vault-submit-recording-result.local.v1`](../../../schemas/agora-vault-submit-recording-result.local.v1.schema.json)
projects a complete pre-effect transport refusal as `provider-denied`.
Other transport or local index failures yield `provider-unavailable`.
A denied current
reconciliation request does not settle a previously unknown PUT;
Messaging retains its `outcome-unknown` state.

### Recovery provider host startup {#recovery-provider-host}

The ordinary Agora service can enroll the dedicated recovery
listener using a complete local operator profile. The profile
selects the bind address, response provider pin, wrapping-key
epoch, existing store budget and bounded snapshot size. An
omitted profile leaves the socket closed. The factory and public
service configuration supply no recovery enrollment.

Require owner-private, disjoint locations for the TLS and
response envelope, installed host wrapping key and recovery
database. The service loads an existing key from the exact
configured epoch and authorizes only response-envelope opening
in runtime. Explicit local provisioning may seal the original
envelope. Credentials must match their pinned provider and
transport identities. The descriptor registry resolves admitted
CIDs from operator-installed public material. Startup requires
an existing database with the installed budget. A provider must
retain its durable cut history across restart and restore. Missing
or invalid custody or state stops startup
before recovery can accept requests.

The stopped provider can export a `p059-provider-pin.local.v1` candidate
under its data-directory lock before line admission. The closed
`agora-recovery-export-pin.local.v1` request supplies `provider/key/id`,
the advertised numeric socket `address`, `server_name` and an operator
trust root in `trust_anchor_der` (unpadded base64url). Match the
installed response key to the requested provider. Check the installed
TLS key pair, server name and certificate chain against that root at
export time. Take the response descriptor, leaf digest and snapshot
limit from the installation. The reference CLI
emits UTF-8 JSON with recursively sorted object keys, two-space indentation
and a final LF. It writes the file to stdout and its SHA-256 to stderr.
Export requires no line database and leaves the listener closed.
Route reachability remains untested. The
operator compares the SHA-256 of the exact candidate through an
independent channel or designates a separate copy under
[P059](../../40-proposals/059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication).

The listener uses bounded workers and closes overloaded sockets
without sending bytes. Complete TLS and read the bounded frame
before acquiring the store. Recheck the exchange deadline and
host stop state before dispatch. The same service shutdown drains
both the ordinary HTTP listener and the dedicated recovery
listener. Startup enrollment concerns the private control socket.
Private Vault rights and participant activation consume separate
authority decisions.

### Provider response key custody {#recovery-provider-response-custody}

Provision a dedicated provider response key from independent OS
randomness. Its public descriptor supplies the pin used in the
participant ceremony. Store the software key as a canonical Sealer
payload envelope with `xchacha20-poly1305@v1`. The protected payload
is exactly the 32-byte ML-DSA-87 seed followed by the 57-byte Ed448
seed. Wrapping info is the ASCII string
`orbiplex/v1/agora/recovery-provider/response-key/wrap`.
AAD is the ASCII string `orbiplex/v1/agora/recovery-provider/response-key`,
one zero octet and the full canonical binary provider CID.

Configure the host-owned wrapping key reference independently of the
envelope. Bind the Sealer policy to the internal
`p059-provider-response-key` caller and the exact reference. Allow
sealing for provisioning and opening for response signing. The
signer uses the sealed material for one closed response operation
at a time, checks the recovered key against the independent pin
and drops the expanded key. Its public surfaces expose the descriptor,
sealed bytes at provisioning and contextual proofs. Restore the
same provider with its existing envelope, authenticated wrapping
key and pin. Missing key material or a failed check leaves readback
unavailable. Re-provisioning creates a new identity. V1 cannot move a
line to it. The [P059 operator](../../40-proposals/059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication)
must arrange separate admission, a fresh line and new grants. Existing
data and rights stay with the original provider. A device cut applies
only to its provider and line. [P104-030](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-provider-succession)
owns the future handover contract.

### First owner lookup {#recovery-authority-lookup}

An owner recovering without local state sends a private
[authority query](../../../schemas/agora-recovery-authority-query.v1.schema.json).
Both owner proofs bind the provider pin, opaque line, a fresh client
nonce and an exclusive deadline. The owner domains are
`agora-recovery-authority-query.v1/line-owner` and
`agora-recovery-authority-query.v1/vault-owner`. Follow the same
JCS projection as the cut control, with `proofs` omitted.

The provider rechecks the exact admitted owner pair before disclosing
anything. It samples time under the transaction, accepts a deadline up
to five minutes ahead and signs an
[authority observation](../../../schemas/agora-recovery-authority-observation.v1.schema.json)
in that schema's domain. The result echoes the nonce and deadline and
reports the authority generation and registered delegate pair as of the
transaction. An expired pair remains visible to its owners. A null
pair means neither delegation is installed. The observation authorizes
only this disclosure. A subsequent cut compares its signed generation
and both key references with current storage.

Use a confidential transport with an independent provider pin. A
client consumes the outstanding nonce and enforces its own monotonic
time budget. Lookup requests can be retried until their signed deadline.
The provider requires separate authorization and a fresh effect-time
authority comparison for every operation that follows.

### Private device cut {#recovery-device-cut}

Read both signed phases of the [device-cut control](../../../schemas/agora-recovery-device-cut.v1.schema.json)
against the admitted owners in the independent domains `agora-recovery-device-cut.v1/line-owner` and
`agora-recovery-device-cut.v1/vault-owner`. Both proofs cover the same
closed JCS body with `proofs` omitted. The body names the exact two
delegated device keys, independent provider pin, opaque line, preceding
authority generation, stable operation id and exclusive deadline.

The prepare phase uses `challenge: null`. When both owners and both
delegation references match the durable state, the provider issues a
random 32-byte nonce. It keeps one outstanding challenge per admitted
line and generation until the signed deadline, at most five minutes
from issuance by the provider clock. The signed prepare cannot request
new challenges after that deadline. Retrying the same preparation
returns the outstanding challenge until expiry.
The apply phase repeats the intent with that nonce. Both owners sign
again. The provider rechecks current authority and consumes the
challenge with the cut in one transaction. It refuses a different
operation, key pair, deadline or nonce. An exact retry of a committed
act returns the original acceptance, even after expiry. Expiry applies before the initial effect. Generation,
time floor and prior acceptance survive provider restart. Challenge
creation and the cut each release their own share of the owner metadata
reservation. A rolled-back transaction rolls back its release as well.

The provider signs a [cut response](../../../schemas/agora-recovery-device-cut-response.v1.schema.json)
only after the corresponding transaction commits. Its signing domain
is the response schema literal. It binds the full owner intent, the
provider nonce and a closed result. Challenge evidence includes the
provider's issue time. Cut evidence includes the original acceptance
time and the exact successor authority generation. To accept an issue
response, the client matches it to the outstanding prepare and its
own time budget. To accept a cut response, it matches the exact
application, including the nonce. An exact receipt reconciles the
prior cut even after its challenge expired. It records the generation
at commit. Check the current generation with fresh provider evidence.

### Private device renewal {#recovery-device-renewal}

Both ceremonial owners sign one
[renewal intent](../../../schemas/agora-recovery-device-renewal.v1.schema.json).
Their P104 §7.2 domains are
`agora-recovery-device-renewal.v1/line-owner` and
`agora-recovery-device-renewal.v1/vault-owner`. Each proof covers
the same JCS body with `proofs` omitted. Opcode 11 carries the signed
record without an attachment. The body names the provider, line, operation,
the existing generation, two registered key IDs and their exact interval,
the accepted head, the new interval, the deadline and the new generation's
`vault/operations`. The new interval
holds the same device keys and ends strictly later. An unknown device,
a different head or an open cut challenge refuses a new renewal.
A retired device goes through the cut and successor ceremony.

The first eligible renewal second is the old exclusive end less one third
of its duration rounded down. The provider can also accept a renewal
after the old interval ends. The new interval must cover the commit
time, last at most 365 days and start at or after the old interval's
start. The owner deadline uses the same five-minute bound as the other
private owner controls. The original signed owner act with the same
operation ID is the recovery input for an unknown result.

The provider uses one transaction for current clock and predecessor
checks, the receipt fact, both new validity bounds, the approved Vault
operations and the next authority generation. The accepted head becomes the protected owner
base. The snapshot version remains a separate sequence. A pending
cut prevents the renewal until the challenge expires or the cut commits.
On an expired pending cut the provider recovers the reserved challenge
space when it commits a renewal. The immutable renewal receipt uses
provider capacity allocated outside the cut and repair reserves.
When capacity is unavailable the authority generation cannot change.

The [receipt](../../../schemas/agora-recovery-device-renewal-receipt.v1.schema.json)
uses the `agora-recovery-device-renewal-receipt.v1` proof domain. It binds
the scoped operation, SHA-256 of the JCS owner intent, the new generation
and the actual time of commit. A retry of that intent returns the
historical acceptance, including after a later cut. A different intent
under the same ID conflicts. Current effects still check their own
generation. A previous-generation CAS or Vault passport loses current
authority at the transition. The operator ceremony verifies fresh
current authority and separately confirms the signed P059 binding.

The client renews its recording writer catalog separately using the
[stopped P059 ceremony](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recording-writer-renewal).
For live recording writes the client needs the exact catalog in a current
publication accepted under the new authority generation.

### Private device successor {#recovery-device-successor}

After a cut, the provider operator confirms the exact repaired head
and prepares the next reserve. An empty line uses a null head. The
[device-successor control](../../../schemas/agora-recovery-device-successor.v1.schema.json)
requires fresh proofs from the admitted line and Vault owners in the
`agora-recovery-device-successor.v1/line-owner` and
`agora-recovery-device-successor.v1/vault-owner` domains. Both proofs
cover the closed JCS body with `proofs` omitted. It binds the provider,
opaque line, cut generation, version and ciphertext digest of the
prepared head, operation ID, distinct new delegate KeyIds, delegation
validity, exclusive intent deadline and `vault/operations`.

The provider and opaque line identify the partition resource. The line
writer's lane is fixed by its KeyId field. Both owners approve the Vault
operation set for the new generation. Its members use the canonical
`put`, `list`, `get`, `delete` order. An empty set allows the line writer
to proceed with no Vault access. The stopped provider's partition admission
sets the ceiling. Prepare and apply refuse a scope above that ceiling.
Successor apply and renewal commit store the scope with the generation.
Passport issuance and each Vault effect use that scope intersected with
the partition ceiling, under the same generation and time checks.
The provider's fresh authority observation exposes the approved scope.

Existing admission-only generations keep the partition policy until their
next dual-owner act. A retained act without the scope can still identify
a committed receipt. It cannot authorize a new renewal or successor.
Already issued passport bytes never authorize a later generation.

The kind-6 private recovery frame can carry both prospective descriptor
blocks as an attachment to the signed control. Its first two bytes give
the unsigned big-endian byte count of the writer block. The writer
block follows, then the Vault block consumes the remaining bytes. Each
block uses the exact P104 `key-descriptor` CID representation, at most
3628 bytes, with suite `mldsa87+ed448@v1`. The two signed role-specific
KeyIds authenticate the exact blocks. Both prepare and apply carry the
pair. A frame with an empty attachment uses the existing provider-local
registry for both prospective descriptors. The provider supports the
attachment before a stopped profile uses it to enroll new devices.

The provider matches the exact current head and prepared reserve, then
checks that both proposed keys are separate from the provider, owners
and previously cut keys in either role. A preparation uses
`challenge: null`. The same intent receives the same nonce while the
challenge is current. An expired unapplied intent can be replaced by
one with a new operation ID. Apply repeats the intent with that nonce
and both proofs. It rechecks the bounds with the provider clock inside
the transaction. The delegation is current at installation and lasts
up to 365 days. The intent deadline is at most five minutes ahead when
the provider grants the challenge.

The provider allocates 16 KiB for successor metadata during rearm.
The prepare and apply transactions progressively release that
reservation. Installation advances the authority generation and commits
both delegate references, their validity and any enrolled blocks in the
same transaction. The exact head becomes the owner recovery base and the
prepared capacity becomes available to the next cut. The current line
and generation scope reads of the stored blocks after restart. A cut
removes both blocks together with the delegate references. The initial
admission, the owner pins and the pre-enrolled compatibility form use
the startup registry. The
[provider response](../../../schemas/agora-recovery-device-successor-response.v1.schema.json)
binds the exact intent and challenge or acceptance. Once the operation
has committed, the same preparation can recover the original challenge
and the exact apply can recover its historical acceptance after restart,
expiry or a later cut. An intent with a different operation ID or head
cannot recover either result. The device verifies the exact acceptance
before observing current authority anew and saving its grant.

### Private recovery line records {#private-recovery-line-records}

The records below carry control and evidence for an admitted provider
line. Both sides apply Schema Gate at ingress and egress. The provider
takes the actual writer or reader authority from the private scope
described above.

| Record | Expected signing key | Bindings |
| --- | --- | --- |
| [CAS](../../../schemas/agora-recovery-line-cas.v1.schema.json) | Current line writer or ceremonial owner for a granted repair | Provider key id, opaque line id, authority generation, operation id, exact predecessor, ciphertext digest, byte count, capacity lane and signed validity interval for the first owner repair effect. |
| [Receipt](../../../schemas/agora-recovery-line-receipt.v1.schema.json) | Independently pinned provider | Line and immutable acceptance fact. Acknowledges the committed effect for this operation id. |
| [Head query](../../../schemas/agora-recovery-line-head-query.v1.schema.json) | Admitted line reader | Provider, line, current authority generation and a fresh 32-byte client nonce. |
| [Head attestation](../../../schemas/agora-recovery-line-head-attestation.v1.schema.json) | Independently pinned provider | Query scope and nonce, current authority generation, observed provider time and the current acceptance fact. The fact is null for an admitted empty line. |
| [History query](../../../schemas/agora-recovery-line-history-query.v1.schema.json) | Admitted ceremonial line owner | Provider, line, current authority generation and exact head, fresh nonce, exclusive deadline and exact page or snapshot selector. |
| [History readback](../../../schemas/agora-recovery-line-history-readback.v1.schema.json) | Independently pinned provider | SHA-256 of the exact signed query, provider observation time, immutable acceptances and payload availability. A fetch can carry the exact committed ciphertext separately. |

For the single-proof families, the exact `schema`
literal is the contextual signing domain. The preimage is JCS of the
bounded closed JSON control record with the top-level `proof`
removed. Both components use the P104 §7.2 profile
`mldsa87+ed448@v1`. The signature context uses the signer's
canonical descriptor CID. The reader obtains the signer descriptor
from independently admitted policy or verified authority with the
matching role. Control records have a 16 KiB ceiling. Integer fields
stay in the exact nonnegative JSON integer range, up to
`9007199254740991`. Times are UTC Unix seconds.

### Recovery head policy {#recovery-head-policy}

Apply the same decision to the ceremonial owner and the delegated writer.
The inputs are the outstanding verified query, the independently admitted
provider descriptors, the required threshold and the complete collection
of signed answers. V1 admits exactly one descriptor and threshold 1.
A deployment with another configuration is unsupported. An extra entry
counts even when it repeats the same key or answer. Never pick an entry
by order or discard a malformed answer to reach the threshold.

Before sending, bound the control size and match the pin and exact
signed request bytes to the verified query. The local SHA-256 comparison
adds no wire field. Require exactly one response under the admitted
provider key for the query's line, nonce and authority generation. Verify
the acceptance and observation time as in the
[line records](#private-recovery-line-records). A verified `accepted: null`
reports an empty line. Absence of a response supplies no observation.
Neither result authorizes overwriting a locally confirmed predecessor.
The caller still owns nonce freshness, expiry, continuity and the final
operation decision. The provider may have lost state or never received
a local revocation.

### Read the recovery catalog and snapshots {#read-recovery-history}

B obtains a fresh authority observation and head proof, then uses
the ceremonial line key to sign each history read. The provider
checks its admitted line owner, authority generation, current head
version and digest, and a deadline up to 300 seconds ahead on the
same storage transaction that selects the result. A cut or a new
head requires fresh evidence. Old delegates cannot browse or fetch
history. Requests carry separate nonces and replies bind the SHA-256
of the complete signed control. The local recovery ceremony also
bounds elapsed time when awaiting a response.

Catalog pages contain up to 16 contiguous acceptance facts in
descending order. A null `start` selects the current head. The next
page starts at the exact predecessor of the lowest returned version,
including its digest. Older payloads and append-only acceptance records
have separate retention rules. The availability flag reflects
payload retention at the observation point. A pruned version retains
its acceptance and can be located in the same history. In a catalog,
availability is a retention hint based on the stored length. The
separate exact snapshot fetch checks the digest and may report a
same-length damaged blob as unavailable. Availability can also change
between the two requests.

After the dual-owner cut, an admitted ceremonial owner with an unused
repair reserve can observe the accepted head and traverse its catalog
even if that head's ciphertext is missing or fails exact-byte checking.
The provider attests acceptance. An exact snapshot fetch marks missing
or damaged content unavailable rather than releasing it. An owner
repair CAS names the accepted head's exact version and digest as its
predecessor.
Ordinary writes and reactivation do not acquire authority from an
unavailable payload. Historical content needs an independently
authenticated retained snapshot.

A fetch names an exact version and ciphertext digest within the
same anchored history. The provider checks the retained bytes'
size and digest and signs the original acceptance and availability.
The client validates the independent provider pin, query digest,
selector, digest and byte count before releasing any bytes. This
process authenticates what the provider retained. The recovery ceremony
opens the [P059 capsule](../../40-proposals/059-participant-and-nym-key-role-derivation.md#vault-recovery-capsule-v1)
in the authenticated line's audience and validates its private contents. Adopting an older
snapshot as a content base leaves the authoritative head and current
generation as the inputs to the repair CAS.

### Write the recovery line

Submit the CAS control with separate snapshot octets. Validate the
admitted byte limit before reading a full snapshot and verify the
declared length and digest of its exact octets. The effect transaction
reads the current line, authority and prior operation result in the
same snapshot. The deduplication key is the provider-scoped
`(line/id, operation/id)`. A retry under current authority over the
same prepared write returns the original acceptance fact, even when a
later version has become head. A changed predecessor, snapshot digest,
byte count, generation or lane under that id is a conflict. A new write
compares the exact previous version and digest. The provider assigns the
successor version and the acceptance time. Write blob, acceptance and
projection atomically before signing the receipt. A response lost after commit leaves the
outcome unknown to the caller until verified readback. Reconciliation
compares the entire acceptance with the prepared write, including the
lane, authority generation and exact predecessor.

The provider's monotonic clock floor is a durable local observation.
An authenticated call can advance it even when the requested effect is
refused. The sample comes from the provider after acquiring the write
transaction. The persisted floor protects against using an expired
authority after a clock rollback and restart. A refusal creates no
acceptance, record or grant. Equal timestamps require no new floor write.

A first owner repair also requires a signed
`repair/validity` interval of at most 300 seconds. The provider compares its
effect-transaction clock against `valid/from` inclusively and
`valid/until` exclusively. A missing interval gives historical controls
no first-write authority. The delegated lane cannot carry this field.

The interval authorizes the effect and is separate from the prepared write.
An owner in the current repair generation can obtain a signed receipt
for the original acceptance after expiry by resubmitting the exact
operation and snapshot. The provider can sign the same acceptance again.
The signature bytes can differ between receipts. A new generation
closes that replay path. A new invocation of the owner's
ceremony can sign a fresh interval for an unacknowledged staged write.
The ceremony preserves its operation id, predecessor and ciphertext.
The provider linearizes this retry with the same operation lookup and
can consume the repair slot only once.

Admission charges physical capacity for ordinary payload byte and
version quotas, plus a separate owner repair allowance. Reserve at least
one maximum-size snapshot and space for its fact and authority updates.
A recorded cut grants the repair lane for the new generation. Ordinary
writes consume their own allowance. A successful repair uses the reserved
slot once. Retrying its original operation leaves the usage unchanged.
Before another delegation, replenish the reserved capacity under the
provider's retention policy. Protect the owner-approved base, the head
and the last retained version of each generation, as well as versions
inside the configured recovery window. Routine writes have no authority
over those protection rules. The hosted provider prunes expired ordinary
ciphertext in bounded transactions. The window starts at the durable
acceptance of the following version. Each batch checks the current line
and its clock floor, then releases blob usage and records the new clock
floor atomically. It retains the acceptance facts, their version quota
and any protected repair bytes. Reads still return the exact signed
metadata of a version whose ciphertext has expired. The
[hosted owner-base readback](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-owner-base-after-expiry)
used the normal renewal to pin an exact older base. A clean replacement
recovered that base after the provider pruned other ordinary ciphertext
and restarted. The reserved repair used the current head as predecessor.

#### Provider-local admission and preparation of the next reserve

The provider's OS owner uses `orbiplex-node-agora-service recovery-line
admit --data-dir DIR --request FILE` with the ordinary provider stopped.
Use an owner-private directory and request file. The command holds the
same directory lock as the ordinary service. It reads the installed
provider signing envelope and descriptor registry from the configured
private deployment. It accepts the closed
`agora-recovery-line-admission.local.v1` request for that provider and
opaque line. The request sets the two owner and two device key IDs,
`valid/from`, `valid/until`, `limits/snapshot-bytes`,
`limits/ordinary-bytes`, `limits/ordinary-versions` and
`recovery-window`. All four descriptors must already be enrolled.
The admitted byte limit cannot exceed the configured transport limit.
Initial admission assigns authority generation 1 and charges capacity
before accepting the line.

After the cut and repair, the same operator can issue `recovery-line
rearm --data-dir DIR --request FILE`. The closed
`agora-recovery-line-rearm.local.v1` request names the provider and line,
`authority/generation`, and `head` as the exact version and ciphertext
digest. An empty line uses `head: null`. A nonempty line requires its
current head to be the repair in the same cut generation. A stale head,
an active pair or insufficient available provider capacity is refused.
The command retains the previous repair bytes, allocates the next
repair slot, two cut metadata reservations and the successor reservation,
and commits readiness
and capacity accounting together. An empty line reuses its unused
payload reservation. Exact retry returns the original preparation without
a second charge. Once prepared, this generation permits replay of the
accepted repair and refuses another repair. The two delegations remain
cut until an independently authorized successor effect.

The SQLite upgrade keeps the existing repair payloads and accepts
a separate pending slot for a later generation. Migration of an
existing store is transactional. For an already rearmed line from the
prior store schema, rerun the same rearm request to reserve successor
metadata and account for the additional capacity before installation.
During a legacy repair-slot migration SQLite needs
space to copy the old table. The provider may retry the upgrade after
making space if it cannot commit the migration.

The SQLite reference store charges aggregate admission and physically
allocates an independent repair payload slot plus metadata pages.
It keeps acceptance facts after their blobs expire, so an exact
receipt can still be reconciled. The admitted ordinary version count
bounds these facts across the line's lifetime. Replenishment and a
capacity increase are provider-authorized lifecycle actions. The hosted
implementation now supports a stopped-provider local capacity increase;
replenishment remains open. In the
[fresh successor write](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-successor-live-agora-write),
six historical ordinary facts and two new B facts filled an eight-version
admission; the reserved repair remained separate. Sustained publication
therefore needs the now available provider-authorized local increase and
separate aggregate-budget planning before sustained production admission. The
private store receives verified cut controls,
provisioned local admission and base approval. Its response adapter
assembles exact signed proofs from committed storage results.
A signer failure after commit leaves the caller without evidence of the
effect. An exact retry reconciles that result before a new operation.
Key custody and network authentication belong to the service composition.

#### Provider-local increase of ordinary line capacity

The provider's OS owner may use a stopped-provider `recovery-line increase-capacity`
command. Its closed `agora-recovery-line-capacity.local.v1` request names the exact
provider and line, a 32-byte operation id, the expected current ordinary byte and
version limits, and both requested new limits. The snapshot-size limit, recovery
window, line owners, device delegations and data head are outside this action.
Neither a passport nor a signed line CAS can invoke it. A higher quota grants no
writer authority; every subsequent write still checks its current delegation.

The store compares the expected limits, requires a strict increase in at least one
dimension and forbids a decrease in either. It charges the ordinary byte delta,
4,096 bytes per additional version fact and 4,096 bytes for its own immutable
capacity fact against currently free aggregate provider capacity. The owner repair
reserve remains charged and untouched. The fact, updated line limits and aggregate
charge commit in one transaction. An exact operation retry returns its original
fact without another charge, including after a later ordinary write; reusing the
operation id for different limits conflicts. An unavailable aggregate budget or
physical storage refuses without changing the limits. The provider may still
need a separately reviewed aggregate-budget migration when no capacity remains;
this command does not silently increase that budget. The immutable fact's
4,096-byte room is materialized during the transaction. The newly charged
ordinary payload room is a logical reservation: a later write still depends on
available physical storage at its own commit.

Node implements the local decision, v9 fact table and stopped-provider CLI.
Its component tests cover full quota, exact retry, a later write, old-device
refusal after a cut, budget failure and v8-to-v9 migration. The isolated
provider process test exercises the stopped-provider CLI, exact retry and
conflicting reuse of the operation id. A fresh isolated A-to-B continuation
then increased the exhausted owner line from eight to ten ordinary versions,
replayed the local request without another charge and published a second new
recording as version ten after provider and B restart. It preserved historical
owner and grantee readback. The [P104 evidence](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-capacity-renewal-fresh)
is scoped runtime evidence; physical snapshot storage, aggregate provider-budget
migration and production qualification remain open.

A client binds the challenge to a current, independently admitted
provider pin and line scope. Keep exactly one outstanding nonce per
recovery operation and enforce a bounded deadline on the client's
monotonic clock. Match the response to that nonce and generation before
consuming the result. The provider time must be at least the accepted
head's time. Read and check the exact fetched bytes against the accepted
digest before trying to unwrap the snapshot. An owner-selected older
base supplies contents. The confirmed current head is the predecessor
for the repair CAS. The recovery ceremony and consuming family still
decide whether a confirmed successor can receive live authority.


## Scope

This document defines solution-level responsibilities of the Agora component.

It does not define:

- the semantic meaning of any specific `content/schema` carried inside an
  Agora record (that lives in the per-kind proposal, e.g. proposal 026 for
  `resource-opinion.v1`),
- namespace-level authority roots and publish/subscribe capability profiles —
  those are defined in
  `doc/project/60-solutions/021-agora-authority/021-agora-authority.md`,
- content moderation, reputation weighting, or listener-side filtering —
  these are the listener's concern,
- whether the relay runs in-process with the daemon or as a separate program;
  v1 bundles it as a supervised Rust binary, but the solution contract does
  not require that shape,
- how federation topology is chosen at the capability-passport / seed-directory
  layer — Agora only offers the relay endpoint; the passport model decides who
  gets routed to whom.

## Must Implement

### Required MVP Producer Delivery Consolidation

[P035 producer delivery](../../40-proposals/035-agora-topic-addressed-record-relay.md#producer-delivery-through-artifact-delivery)
and its `P035-001`–`P035-003` tracker own the planned migration of Node UI,
Dator and accepted Seed Directory publication to S023 AD `agora-default`.
The operator promoted these three tasks to mandatory Node hard-MVP completion
conditions on 2026-11-04; they consequently block `alpha-node`. Other P035
continuations are not promoted by this decision.
Signing, caller/topic authorization and Agora admission remain separate from
delivery. Preserve direct ingest compatibility, Matrix federation and read APIs;
only producer delivery intent/retry/status moves to the common plane. Existing
relay completion does not establish this migration's runtime status.

### Agora Record Signing

Based on:
- `doc/project/30-stories/story-008-cool-site-comment.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `agora-record.v1`

Responsibilities:
- canonicalize the unsigned `agora-record.v1` payload (schema, topic/key,
  author/participant-id, authored/at, content/schema, content, record/about)
  into the canonical signing bytes for the `agora.record.v1` domain,
- obtain an Ed25519 signature through the daemon's host signer using
  `KeyRef::PrimaryParticipant` (MVP) or, at a future layer, through a proxy
  key bound by `key-delegation.v1` (see `may-implement`),
- verify that the public key returned by the signer matches the author's
  `participant/did:key` fingerprint,
- compute `record/id` as
  `sha256:<base64url-no-pad(sha256(canonical_content_address_bytes))>` and
  return it with the signature to the caller.

Status:
- `done` in the Node reference implementation. `agora-core` owns canonical
  bytes, record-id derivation, and `sign_agora_record_via_host`; `agora-service`
  exposes `POST /v1/agora/records.sign` over the daemon HostSigner path.

Signing placeholder contract:
- unsigned builders and `POST /v1/agora/records.sign` MAY use
  `record/id = "sha256:pending"` and `signature.value = "pending"` as
  input placeholders,
- `records.sign` MUST overwrite both fields before returning the record,
- every final ingest, replay, and federation path MUST reject a record that
  still carries `sha256:pending`; syntactic `sha256:*` shape is not enough,
  because the declared `record/id` must match the canonical content address.

### Agora Record Ingest

Based on:
- `doc/project/30-stories/story-008-cool-site-comment.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `agora-record.v1`

Responsibilities:
- re-verify envelope structure and canonical `record/id` on ingest,
- verify the `signature.value` against the author's public key in the
  `agora.record.v1` domain,
- apply the topic ACL gate (who may post what `record/kind` to which
  `topic/key`),
- reject duplicates idempotently (same `record/id` → `200 OK`),
- persist the record in the local relay backend,
- hand off to the federation transport when policy so requires.

Status:
- `done` in the Node reference implementation. `agora-service` gates ingest
  through topic ACL, content-schema validation, signature verification,
  idempotent persistence, and the configured relay backend.

Public SQLite ingest and Matrix admission/forwarding also refuse recognizable
private ADC documents in nested content, including extensions in aggregate
notices. The dedicated Whisper release path permits one audience manifest in
its exact proof slot and verifies the release, receipt and audience separately.

### Agora Record Query

Based on:
- `doc/project/30-stories/story-008-cool-site-comment.md`
- `doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `agora-record.v1`
- `resource-ref.v1`

Responsibilities:
- serve `record/id`-keyed exact lookup,
- serve bounded topic listings with cursor pagination,
- serve `record/about` subject-index listings
  (`{resource/kind, resource/id}` pair → records mentioning that subject),
- keep paging semantics stable across backends (SQLite v1, pluggable later).

Status:
- `done` in the Node reference implementation. The HTTP surface serves
  record-id lookup, bounded topic listings, and `record/about` subject-index
  listings over stable cursor semantics. The `record/about` index is a
  derived, rebuildable relay-local view over the persisted records, not a
  source of truth; a dedicated persisted subject-index projector remains a
  later optimization if rebuild cost or query volume justifies it.

### Topic Subscribe Stream

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `agora-record.v1`

Responsibilities:
- hold a server-sent events (SSE) connection open per subscriber,
- deliver newly accepted records on the subscribed `topic/key` in
  authored-at order,
- honor subscription start cursors (`from-now`, `from-record-id`),
- enforce backpressure / lag bounds per subscription.

Status:
- `done` in the Node reference implementation. Topic SSE subscription is live
  through the Agora HTTP API and proxied by Node UI for browser clients.

### Topic ACL Gate

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Responsibilities:
- enforce `(topic/key, record/kind, content/schema)` admission rules,
- decide whether a relay role (canonical / cache / origin) is authoritative
  for a given topic,
- keep ACL evaluation implementation-agnostic of transport (same rules for
  local ingest and federated ingress).

Status:
- `done` in the Node reference implementation. `agora-service` applies the
  data-driven topic ACL before local ingest and uses the same rule family for
  federated ingress decisions.

### Matrix Relay Transport

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `agora-record.v1`

Responsibilities:
- publish accepted records as Matrix state/timeline events under topic-keyed
  rooms per the relay-role model (canonical / cache / origin),
- ingest inbound Matrix events, re-validate as ordinary Agora records, and
  apply the same ingest contract as the local path,
- treat Matrix as transport provenance only: the receiver trusts the
  `agora-record.v1` envelope after local verification, not the donor relay,
- expose canonical-topic, cache-topic, and origin-topic behaviors as
  deployment-configurable roles.

Status:
- `done` in the Node reference implementation. `agora-matrix-client` and
  `agora-relay-matrix` provide Matrix-backed publish, inbound sync, and
  store-and-forward relay behavior. Inbound Matrix records are admitted through
  the same envelope/signature/delegation, content-schema, topic ACL,
  authority/capability/revocation, and idempotency checks as local HTTP ingest;
  Matrix event signatures and donor relay identity are diagnostics and transport
  provenance, not sufficient record validity.
- [P035-004](../../40-proposals/035-agora-topic-addressed-record-relay.md#matrix-carrier-tracker)
  qualifies the opaque v2 carrier with immutable author bytes, durable source/
  checkpoint batches, bounded history recovery/replay and separate forwarding
  outcomes. The reviewed 2026-10-12 profile passes four SQLite and 21 Matrix cases
  at Node `20c4c16c` and Orbidocs `862586f`, including host-signed/UI confidence
  0.5, permitted Whisper families, exact bytes, restart/replay and recovery review.
  All 41 Node-created full PDUs fit 65,536 bytes; maximum 50,043. Direct protocol
  boundary/enforcement observations are independent and scoped to the disclosed
  pinned fixture (`node:docs/evidence/matrix-opaque-envelope/README.md`). Original
  v0.7.0 oversize evidence remains unchanged. The frozen run selected v2 explicitly.
  The accepted write policy now defaults to v2, with explicit legacy v1;
  [P035-006](../../40-proposals/035-agora-topic-addressed-record-relay.md#matrix-write-default-decision-2026-10-12)
  owns the config-local v2 implementation and the separate qualified omitted-config proof below.
  The enum has no default; publication intents freeze one version per account/topic/record. This
  completes the carrier task while global Agora stays `partial`;
  unmodified reference-server qualification is P035-005, and federation and
  production readiness remain separate.

- P035-005 separately qualifies official unmodified Synapse v1.162.0/PostgreSQL
  16.13 with room v10 at Node `dcc8133c` / Orbidocs `c84df99` on 2026-10-13:
  four SQLite and 22 Matrix cases. Both independent gates pass: all 42 Node
  complete PDUs fit 65,536 (maximum 49,927); direct protocol PDUs reach 65,535,
  with actual 413 `M_TOO_LARGE` including requests below the PDU ceiling.
  Stock serialization verifies hashes, server signatures and event IDs. Confidence
  0.5, exact bytes, permitted Whisper families, A/B and homeserver/database restart,
  limited-sync backfill, late binding and source replay pass. Room registration
  preserves the account checkpoint and bootstraps unanchored rooms independently;
  the initial failure and earlier Conduit evidence stay retained. Qualification:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-13-synapse/qualification.json`.
  Explicit v2 only; P035-006 and global Agora `partial` retain their scope.

- Post-qualification recovery review uses page-durable admission and token progress,
  so the 8 MiB HTTP response bound does not cap total history. Empty bootstrap
  retains its start token; admission uses the recovery room snapshot to avoid a
  late-binding race. Focused conformance covers long history, resume, empty rooms,
  non-limited backfill and atomic rollback; P035-005 runtime evidence stays frozen.
  One room can still hold the account checkpoint/current timeline; exhausting its
  page budget does not skip others' history work. P035-007 tracks isolation of account
  delivery from room recovery. P035-006 separately qualifies the current paths and
  bounded public evidence archives under `node:docs/evidence/RETENTION.md`.

- P035-006 qualifies default v2 with explicit legacy v1 on 2026-10-14 at clean
  Node `42fde666` / Orbidocs `4ecec76`: five SQLite and 27 Matrix cases with the
  writer key absent on A/B. Protected confidence-0.5 gossip, permitted Whisper
  signal/trace/threshold, exact bytes, first-intent preservation and unknown-third-
  claim operator retry pass across restart and replay. Independent Node and stock
  Synapse room-v10 gates pass: 692 complete Node PDUs, maximum 49,927 within 65,536;
  direct protocol maximum 65,535 and actual size refusals. Long history restores
  643 records over 12 filtered pages across crash/resume, including 640 fixture-
  signed and three UI samples. Empty bootstrap and non-limited late binding pass;
  their bounded archive qualifies identically after extraction. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-14-default-v2/README.md`.
  P035-007, global Agora partial and broader federation/production exclusions remain.

- The 2026-10-14 evidence storage review keeps that qualification frozen. Node
  enforces new Git budgets of 16 MiB/full run, 1 MiB/refusal and 4 MiB/refusal
  campaign under `node:docs/evidence/RETENTION.md`. The recipe proposal is superseded by P035-008a [done]: bounded tar+xz at
  Node `7df7949a` reproduces historical bytes and qualification in 13,006,802
  retained bytes within 16 MiB. The small proof references existing input; no new
  runtime is claimed by 008a. P035-008b [done] separately qualifies the changed
  harness at clean Node `bc83d310` / Orbidocs `a515a5d`: 27 Matrix and five SQLite
  cases on stock Synapse, independent Node/homeserver gates and identical
  loose/extracted qualification. The complete retained set is 13,245,341 bytes;
  three runtime/qualification/retention cause-only capsules occupy 1,508,971
  bytes including their index, each below 1 MiB. Original success/refusal outcomes
  and required dependencies remain explicit. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-14-capsules/README.md`.
  Parent P035-008 is done; Agora remains partial. The qualified follow-up review gives the profile cause/dependency ownership, makes origin and exact refusal paths explicit and labels retention receipts as attested measurements. Frozen sets and 136 MiB cumulative accounting bound Git cost. P035-009 must decide external retention before the next full runtime campaign, no later than 2026-11-14; current runtime evidence is not renewed. P035-007's comparison baseline includes
  64 events/page, eight pages/room/round and the deliberate B crash/restart after
  512 durable records; the observed 10.32 seconds is not a throughput/latency bound.

- P035-007 is implemented and **partial** on 2026-10-16. Account durable reception
  proceeds independently of per-room jobs and deferred admission. Two fair history
  workers use bounded requests and durable backoff; operator controls require
  local authority and revision CAS. Replay uses retained local admission receipts,
  and UI presents local sequence with recovered-history metadata. Four focused
  cases on unmodified Synapse qualify blocked/hung/rate-limited history isolation,
  confidence-0.5 host signing, restart and replay at clean Node `5d5392b2` /
  Orbidocs `b3813122`. The 181979-byte archive qualifies identically before/after
  extraction; all earlier refusals remain retained. Full 30-Matrix/five-SQLite,
  large fairness, Whisper and separate full-PDU gates wait for P035-009, due
  2026-11-14. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-16-room-recovery-focused/README.md`.
  Agora remains partial; this focused proof does not close P035-007.

- The 2026-10-16 restart review fixes silent skipping of still-bound,
  noncanonical publication topics: durable active bindings hydrate the sink before
  first sync and remain the receiver's sole authority. Three conformance
  regressions pass; fresh five-case focused Synapse qualification passes at clean
  Node `b0a44ade` / Orbidocs `aee179e`: actual non-limited sync after restart,
  unchanged binding, no topic reuse, B API/index, valid signature and replay. The
  complete 192528-byte set has identical loose/extracted qualification. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-16-room-recovery-restart/README.md`.
  Idle worker polling is one second; the future full profile has 31 Matrix/five
  SQLite cases and stays gated by P035-009. P035-010 owns explicit excessive
  Retry-After handling. Earlier frozen qualification is unchanged.

- Full continuation on 2026-10-19 closes P035-007/009/010 for
  `per-room-recovery-v2`: 34 Matrix and five SQLite cases at clean Node `1bc523a6`
  / Orbidocs `5993f7d0`. Independent room recovery, two 640-record held histories,
  deferred and late-local-expiry admission, excessive 429 blocking/CAS, restart
  and source replay qualify with continuing sync/publication. Both Node and stock
  Synapse room-v10 PDU gates pass: 2041 Node full PDUs, maximum 49927 bytes.
  Confidence-0.5 gossip and permitted Whisper families retain exact author bytes.
  The complete 16511847-byte retained set and fresh external retrieval qualify
  identically; Git holds 2282442 bytes of controls with payload external. Explicit
  192 MiB compression preserves the same tar under the unchanged 256 MiB decoder
  ceiling and 16 MiB cap; default remains 128 MiB. The original default-profile
  retention refusal preserves its successful runtime result. Earlier dated scope
  stays frozen. One local store is not independent backup; Agora remains partial,
  with federation, nym issuance, all Whisper and release/production gates separate.
  Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-19-room-recovery-full/README.md`.

- Review closure (2026-10-19) separately qualifies four focused delay cases at
  clean Node `ac386090` / Orbidocs `fbba8e73`, reviewed qualifier `121c19fb`.
  The 24 h credibility ceiling preserves credible floors; exact u64 maximum and
  ten-year limits have an audited, reasoned, host-local task/binding CAS escape.
  Restarts, continued confidence-0.5 live delivery and exact-source replay pass.
  Complete retained/retrieved proof is 142758 bytes; it renews neither full PDU
  gates nor the frozen 34/five campaign. Original unsuccessful attempts now have
  externally retrieved cause-only capsules, never full qualification. P035-011
  gates larger campaigns on source deduplication; P035-012 owns an independent
  copy/manual pre-release fresh verify, P035-013 owns S039/bulk actions. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-19-delay-credibility-focused/README.md`.

- P035-011 closes on 2026-10-20 at clean Node `ee64042f` / Orbidocs `a2addea1`:
  all 34 Matrix/five SQLite cases on unmodified Synapse 1.162.0, room v10, preserve
  exact author bytes, full PDU coverage, confidence 0.5 and the existing Whisper
  signal/trace/threshold families through restart and replay. Same-capture
  legacy/source values and non-representation facts agree; ordinary qualification
  is identical before/after archive extraction and fresh external retrieval.
  The set retains 2048 indivisible PDUs and 2048 independent stored-row artifacts;
  all 2041 Node PDUs fit 65536 bytes, maximum 49927. Complete retention is 15220597
  bytes with the default 128 MiB XZ dictionary and unchanged 256 MiB decoder bound;
  compact Git controls are 5878 bytes versus the earlier 2282442. Detailed indexes
  and exact reports remain in the complete store, with explicit digest pins in Git.
  Aggregate new public proof metadata is 49484 Git bytes, including the runtime
  controls; conservative whole-collection charging is 15264203 bytes within 16 MiB.
  The prior historical gate is private-candidate storage conformance at
  `3b06e1b4` / `51de82e9`, retained as a small report referencing the original frozen
  input rather than another full archive. It does not renew this runtime.
  Dual-write timing observations (7.211888 s / 35.0048 s) do not replace
  the historical fairness baseline or establish bounds. At that checkpoint P035-012/013 remained open;
  Agora remains partial and one local store is not an independent backup. No
  federation, nym issuance, all-Whisper or release/production claim follows.
  Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-20-source-observations/README.md`.

- P035-012 closes on 2026-10-20 for operator-adopted mirrored primary-media-loss
  protection. Clean Node `dc996b24` / Orbidocs `83c77609` freshly recovers eight
  exact bundles (32517795 original file bytes per logical store) while the OS denies
  primary/previous-capture access. Four full/focused qualifications and four
  cause-only results remain exact. A separate clean Node `70d507cb` release
  rehearsal verifies both locations and the v2 outer gate binds candidate, attempt,
  inventory, policy and trusted tools; changing the attempt refuses. Other release
  checks remain unqualified. The mirror shares one primary medium and has another
  separate online member, as explicitly accepted by the operator; shared host/site
  and mirror-management risks remain. Auxiliary originals retain their original
  results without deletion, and no new Matrix runtime is claimed. P035-013 was open
  at that checkpoint; Agora remains partial. Evidence:
  `node:docs/evidence/matrix-opaque-envelope/2026-10-20-replica-recovery/README.md`.

The 2026-10-20 custody review explicitly limits P035-012 to observed mirror health
and manual verification. P035-014 subsequently qualified optional session-bound topology/sample checks,
stale supervision and S039 notifications on 2026-10-23; see
`node:docs/evidence/matrix-opaque-envelope/2026-10-23-replica-supervision/README.md`. Temporary originals are not durable
second copies. The operator-authorized branch integration prerequisite is now
validated against current primary baselines, with preserved frozen evidence,
ledger/MVP ownership and budgets. Full workspace and affected fixture checks,
documentation gates and fresh pre-closure evidence reads are recorded at
`node:docs/audits/WHISPER-INTEGRATION-2026-10-20.md`. P035-013/014 were open at that integration checkpoint; their later focused
qualifications remain separate from repository integration and release readiness.
The dated review supplement at
`node:docs/evidence/matrix-opaque-envelope/2026-10-20-replica-review/README.md`
records a new clean-checkout sixteen-read rehearsal and a 336181-byte observed
retention-refusal capsule, also freshly verified at both stores. The original
successful runtime result and initial capsule publication refusal remain unchanged.

### Public Evidence Retirement Lifecycle

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md#predictable-evidence-retirement-contract-2026-10-26`

P035-015 separates three storage effects: cleanup of non-evidence derived material,
retirement of one evidence replica, and retirement of the last retrievable evidence
bundle. The Node public-evidence retention maintainer owns the exact catalogue and
may propose digest-bound dry-run plans. Claim and release owners own their dependency
bindings and holds. A reviewed local operator decision may authorize one exact plan;
the executor gains no general selection authority.

The catalogue and its append-only plan, decision and receipt facts must preserve
immutable evidence identities and historical outcomes. Missing classification,
dependency coverage, replacement qualification, current protection or active-use
facts fail closed. Age, size, failed/refused status and informal usefulness may
trigger review but cannot authorize deletion.

S020 may schedule bounded catalogue checks, dry runs or plan verification, but it does not interpret
evidence, release holds, approve retirement or repair storage. Node provides the
bounded deterministic read-only catalogue, dry-run, exact-plan and structural
decision/receipt validators. The separate opt-in local operator runtime authenticates
owner/reviewer signatures, binds the executor to adopted OS custody, durably consumes
one exact plan and decision, applies bounded physical effects and independently
observes their outcome. Reviewed complete membership inventories derive the strongest
classification; incomplete coverage, current holds and unknown facts refuse.

P035-015 is complete for the qualified local operator profile recorded in
`node:docs/evidence/evidence-retirement/README.md`. Real filesystem retirement,
quarantine/restore, ordinary replacement qualification, replica reads, separate
post-action verification and process-death/restart inspection run on the recorded
macOS host with synthetic fixture bytes. The final-delete policy clock and selected
fault cuts are controlled. Exact working-source digests are retained; a clean
committed checkout or acceptance on every supported operating system is not claimed.

The authority-adoption chain retains one consumed namespace across key/tool renewal
and rejects superseded authority. Partial or missing receipts preserve uncertainty
and require a new reconciliation catalog and decision. The local administrative
profile assumes exclusive custody among cooperating processes under one OS uid;
hostile same-uid/root processes and hardware power loss are outside its qualification.
Legacy production stores retain P035-009 protection until their owners supply the
relevant complete sources, trust adoption and exact signed plans. Software completion
does not classify or retire their existing bytes, renew transport evidence or promote
global Agora/release readiness.

Recurring policy may propose already classified cache or reproducible-derivative
candidates. S020 may execute only a separately approved, unexpired exact plan;
elapsed time or policy match is never standing deletion authority. Quarantine is
a reversible, verified terminal state for that plan. Final deletion requires a
fresh catalogue, plan and decision after the bound not-before time.

Creation-time producer metadata is now automatic in the shared archive-retention,
cause-capsule and store-publication helpers. It binds membership, identities,
campaign, recording time and explicit ownership; custody remains a separate fact.
Incomplete dependency/hold coverage and unresolved recovery stay protected. These
facts prepare review, not adoption or approval. A pre-production executor review
also adds a post-effect replacement-refusal regression: a failed final ordinary
check must retain `partial`, even when all physical deletions already happened.
See `node:docs/audits/EVIDENCE-RETIREMENT-REVIEW-2026-10-26.md` and the new qualification
supplement linked from the evidence index; earlier reports keep their source scope.

The Agora topic-record sweep below is a separate product-data lifecycle. Its
`max_age_secs`, `max_count` and periodic eviction authority apply only to admitted
Agora records under per-topic policy. They MUST NOT select, classify or delete public
acceptance evidence, evidence replicas, refusal capsules or unknown filesystem
material.

### Retention Policy Sweep

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Responsibilities:
- run a periodic sweep per configured `retention_sweep_interval_secs`,
- evict records older than `max_age_secs` per topic,
- trim topics exceeding `max_count` entries,
- preserve canonical-role durability contracts where applicable.

Status:
- `done` in the Node reference implementation. `agora-service` starts the
  configured retention sweep over per-topic retention policies.

### Domain Accepted-Fact Adapters

Based on:
- `doc/project/40-proposals/023-federated-offer-distribution-and-catalog-listener.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/60-solutions/031-seed-directory/031-seed-directory.md`

Related schemas:
- `agora-record.v1`
- `service-offer.v1`
- `node-advertisement.v1`
- `seed-capability-registration.v1`
- `capability-passport-revocation.v1`

Responsibilities:
- keep `agora-record.v1` as the generic public/federated envelope, not as a
  home for domain policy,
- emit accepted Seed Directory facts as records:
  `seed.node-advertisement.accepted`,
  `seed.capability-registration.accepted`, and
  `seed.capability-revocation.accepted`,
- emit provider service-offer snapshots as `offer-snapshot` records,
- replay those records into domain projections (`SeedDirectoryStore`,
  `ObservedCatalogStore`) rather than making discovery or marketplace clients
  query raw Agora topics,
- treat `offer-snapshot` as the durable public/federated publication record,
  not as the full source of truth for a provider's standing offer,
- preserve offer provenance during replay so marketplace trust admission can
  use the provider participant id, provider node id, record author,
  publisher/origin node id, topic key, record id, observation time, and inner
  `service-offer.v1` signature verification result,
- let the domain engines continue to own passport checks, sovereign policy,
  trust admission, TTL/sequence semantics, endpoint joins, and query shape.

Status:
- `done` for the reference adapter layer. `seed-directory::agora` maps accepted
  Seed Directory advertisements, capability registrations, and revocations to
  `agora-record.v1` and can replay them into the existing store. `catalog::agora`
  maps `service-offer.v1` snapshots to `offer-snapshot` records and can replay
  them into the observed catalog projection. The schema gate recognizes these
  content schemas in strict Agora content-validation mode. M2 uses
  deterministic-as-of-record-acceptance replay: domain projections trust records
  already accepted by the local relay, with revocation freshness checked at the
  publish/ingest boundary. Local authoritative stores remain local; observed or
  federated read models use `agora-primary` replay where configured.

M2 replay-fed projections cover this canonical domain set:

- Seed Directory accepted facts,
- Offer Catalog observed/federated snapshots,
- moderation markers,
- comments,
- resource opinions,
- public gossip.

Seed Directory and Offer Catalog carry hard equivalence tests because both have
pre-Agora domain stores. Agora-native domains (moderation markers, comments,
opinions, gossip) use fixture replay tests into an empty projection store instead
of inventing a legacy model. The reference implementation exposes projection
status and domain query endpoints under `/v1/agora/projections/*`; operational
diagnostics include counters for malformed/skipped/rejected/deferred records,
cursor pruning, cursor state, last error, and last successful replay age.

## Proposed direct distribution

[P035](../../40-proposals/035-agora-topic-addressed-record-relay.md#f2f-delivery)
retains the original relay handoff. For F2F01, F2F05 and F2F07 compare
the verified author record across paths. A direct observation belongs
to the local viewer and cannot supply relay readback, create a public
thread entry or trigger synchronization.
Test [both handoffs](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#plans)
on a combined peer and relay node. Route a reserved local copy to its
exact owner before any generic ingest handler. Compare relay indexes
and P035 submission counts across direct retries.

In F2F03 reuse envelope and family validation before the receiver's
[local decision](../../40-proposals/042-inter-node-artifact-channel.md#f2f-disposition).
Keep `agora.record.ingest` on the relay path. In F2F09 rotate a local
comment or opinion and verify that an independent relay observation,
thread position and revision chain survive.

Use [FI02](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi02)
to compare live relay counters before and after direct admission.
Run the ordinary ingest control separately to prove the observer
detects a write. In [FI06](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi06)
reject a bad author signature even with a valid transfer digest.

## May Implement

### Agora Relay Capability Passport

Based on:
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Related schemas:
- `capability-passport.v1`

Responsibilities:
- advertise `agora.relay` as a capability offered by this relay for
  federation-scoped discoverability,
- expose the relay endpoint, supported topics, and relay role through the
  passport payload,
- remain optional: a relay without an `agora.relay` passport is still a valid
  local relay (see proposal 035 §5.7).

Status:
- `optional`

### Proxy-Key Delegated Signing

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`

Related schemas:
- `agora-record.v1`
- `key-delegation.v1`

Responsibilities:
- accept sign requests that carry a `DelegationProof` instead of signing with
  `PrimaryParticipant`,
- verify the proof through a pluggable `DelegationProofVerifier`
  (fail-closed fallback by default; capability-bridge verifier in production),
- bind the proxy public key to the record, keep the principal's participant
  id as the author, and attach the inline proof so verifiers can check the
  delegation without remote lookups.

Status:
- `done` for M2b verification parity: envelope fields, fail-closed verifier
  hook, capability grant, bridge verifier, delegated examples, Rust
  service/relay accept paths, `records.sign` with `key_delegation`, Rust
  Matrix-only ingest parity, and host `agora.record.verify` capability for
  non-Rust middleware are implemented. Bundled Python middleware has a
  `HostAgoraClient.verify_record()` helper for that verifier, and committed
  delegated fixtures assert the same decisions across Rust, Matrix, SQLite
  replay, and Python host-capability transport. M3 adds high-level
  `agora.record.admit` as a read-only host capability that composes verifier
  output with content-schema checks, optional publish/subscribe profile checks,
  and node-local authority-policy evaluation for supervised middleware
  diagnostics.

### Replay-Fed Public Domain Projections

Based on:
- `doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/60-solutions/008-agora/008-agora-dir-simplify-impl.md`

Related schemas:
- `agora-record.v1`
- `plain-comment.v1`
- `comment-thread-policy.v1`
- `resource-opinion.v1`
- `public-gossip.v1`
- `moderation-marker.v1`
- `agora-public-rejection.v1`
- `reputation-snapshot.v1`

Responsibilities:
- replay accepted public Agora records into local read models without querying
  raw topics from domain logic,
- keep comments, opinions, public gossip, and moderation markers in separate
  tables while sharing cursor and diagnostic mechanics,
- preserve orphan queue behavior for comments/opinions and deterministic
  promotion when parents arrive,
- clamp gossip TTL/decay through local projection policy,
- expose operator and API status for projection health.

Status:
- `done` for M2 reference mechanics. The Node implementation uses
  `<agora_data_dir>/agora-projections.v1.sqlite`, projects comments/thread
  policies, resource opinions, public gossip, and moderation markers, and
  exposes `/v1/agora/operator/projections/replay` plus read-model query surfaces
  under `/v1/agora/projections/*`. Public moderation markers remain signals:
  M2 does not define automatic hide/delete policy from marker content.
- The M2 baseline does not close every domain-consumer gap:
  [P026-001–003](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#implementation-tracker)
  closed basic generic resource authoring, pair-only opinion reads and recoverable
  full-domain rebuild on 2026-10-12. The retained Story-008 open-references proof
  (`node:docs/evidence/open-references/README.md`) covers SQLite and two Matrix
  clients on one homeserver, including B `/sync` indexing before projection,
  no-JS forms and restart/replay. Its DTO derives `subject/key` from the BINARY
  pair lookup; signed historical facts remain unchanged. New authoring has eight
  references and the historical object-carrier 48 KiB budget. Opaque v2 Matrix
  creation separately uses 36 KiB. Historical P026 Matrix
  gossip qualification covers integer JSON numbers only (`confidence=1`), because
  Matrix canonical JSON cannot carry ordinary fractional confidence in the
  envelope object. [P035-004](../../40-proposals/035-agora-topic-addressed-record-relay.md#matrix-carrier-tracker)
  separately qualifies opaque v2 confidence 0.5 and its recalculated full-PDU budget;
  [P026-004](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#pruned-source-continuation)
  owns explicit carry-forward after retention. Broader discussion surfaces remain;
  [Agora P17](008-agora-backlog.md#p17-public-gossip-resource-links) separately
  tracks public-gossip related-link projection and navigation.

<a id="planned-assessment-exposure-and-round-projections"></a>

### Local Assessment Exposure and Deferred Round Projections

The bounded local-SQLite exposure pilot is implemented and qualified separately
from the earlier opinion runtime checkpoint. The wider continuation is `partial`,
owned by [P026 section 6 and P026-005–011](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#6-assessment-exposure-and-sealed-rounds).
The [2026-10-24 checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-evidence-checkpoint-2026-10-24)
separates the four frozen contracts, implementation and focused tests from nine
real local host/API/UI/CLI cases and JavaScript/no-JavaScript Chrome acceptance.
Agent and notification owner fixtures retain their component/scripted-host scope.
P026-006 is done for local policy/private facts; P026-005/007/008 remain partial,
and sealed rounds remain planned. Earlier SQLite/Matrix opinion qualification
retains its original scope. The [review checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-review-evidence-checkpoint-2026-10-24) records monotone commands, bounded author isolation, default route refusal and the new source-pinned local runtime; wider qualification remains partial.

Keep `agora-service` read admission and exposure as separate steps:
`admit -> expose -> render`. `node:agora-service/src/opinion_query.rs` already
accepts a per-topic admission callback and consumes raw `OpinionPage` values;
reuse this seam without encoding `withheld` as authorization refusal or leaking
inaccessible record existence. Decide exposure before peer pagination, ranking
and metadata construction. The first slice exposes a viewer projection with up to 100 entries per own/peer
lane to UI, CLI and registered Agent/notification adapters. Mixed raw
reads, details/search/exports and streams refuse access without a viewer-safe
binding; richer pagination and inspection require separate qualification. Hidden
peer data must not alter counts, cursors, ETags, ordering or notification activity.
The active profile currently requires local SQLite. This remains a local-display
guarantee, not confidentiality from other public relays.

`agora-projections` remains rebuildable from admitted relay records. Private
viewer encounter/unlock/release facts belong to a separate S028 service-owned
temporal recovery domain, never to `ProjectionStore` or its rebuild/swap.
Replay and retention must not manufacture an unseen/independent viewer.

The later round projection verifies four dedicated assessment kinds, the signed
barrier's exact set and per-commitment outcomes before emitting opinion views.
Do not mutate `OpinionView` into a lifecycle engine or index unknown reveals as
ordinary opinions. Reuse canonical-json/crypto, existing signer, kind contracts,
admission, CAS/outbox and P035 transport binding; do not create another relay.
Barrier references bind evidence but do not prove global publication time.
Private panel/Corpus bindings need not publish their payloads into Agora.

Track implementation and evidence only in P026-005–011; S008 retains this owner
mapping, not a duplicate tracker. Urgent protection and appeal remain available
through P026's admitted, rating-free exception paths.

### Agora M4: Story-005 Public Signal Closure

Based on:
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/60-solutions/011-whisper/011-whisper.md`

Related schemas:
- `agora-record.v1`
- `whisper-signal.v1`
- `whisper-interest.v1`
- `whisper-threshold-reached.v1`
- `association-room-proposal.v1`
- `public-gossip.v1`

Responsibilities:
- use Agora as the public/federated substrate for disclosure-safe Whisper/public
  signal records without making Agora the owner of Whisper semantics,
- carry `whisper-signal.v1` directly for the M4 public/federated smoke rather
  than substituting generic `public-gossip.v1`,
- keep private/direct or `private-correlation` whispers off public Agora topics,
- replay accepted public Whisper signals into a domain projection with cursor,
  lag, malformed/skipped/rejected/deferred diagnostics,
- derive deterministic threshold state from compatible public/federated signals
  using the M4 rule: two distinct eligible nodes, same `topic/class`, same
  `signal/similarity-key`, bounded time window,
- emit deterministic `whisper-threshold-reached.v1` and
  `association-room-proposal.v1` records as projection-authority-signed,
  issuer-scoped derived claims while preserving explicit human opt-in,
- prevent derived-record loops with deterministic derived ids, source-record-kind
  exclusion, and derivation refs,
- treat threshold/proposal artifacts as replayable public meta-signals and
  coordination records, not as `public-gossip.v1` social narratives,
- keep `public-gossip.v1` as an explicit publication act that can be produced
  independently or after opt-in association, but never automatically from a
  threshold/proposal projection,
- provide a three-node laptop smoke where node A and node B submit similar signals
  and node C runs the Agora relay/server.

Status:
- `done` for M4 in the Node reference implementation. The public/federated
  direct-HTTP smoke path is implemented: node A and node B submit
  nym-authored, signed `whisper-signal.v1` records to node C's Agora service,
  and node C projects signal, threshold, and association-room proposal state.
  Agora verifies inline-first nym proofs at the envelope/policy boundary,
  rejects private/direct-only Whisper signals on public Agora topics, emits
  deterministic `whisper-threshold-reached.v1` and
  `association-room-proposal.v1` records through the host signer, and prevents
  derived-record loops through source-kind exclusion and deterministic
  derivation ids. Story-005 now has a three-node laptop operator pack with
  durable profiles and English/Polish runbooks. Matrix-backed Agora sync parity
  is covered separately so Matrix remains a transport, not a trust source.
  Story-009 Agora-primary smoke remains the regression guard for the existing
  Agora substrate.

### Later Whisper epochs (DOK-01 r1) {#later-whisper-epochs-dok-01-candidate}

Under [P035 admission](../../40-proposals/035-agora-topic-addressed-record-relay.md#epoch-admission)
adopt the next grant without a restart. Replay old records on
their original evidence. Check each new relation against its
epoch and separate current status from historical admission.
EC03–06 cover rollback, mixed use, a missing target and retained
weight after a stop on new intake. Replay
on SQLite and Synapse before extending the earlier evidence.

### Standing authors after Alpha (proposed)

[P035-022](../../40-proposals/035-agora-topic-addressed-record-relay.md#persona-admission)
would reuse signed records and [P112 operation proofs](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#linkage).
Validate the author and exact use at intake and readback. Preserve
detached rating advances and thread openings across retries, copies
and restart. Recheck the phase for the exact primary pair and the
reply deadline. Apply the [P026 viewer gate](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#rating-results)
before exposing aggregates. An expired rating has no current weight
and a closed thread allows only history.
Keep the private comparison separate from final record ID verification.
Agora receives no private tag, tag digest or refusal trace. In NP04
the relay and readers see the same events for a refused second rating
as for an abandoned local draft. A common author key grants no extra
visibility or weight.

Under [P112-018](../../40-proposals/112-nymosium/persona-proof-feasibility.md#commit)
the producer waits for the private decision to commit before handoff.
In NP05 verify that partial preparation produces no relay submission.
In [all four trials](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#profiles)
keep target checks at Agora. In `H` and `H+hold` verify a new grant
and a cached grant against one current status round without
contacting eligibility after qualification. Test a local hold at Q
only in `r2+hold` and `H+hold`. It changes no rating, thread, index
or cursor at the relay. The same relay must still admit an unrelated
author's valid submission. An unpublished committed line grants no
visible succession. Without a verified edge defer the change through
thread close.
In NP06 reject detached evidence for a different final ID. Run
NP03–NP07, NP09 and the
[NP10 handoff](../023-artifact-delivery/023-artifact-delivery.md#persona-handoff)
before enabling each route. No additional author kind is active here.

### Independent H release after Alpha (review only)

For [P035-023](../../40-proposals/035-agora-topic-addressed-record-relay.md#h-release-review)
and [P015-017](../../40-proposals/015-nym-certificates-and-renewal-baseline.md#h-release-authority)
use the [P112-027 E reference](../../40-proposals/112-nymosium/hidden-use-finite-experiment.md#references).
Apply the frozen r1 checks [EP01–EP08](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#acceptance)
and [ER01–ER08](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#acceptance)
to the same inputs under separate owners. Test two independent
readers against the same approved payload, audience and evidence
at ordered commitment. Substituting a different issue or
relying on a relay receipt alone must fail.
No reminder, invitation or private source count is authority
to publish. The finite reference adds no relay capability.
Before protected execution review the sealed carrier and reader
paths under the [E procedure](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews).
Bind current evidence coverage to the ordered decision. Verify the
approved projection locally, including signer trust and the
exact audience. Never use relay admission time as commit time.
After clearance repeat on the nominated artifact for
[HP04 and HP07](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#routes)
and independent [HR06 review](../../40-proposals/104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance).
Check the same committed bytes after a lost receipt and refusal
of a changed retry. Preserve separate evidence for both readers.

### Agora Post-MVP: Whisper Trace Carrier Contract

Related schema:
- `whisper-trace.v1`

Agora may carry public or federation-scoped Whisper trace statements under:

- `record/kind = "whisper-trace"`,
- `content/schema = "whisper-trace.v1"`,
- `topic/key = ai.orbiplex.whisper-traces/<trace-kind>`.

Agora remains a signed record carrier and schema/disclosure gate. It does not
turn a trace into a receipt, validate an opaque sender-local consent decision,
or project trace statements into Whisper similarity and threshold state.
Public ingress must reject `private-correlation` traces and must not infer that
digest-only disclosure is anonymous or non-sensitive.

Status: `implemented`. Agora registers the trace record kind and schema, enforces
the conventional public topic and disclosure posture at ingress, and exposes a
metadata-only list/detail projection that is excluded from Whisper signal
threshold and association state. Story-005 proves the public carrier together
with a private AD/INAC trace using the same signed envelope family.

### Projection Authority for Derived Records

Derived public records are signed by a projection authority. In M4 the authority
may be the local projection node or a short-lived delegated projection key, but
that is an implementation choice, not the permanent protocol model. The derived
record is an issuer-scoped claim that a deterministic projection rule was applied
to listed source records; it is not a global social-truth assertion.

Root authority configuration establishes which identities may grant projection
publication rights. Routine derived records should be signed by operational
delegated keys whenever possible, keeping long-lived authority material out of
the hot path.

The contract must remain compatible with future committee authority. A later
static committee or reputation-selected committee can sign the same derived
records by carrying inline selection and quorum proofs in derivation/authority
metadata. This lets local policy move from "trust this projection authority" to
"trust this quorum of community-trusted authorities" without changing the
meaning of `whisper-threshold-reached.v1` or `association-room-proposal.v1`.

### Operator-Local Rejection Feed

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Responsibilities:
- persist local rejection diagnostics without publishing a public rejection
  oracle,
- keep request bodies, passports, proof bundles, and internal policy traces out
  of the store by default,
- expose bounded operator diagnostics through the Agora service status/API.

Status:
- `done` for M2b. Rejections are stored in
  `<agora_data_dir>/agora-rejections.v1.sqlite` and exposed through
  `/v1/agora/status` and `GET /v1/agora/operator/rejections`. The default store
  is digest-only; payload capture, if ever enabled locally, is an operator
  debugging mode rather than a public protocol feature. A public rejection feed
  is explicitly out of scope for M2/M2b.

### Correlated Action Trace

Based on:
- `doc/project/30-stories/story-008-cool-site-comment.md`
- `doc/project/50-requirements/requirements-014-resource-opinions.md`

Responsibilities:
- correlate the local resource-opinion flow across daemon capability lookup,
  Agora signing, ingest, duplicate ingest, subject query, and record fetch,
- keep the canonical trace in daemon-owned append-only storage under
  `trace/agora`,
- use `X-Orbiplex-Correlation-Id` as the caller-supplied correlation seam,
- reject trace append payloads that are malformed, oversized, or contain
  sensitive-looking keys,
- expose append degradation in `/v1/agora/status` without coupling Agora to the
  daemon's storage internals.

Status:
- `done` for Story-008 hard-MVP. The daemon exposes module-authenticated
  `POST /v1/host/capabilities/agora.trace.append` for the supervised
  `agora-service`, instruments `GET /v1/host/capabilities/agora.relay`
  lookup, and exposes operator readback through
  `GET /v1/traces/agora?correlation_id=...&record_id=...&limit=...`.
  Malformed or policy-rejected trace appends fail as HTTP 422, while daemon
  storage failures fail as HTTP 500; `agora-service` counts failed append
  attempts and reports trace status as `ok` or `degraded`.
  The public Agora API itself remains storage-agnostic: it emits events through
  the host capability channel and never writes the daemon commit log directly.

### Org Authority Custody

Org authority roots do not name "keys that may publish" directly. They name an
organization identity that may establish authority under a referenced custody
policy:

```json
{
  "id": "org:...",
  "kind": "org",
  "custody_policy_ref": "org-custody:example:v1",
  "namespaces": ["ai.orbiplex.reputation/**"]
}
```

The referenced `org-custody-policy.v1` artifact defines which participants or
keys may authorize `agora-authority` actions and whether the rule is
`any-authorized` or `threshold`. Threshold rules require an inline
`org-custody-decision.v1` bundle carried beside the key-delegation proof. The
decision bundle signs the target record digest, policy ref, org id, purpose,
topic key, and optional delegation id; duplicate signers count once. Unknown
policy refs, unknown modes, missing decisions, target mismatches, and
insufficient quorum fail closed.

M2b implementation status: `agora-service` loads `org_custody_policies` from
its runtime config, resolves `custody_policy_ref` fail-closed, validates
`org-custody-policy.v1` and inline `org-custody-decision.v1` through the Node
schema gate, and has regression coverage for valid threshold, missing signer,
duplicate signer, signer outside policy, target digest mismatch, unknown
policy ref, and unknown mode.

### Aggregate Status Surface

Based on:
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Responsibilities:
- expose `/v1/agora/status` with relay role, configured topics, backend
  health, last sweep timestamp, and outbound Matrix transport state,
- remain cheap, cacheable, and suitable for operator inspection.

Status:
- `optional`

## Future Hot-Path Optimizations

The v1 loopback HTTP shape is acceptable for record traffic where the
per-record cost is already dominated by Ed25519 signing and backend
durability — story-008-style comments are a representative example. For
producers that emit records at a rate where loopback round-trips become
the dominant cost (any high-frequency, bounded-latency record source),
two deferred options are available without changing the envelope, the
signing domain, or the `record/id` formula.

### Batch Ingest

A single `POST /v1/agora/records` can accept N records in one request
instead of one. The loopback round-trip amortizes across the batch, and
after roughly fifty records the per-record transport cost falls below
the per-record canonicalization and signing cost. This is the dominant
optimization in comparable systems and keeps every other contract
untouched: topic ACL, content-schema validation, signature verification,
and idempotent persistence are applied per-record inside the batch, and
the backend still sees one-record-at-a-time semantics. If the v1 HTTP
surface does not already accept batched bodies, this should be a small
dedicated proposal rather than a change to proposal 035.

### Agora as In-Process Daemon Library

The solution contract (see `Scope` above) explicitly allows Agora to run
either as a supervised separate program or as an in-process module of
the daemon. Moving the in-process shape from "allowed" to "delivered"
removes the second loopback hop: producers still speak HTTP to the
daemon over loopback, but the daemon resolves `agora.relay` to an
in-process call into `agora-core` plus the configured relay backend,
rather than to a second HTTP client pointed at
`orbiplex-node-agora-service`.

The cost is a narrower deployment envelope:

- Agora must be built in the same language as the daemon. Today this is
  Rust for both, so the constraint is not binding.
- Independent restart of the relay is lost; relay lifecycle is fused
  with the daemon's lifecycle.
- Operator-visible component boundaries shift: `middleware.agora` stops
  being a separately supervisable process.

For the smallest useful deployment described in proposal 035 §5.7
(local-only, one node, one relay, no passport, one topic, one author)
the in-process shape is arguably a better default than the supervised
binary: it removes a process, removes a port, and removes the second
loopback hop, while preserving every observable semantic of the relay.

Neither optimization is required for v1, and neither changes the
`agora-record.v1` envelope, the `agora.record.v1` signing domain, the
`record/id` formula, the topic ACL semantics, or any consumer-visible
capability contract. They are orthogonal knobs on transport cost, not
on meaning.

## Out of Scope

- per-kind semantic interpretation (opinion meaning, comment threading,
  whisper thresholds),
- listener-side filtering, automatic moderation decisions, or reputation
  weighting,
- payment / settlement of record ingest,
- long-running workflow execution driven by record content,
- replacement of the seed directory or the offer catalog — those are
  separate relay roles that may later migrate onto Agora but do not today.

## Consumes

- `agora-record.v1`
- `resource-ref.v1`
- `moderation-marker.v1`
- `capability-passport.v1`

## Produces

- `agora-record.v1`

## Related Capability Data

- `agora-caps.edn`

## Notes

Agora may be implemented as an in-process module of the daemon or as a
separate supervised program/process attached to Node through explicit
contracts. The v1 delivery is a supervised Rust binary
(`orbiplex-node-agora-service`) reached on loopback, announced by the daemon
under capability id `agora.relay`; solution semantics are stable either way.

The smallest useful Agora deployment is local-only: one node, one relay, no
passport, one topic, one author. Proposal 035 §5.7 explicitly treats this as a
first-class configuration rather than a degraded fallback. Story-008
exercises exactly this shape end-to-end.

Federated deployment layers on top without replacing the envelope or the
signer contract: the same `agora-record.v1`, the same `agora.record.v1`
signing domain, the same `record/id` formula. The only thing that grows is
the number of relays and the topology that capability-routing resolves to.

## Recovery attention focused qualification (2026-10-23)

P035-013 is qualified at clean Node `885a78fd` / Orbidocs `b16312f6`: 12 focused
stock Synapse room-10 cases and five SQLite controls (four runtime, one conformance).
Agora owns transactional redacted attention facts and receipt-backed commands;
the host S020 adapter projects them into S039 without granting authority. Current
operator checks, original CAS, bounded partial batch results, credible floors,
labelled crash/reply loss, restart and carrier/S039 replay pass. Exact author bytes
and all 35 complete new PDUs retain separate Node/homeserver gates.

The 357,068-byte XZ-128-MiB set has identical source/legacy, extracted and fresh
qualification at both adopted stores; the original observed journal-lineage defect
remains a cause-only refusal. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-23-recovery-attention/README.md`.
This focused profile does not renew the historical 34-case Matrix transport
qualification, qualify federation or OS notifications, close P035-014, or change
Agora's global partial status or release readiness.
