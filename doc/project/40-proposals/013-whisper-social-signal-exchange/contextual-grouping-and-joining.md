# Contextual Grouping and Deliberate Joining

Owners: P013-DFR-001, P013-ADC-002, P013-DFR-004, P013-ADC-006.
P015 owns certificate, profile and private issuance admission. P091 owns
configuration composition and retained resolutions. P035 owns relay
admission, source evidence and publication provenance. S026 owns case
continuity keys. S023 owns private delivery and retry.

## A. Vocabulary and author approval

Whisper distributes a factory `whisper-decorrelation-vocabulary.v1`. P091
composes identified terms and versioned rules, including an empty base and
explicit retirement. Existing term ids retain their P046 topic keys.
Local ids are namespaced. A missing factory term produces typed diagnostics.
Readers and authors use the same admitted snapshot. P091 admits complete
source files before retaining the vocabulary declarations. The pin
retains only those declarations and their order. Changing unrelated
settings cannot change the pinned resolution. The vocabulary, its
version and its digest stay local.

The Whisper owner commits one local pin for each (profile digest, epoch).
The pin binds the exact retained P091 resolution id and digest, with activation
time. A restored or concurrent participant must observe that same pin.
Factory updates take effect at epoch activation. Missing pinned input means
unavailable. Keep the pin and its dependency through 13 epochs and any later
consumer replay deadline or authorized hold. This is a configuration
retention horizon.

The operator route `POST /v1/identity/nym-issuance/grouping-preview`
selects an already adopted profile and derives a criterion from its
current epoch pin. Both language renderings and typed local advice are
private to the session. This route supplies the context needed for
certification and authoring review. It grants no consent or signing use.

The grouped source preview uses
[`nym-authorship-preview.local.v3`](../../../schemas/nym-authorship-preview.local.v3.schema.json)
on the operator route `POST /v1/identity/nym-issuance/authoring-preview-grouped`.
The host checks the independently issued certificate and replays the
existing pin, then freezes the private criterion with the ordinary
authorship intent. Sign and readback verify the exact pin in that
sealed checkpoint. The source's sealed workflow keeps the pin's identity
private, and binding a case extends the pin through its retained horizon.

The private `whisper-correlation-descriptor.v1` contains the rule id and
version and ordered, typed, normalized fields. Its key is `gk1:` followed by
unpadded base64url of SHA-256 of JCS over
`["orbiplex.whisper.grouping.v1", rule-id, rule-version, normalized-fields]`.
The renderer consumes the descriptor and leaves its preimage unchanged.
A frozen rule version binds the normalization definition. Golden vectors at vocabulary admission exercise the definition. An anchored
version-to-definition binding also refuses changed definitions accompanied
by mutually consistent replacement vectors. A local rule carries an author warning.
The approved private original binds the exact descriptor, rule identity
and normalization digest. The holder verifies the binding and derives
the key independently. Public material carries the allowed context fields.

Gate A qualified on 2026-11-29 on two independently configured nodes.
It covered equivalent and distinct inputs, the private operator preview,
independent holder verification, descriptor substitution refusal and an
in-epoch configuration update. Restart and the observed epoch boundary
preserved the exact earlier pin. The run used an ordinary v3 certificate
and a SQLite full-record anchor. Loose, extracted and fresh reads from
both adopted stores produced the same result. The shared vocabulary
validator is covered by the named component tests. Scheduled pulls and
notice production have separate gates. Evidence is recorded in
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`.

## B. Public relation and private proposal

A signed `whisper-signal.v4` may contain `signal/related-to`, a sorted list
of one to eight unique pairs of public record id and kind `whisper-signal`.
The list is absent when empty. The host derives topic class, similarity
key and context from admitted targets, refusing caller overrides. All
targets must resolve to one context of the same profile instance. A new
signed signal uses the author's own certification. It uses ordinary
authorship scope, intent and exact replay.

The operator selects an exact target set in
[`nym-authorship-preview.local.v4`](../../../schemas/nym-authorship-preview.local.v4.schema.json)
at `POST /v1/identity/nym-issuance/authoring-preview-v4`.
When `target/ids` is present, the draft omits the inherited context
fields. The authenticated local Agora owner resolves currently retained
public targets. The host binds the result to the author's adopted
certificate and seals the resulting review in the existing finite buffer.
The operator's exact preview digest authorizes the ordinary sign command.
Fresh signing rechecks the targets. A signed result retains its exact
readback through the buffer lifetime. Available v4 author results use
[`nym-authorship-readback.local.v5`](../../../schemas/nym-authorship-readback.local.v5.schema.json).

The v5 publication instance pins the exact permitted tuple set. Its ordinary
signal schema is v4. It uses exact-use v2 and private issuance v4 with a
separately approved bootstrap template. An unknown signal version can be a
well-formed tuple name. Only the adopted family, profile and certificate can
authorize a concrete publication.

The operator selects a local relay by its admitted component ID in
`identity.whisper_related_relay_component`. Omission disables target
lookup. The host checks current admission and the live channel
registration; a module advertisement alone grants no authority.

The host, holder and relay compose the same pure relation decision with
local evidence. Retained admission proves the target belongs to an exact
profile and context. The retained record and access class establish its
kind and public visibility. Both proofs must bind the same record.
The author's preflight uses the pinned local inventory. Each receiving
relay checks its own target material at admission. Remote publication
uses an approved destination and route. An unavailable destination cannot
prevent progress at another. The author uses the
[P035 outcome contract](../035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback)
to distinguish local target confirmation from remote admission. The host,
reader and bucket consumer issue no targeted remote fetch for the target. Matrix delivery and receiver admission remain
separate observations. The qualified author host checks one configured local
relay at preview and signature. Receiving admission is observable at that
relay. P013-DFR-004-RELAY owns remote destination selection, author-facing
readback and independent-route progress during an outage. The SQLite
retention cell already covers target loss between signing and admission.

An unavailable target yields `relation-target-unresolved` with
`evidence-change`. Retry can submit the exact signed bytes after the
evidence arrives before the delivery deadline. Under the existing SQLite
policy the refusal leaves no durable receiver attempt or tombstone. AD
owns any exact retry and bounds it by the same deadline and attempt
budget. A receiver's separately admitted durable intake may retain the
submission and reevaluate it under the applicable time policy.
An external refusal for a nonpublic target has the same shape. Diagnostics
exclude its identifier, and an unknown id is never a location to fetch.
A verified public target from another profile or context is ineligible.
A target across the epoch boundary is ineligible even if its public
record remains visible. Prior admission remains replayable using its
retained decision after the target becomes unavailable.

A proposal requires two independent permissions. The current target
condition permits confirmed joins. The candidate's signed private
original grants `join-proposals` to the named holder. The candidate has a
case continuity key and binds the query to the exact case and source.
A held correlation role supplies no additional permission by itself.
For a candidate without that route, return `no-authorized-route`.
Ordinary manual authoring can proceed independently of proposals.

A named correlator prepares a content-free proposal with the rendered
target criterion and public target. The author pulls it through a local
operator action using relayed PEX v1 or direct PEX v2. The request binds
exchange, purpose, validity and reply key under a dedicated S026 purpose.
The signed response binds the query digest and sealed exchange to the
authorized holder. The exact documents are
[`whisper-join-proposals-request.v1`](../../../schemas/whisper-join-proposals-request.v1.schema.json)
and
[`whisper-join-proposals-reply.v1`](../../../schemas/whisper-join-proposals-reply.v1.schema.json).
Each document is limited to 4096 canonical bytes and has its own signature
domain. A response binds its content deadline and up to eight distinct
public targets in record ID order. Its deadline cannot exceed the
authenticated transport or request deadline. A proposal can shorten the
window for exact replay and for starting a new preview.
The two proposal families use
[`whisper-private-exchange-header.v3`](../../../schemas/whisper-private-exchange-header.v3.schema.json).
The request authenticates its scoped response key in this header. The
reply carries no second key. The framing version binds the purpose
independently of relayed or direct delivery authorization.
The direct adapter uses
[`whisper-pex-key-offer.v4`](../../../schemas/whisper-pex-key-offer.v4.schema.json)
for the `join-holder` role. The peer offer, holder signing key in the
candidate grant and case continuity signature have independent checks.
The holder prepares that offer through the operator route
`POST /v2/identity/whisper-case-workflow/join-recipient-offer`. The
optional co-hosted holder adopts its own reply key, bounded private
store, and named case/record targets. The case owner supplies current
consent. Agora resolves each exact public record, source and epoch.
The same finite inventory fence covers the committed reply and its
return handoff to AD.
The offer and sealed request intersect the transport and signed request
deadlines. Share the read framing, sealing, bounded replay and
query accounting with the author-basis read. Each owner controls its
own admission, signing domain and budget. The query consumes no case
revision. Local statuses are `proposals`, `none`, `consent-absent`,
`no-authorized-route` and `expired`, with the shared retry vocabulary.
The source-side operator capability is `whisper.case.join-proposals`.
Its [operation](../../../schemas/whisper-join-proposals-operation.local.v1.schema.json)
and [result](../../../schemas/whisper-join-proposals-result.local.v1.schema.json)
distinguish begin, prepare, handoff and read. The author host resolves the
selected accepted registration, verifies the retained private grant and
uses the S026 continuity key for that case. Source adoption binds the
named holder's transport peer and separate signing key to exactly one
admitted carriage. Local transport custody and a signed proposal outcome
are separate observations.

The operator explicitly chooses fetch, preview and approval. Passive
views and startup issue zero queries.

The proposal, replay bytes and access decision expire at the earliest
applicable deadline, bounded by the case and proposal. Use retention-core
for deadlines and reserve space for a finite expiry fact when admitting
a proposal. Current grants and policy are checked at a new effect.
Withdrawal and expiry fence delayed results. Already committed ordinary
authorship results retain their exact replay semantics.

The source evaluator counts verified sources from one context and epoch.
Relation edges, replays and derived records add no weight. Counting across
profile instances is assigned to P015-012. The historical later-epoch
N+1 witness uses a profile without a publication window. Instanced
profiles v3 through v5 have one eligible epoch for the original context.

### Later publication epochs (DOK-01 r1) {#epoch-joins}

Under [P015-012](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#relations)
resolve the same grouping from each epoch's own P091 pin. A stable
context allows a new target in the new epoch. It cannot make a
cross-epoch edge eligible or transfer the earlier grant. Replay
EC01 and EC05 before extending DFR-004 evidence. A continuing
condition instead uses [one counting basis at a time](author-disclosure-conditions.md#epoch-counting).
No existing signed carrier gains a second window.

### Versioned readers and writers

| Boundary | Migration |
| --- | --- |
| Publication | Add signal v4 and profile/certificate v5. Require v5 for the related-authoring path and retain historical v1 through v4 profile dispatch. |
| Issuance | Add exact-use v2, request and decision v4, plus the matching envelope and its two direction-specific schema families. The admitted profile chooses the exact pair. |
| Bootstrap | Admit two additional exact artifact families in `capability-passport.v2`, with `nym-bootstrap-consent-v4` as a separate root-admitted template. Key request and offer remain the shared first phase. A v3 delegation grants neither v4 family. |
| Private local API | Readback consumers distinguish v5 certificates in authorship preview and replay, acquisition of source status, and the release proof package. Issuance consent, reply offers, delivery and readback distinguish v4 sealed artifacts and grant claims. Extend only the consumers that carry these values, with explicit version dispatch at each closed boundary. |
| Private consent | Reuse the grouped original and registration carriers only when they bind the exact rule and join policy plus role-specific holder grants. The existing manifest commitment may be carried with that original after exact-binding conformance. |
| Historical material | Keep old signed artifacts and campaign tooling at their pinned revisions. One composed regression follows the migration of the affected consumers. |

The [P015-013 candidate](../015-nym-certificates-and-renewal-baseline/private-exchange-families.md#gates)
separates the format decision before a new inner version or PEX
offer from write enablement and the WB09 migration check before
release. Repeat Gate B with the selected offer and earlier readers.
In the qualified layout the sealed P015 family also scopes the root grant,
AD artifact ID and issuer replay key. Direct PEX offers instead bind the
recipient role and response key under a version-specific signing domain.
Their replay slot is scoped by recipient, sender and exchange. The offer
itself grants no AD handoff. The catalogue preserves these existing
bindings until the separately qualified migration.

Schema registration supplies structural tests. It does not establish that a
relay has admitted a related signal or that a case author has consented to a
proposal.

A proposal-based preview refers to one target and its retained proposal
operation. The host verifies the exact signed reply through the local
author workflow and keeps its binding with the sealed review. Signing
rechecks the local grant, exact reply and current public target. The
original holder lease bounds the commit. Ordinary manual joining remains
available independently. The local proposal reference stays outside the
signed public record.

## Profile and carrier migration

Ordinary writes switch to signal v4 under profile v5 after the
consumer regression. P015 introduces exact-use v2, profile and
certificate v5, request and decision v4, and v4 sealed request, sealed
decision and shared sealed envelope contracts. Old signed contracts
retain their schema and historical readers. Profile and certificate
admit the same exact tuple. The certificate carries only the exact
authorized uses for selecting a signal schema. Exact-use v2 validates
the shape of a signal schema name. Selecting a version belongs to the
adopted profile and the version table. An envelope authenticates its
declared inner schema and checks the pair against the exchange table.

The closed private original moves to
[`whisper-embargo-original.v2`](../../../schemas/whisper-embargo-original.v2.schema.json).
Its `grouping` binds the vocabulary term, canonical descriptor and exact
rule digest. A holder under its own epoch pin resolves the term's topic
key and uses the term id as the canonical class to derive the context
with the similarity key. The class maps one-to-one to the routing key.
The holder checks the original's profile, epoch and context against
its selected facts. Registration carrying this original uses the closed
[`whisper-case-command.v3`](../../../schemas/whisper-case-command.v3.schema.json)
family. It binds the exact private consent digest in the signed control
and uses the occurrence-counted source evidence limits. An author
retains the original, audience manifests and a reference to the exact
local epoch pin in the existing sealed source operation. The pin is
checked against the adopted profile again on readback. Changing or losing
it withholds the private material.

Direct delivery uses a closed
[recipient key offer v3](../../../schemas/whisper-pex-key-offer.v3.schema.json)
for this command and an independent signing domain. The operator-only
`POST /v2/identity/whisper-case-workflow/grouped-recipient-offer` accepts
the v2 workflow request for `prepare-recipient-offer`. It returns the
canonical offer as a v3 document, or a typed v2 workflow refusal. The
author retains the grouped consent before binding this offer through the
existing v2 workflow. The authority replays its own verified vocabulary
for the admitted profile and epoch before admitting a new registration.
Exact committed responses retain their existing replay semantics.

The hiding commitment covers these fields and
the private `join/policy` and `holder/grants`. A grant names the holder's
admitted signing key and its explicit roles. Holder keys and role sets
are unique and canonical. Custody authority and either grant role are
independent. Audience manifest v1 carries only the hiding commitment and
its existing fields. Registration and retained private consent decode
the versioned nested original under the selected profile and pin. The
manifest v1 can carry the new exact auxiliary use and binds the new
original through its existing hiding commitment.

### Release and custody carriers

The v5 branch requires a closed release chain. The signed versions below
are selected before preparation, including before the custody offer. A
retained operation continues with the families and exact bytes it
originally committed.

| Boundary | New v5 branch | Version selection |
| --- | --- | --- |
| Proof | `whisper-release-proof-package.v2` | Bind profile v5, manifest v1, and a native witnessed detached receipt v2. |
| Publication intent and content | `whisper-release-intent.v2`, `whisper-embargo-release.v2` | The intent names the exact content family. The content carries that intent and proof v2. Signing, readback and Agora admission check the same pairing. |
| Transfer to a held custodian | `whisper-embargo-custody-transfer.v2` | Match proof v2 and the recipient's signed `whisper-pex-key-offer.v5`. The custodian prepares it at `/v2/identity/whisper-case-workflow/held-transfer-v2-offer` and uses the same proof verifier. |
| Authority control | `whisper-case-adc-request.v2` when a command carries release intent v2 | Request and authority verification bind the same intent and the original approved audience. Authority settlement verifies the exact release and receipt. |
| Local readback | A versioned workflow result for the changed control family | Expose the exact prepared control and typed refusal through a closed contract. |
| Digest-only material | Manifest and audience manifest v1, execution and commit-statement v1 | Existing values bind digests or the hiding commitment. Exercise substitution and cross-version negatives before reusing each contract. |

The dedicated held-custodian offer route accepts
`prepare-held-adc-offer` in the v2 workflow request. The general v2
workflow refuses that command. The v1 workflow issues the legacy v1
offer for the same operation.

At the transport boundary, inventory the direct offer predicates, case
command and returned control allowlists, AD protected families, and the
Matrix and SQLite classifiers before enabling the new writers. A valid
historical v1 package, offer or control still reaches its historical
reader. Pairing a v5 proof with a v1 intent or an offer for a different
transfer family is a structural or binding refusal. Synchronize canonical
schemas, checked copies and generated documents after closing the
inventory. Run one regression against the assembled migration.

## Contextual corrections and source retraction

The [v5 signal](../../../schemas/whisper-signal.v5.schema.json) binds a closed
operation (publish, correct, retract) in the signed content. The profile,
context and epoch define its scope. The local
intent separately binds the publication destinations. A correction targets
a publish or correction from the current source in the same scope. The host
compares the reviewed head before signing. The author and admitting relay
enforce a closed edit list on the statement content. A correction can
change text, native text/language, confidence, grade and valid related-to
edges. The routing class and failure mode can each increase along the
order below. The remaining fields, including polarity, disclosure scope
and fields that determine context, keep their exact predecessor values.
A public reply can cite individually visible federation-scoped or cross-federation
statements. It may use cross-federation disclosure only if every target permits it.
Both signal v4 and v5 allow a `public-aggregate-only` reply to individually
visible statements. A federation-scoped target permits federation-scoped or
aggregate-only disclosure for the reply. A correction keeps its predecessor's
disclosure and must satisfy the audience bound for every referenced target,
including added edges. The author checks the bound before signing and the relay
checks it at admission. Aggregate-only material cannot itself serve as the
target of an individual reference.
When a target is absent,
apply the receiving policy's bounded dependency retry. Named Matrix room
admission checks the same local dependencies at preparation and inside the
commit that advances the receiver checkpoint. If a checked dependency becomes
unavailable, the receiver keeps its previous checkpoint. A later observation
can stage the exact event for bounded retry with its original publication time.

A retraction requires a valid source proof, scope, certificate and target ID
shape. Its content carries the direct author class, scope, routing fields and
target. The closed shape excludes statement text, confidence, grade, material
origin, relationships and case or embargo fields. Its effect excludes only
the signing source within that scope.
Admission has the same predicate when the target is absent, a retraction or
a statement from another source. Readers use the target as a diagnostic
anchor. The host authorizes correction and retraction only for its current
source's statement and refuses references linking its own prior sources to
its current source, including related-to after private reset. The private
index covers active scopes through epoch end and clock tolerance, even when
the authored bytes have already expired. Bind the preview and signature to
the current identity and index revision. The authoring owner commits the
sealed index and exact signed result together before returning the result.
The index is keyed by local participant, profile, context and epoch, so a
renewal or private reset keeps the earlier record IDs available inside
that scope. An old index revision or unverifiable history prevents signing.
A sealed entry establishes ownership of its own record. Classifying an
unknown ID as another author's statement requires a scope-opening witness:
the verified first-issuance request was prepared after local participant
registration. On renewal or private reset the owner can recover this witness
from the [verified predecessor chain](../015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery),
including before the first publication. The owner seals the witness with the
index at signing. A legacy index can resolve its own entries. When neither
the index nor the local chain proves continuity, an unknown reference receives
`author-reference-index-unavailable`.

The operator previews an explicit operation through
`nym-authorship-preview.local.v5`. The host supplies the certified scope
and resolves any separately selected public targets into signed relations.
Ordinary sign and readback use `nym-authorship-readback-response.local.v3`.
Its `nym-authorship-readback.local.v6` branch exposes the exact operation
and its aggregation effect conditional on relay admission in the reviewed
epoch. A retraction has no statement narration or confidence and does not
change the historical first threshold crossing.

For every source and scope, the host enforces the strongest approved or
selected routing class and failure mode across all subsequent publications
and destination reads. Persist each increase before exposure. Recheck
queued effects and reads against that same authority at execution. Warn of
earlier weaker or unknown exposure. End-of-epoch cleanup preserves the
final protection floor for still-authorized historical reads or expires
their authority.

The named SQLite direct fallback uses an opaque local permit at each
consented place. A signed protection increase that rules out direct
fallback ends those permits in the same author-store commit. The source
and scope stay private to that owner. The worker rechecks the permit
before handoff, retry and destination observation. Remote observation
under this permit ends with the active scope, including clock tolerance.
Verified observations already in the local journal remain readable
through their existing retention horizon.

### Replacement publication after the delivery window

The author owner evaluates a replacement review against one fenced snapshot
of the signed operation and its complete inventory of approved delivery
units. Each named SQLite destination is one unit. Each Matrix room send is
one unit, shared by its observing relays. An empty inventory gives no basis
for replacing a publication.

For an ordinary `publish`, every unit must be closed and have a proved
absence of effect. A signed `closed-absent` observation from a named SQLite
relay covers its exact bound submission. Closure before handoff requires the
fenced fact that handoff never started and a complete AD lookup with no
handoff. A mere expiry, transport refusal or incomplete AD lookup leaves
the outcome unresolved. A possible Matrix handoff can still yield a room
event that relays receive later, so missing relay observations cannot close
that unit. A confirmed effect or any unresolved unit blocks the review.

The operator route `authoring-publication-reissue-eligibility` reads this
snapshot locally and returns the
[eligibility contract](../../../schemas/nym-authorship-publication-reissue-eligibility.local.v1.schema.json).
`eligible-for-review` offers an explicit fresh review. Review the same
statement under a new operation reference with the current certification.
`authoring-sign-replacement` requires the predecessor reference and the
digest of that fresh preview in the
[local signing request](../../../schemas/nym-authorship-sign-replacement.local.v1.schema.json).
The author owner checks the same reviewed intent and the complete delivery
inventory again under its writer fence. It commits the predecessor's private
closure and the successor's exact signed result together. The same request
recovers that result. A different successor or a changed statement is refused.
Historical outcomes remain readable until their original horizons. The signed
replacement requires a separate consent before any new delivery.

A correction still binds a fresh preview to the current head. After a
retraction's proof expires, a new retraction requires explicit consent, the
same source and an open epoch. An expired certificate also requires ordinary
renewal.

The operator reviews the retraction with the current certification under a
fresh operation reference. The
[retraction retry request](../../../schemas/nym-authorship-sign-retraction-reissue.local.v1.schema.json)
binds that preview to the predecessor's private operation and certification
references. The author owner opens the predecessor under its original
certification and verifies the exact source, profile, context, epoch and
anchor before signing with the current certification. It calculates the
permitted delivery units and seals them with the new result. The paired
write closes further sends from the predecessor. It preserves the exact
prior observations for readback within their original horizons.

SQLite destinations require an authenticated closure or a fenced, exact
proof that handoff never started. Confirmed places stay outside the new
consent. An unsettled place requires reconciliation. A room with an event
confirmed at all its authorized relays needs no later event. A room may be
selected again after proof of no handoff. Its physical room, route and
approved audience must match. The new operation still requires an explicit
fresh consent for each selected delivery unit.

### Counting and retained evidence

The local evaluator applies issuer revocation and source retraction as
separate exclusion inputs. An admitted and retained retraction continues
to exclude its signing source after the signing certificate is revoked.
Admissibility is decided at the relay boundary under the then-current
status. Only that admitted fact enters the fold, and later certificate
revocation cannot retract the retraction. Statements are publish and correct. Retraction alone
contributes zero, and correction alone contributes one eligible source. Independent complete relay views may differ before replication.
Readbacks identify their view owner, revision and freshness. A retraction
must remain available while its scope admits new statements and while any
retained statement, basis or latch depends on it. A statement dependency binds
the same source and scope. Release of a proof hold is independent of ordinary
statement retirement. The relay records an explicit retirement at the erasure
boundary and advances its live inventory revision. A record whose payload is
missing without that retirement cannot support a complete inventory cut.
For explicit operations, the owner retains the exact private basis for the
current evaluation and the first emission through the admitted profile's
status proof horizon. That horizon ends at epoch end plus the collection
freshness window and reset buffer. An explicit finite hold can keep a specific
basis and the retractions it names. Replacing the current basis releases its
old material unless the first emission or a live hold still needs it. After
proof expiry the first emission keeps the original commitment, and private
readback reports unavailable material.

Accepted-source membership binds each eligible record. A correction can
therefore require a fresh ADC attestation at unchanged N. Count and
verification derive the operation from the exact admitted author bytes. For
profiles with explicit operations,
the private basis commitment uses the `whisper-epoch-source-basis.local.v2`
domain and binds each exclusion cause to its record and admission proof.
Profiles with implicit publication keep the v1 commitment preimage.
The [reader annotation](../../../schemas/whisper-contextual-source-view.local.v2.schema.json)
carries the relay, last evaluated source revision, clock and distinct-source count.
It omits status references and private basis commitments. With the same public
view inputs, the annotation bytes are identical across exclusion causes.
Historical first emission and finalized ADC retain their original basis.

**Separate research profile, 2026-12-30.** [P013-COORD-001](../013-whisper-social-signal-exchange.md#private-coordination)
uses this fold as a reference. A private threshold decision in H
cannot populate the v2 annotation, change feed or emission record.
Model the pair as a synthetic observation under the
[P112-025 r1 rejection](../112-nymosium/hidden-use-counting-experiment.md#design-review).
Preserve the current profile and its evidence.

The [P013-COORD-003 invitation](../013-whisper-social-signal-exchange.md#h-invitation)
in H r2 has no crossing record. It cannot supply an annotation,
establish shared interest, merge contexts, create a room or stand
in for permission to contact an author.

A natural proof or certificate expiry can prevent a new admission while the
previously admitted source still contributes elsewhere. After reconciling
ambiguous outcomes, the author may approve a fresh retraction of the same
source in an open epoch, renewing normally if the certificate expired.
Send only to still-relevant destinations without confirmation, subject to
room consent. An unconfirmed publish may be issued anew only after proving
absence of any current or pending effect across all destinations. A new
correction requires a fresh review and head comparison. A reset retires the
old source; a new source may count after the P015 activation rules. Readers
rebuild ancestry from a bounded local inventory under topic access and local
visibility. They show known heads, competing heads and incomplete history.
An unavailable predecessor is unnamed. A visible retraction appears alongside
the history as an action by its signing source in this scope. Its diagnostic
anchor may be absent, foreign or another retraction. The count and the private
reasons for exclusion belong to separate evidence. Replay binds each visible
record to its first committed local admission. A named Matrix source supplies
the retained full PDU and its original times. A later observation with the same
record ID cannot fill in a missing primary proof.

## Acceptance ownership

| Task | Owner and production operation | Required witness |
| --- | --- | --- |
| DFR-001 | Whisper epoch pin over a P091 resolution | Restart, concurrent activation, unavailable snapshot, local terms, and factory update at the next epoch |
| ADC-002 | Whisper descriptor derivation and author/holder review | Equal canonical keys, different breadth, substituted descriptor refusal, language-independent digest, and local vocabulary privacy |
| DFR-004 | Author host and retaining relay | Manual path plus exact replay on SQLite and Synapse, late/missing/expired target, cross-epoch refusal, private target refusal, and one source contribution |
| ADC-006 | Correlator, case key owner and PEX | Both private routes, live grant withdrawal, read and preview without effects, explicit signature, and restart |
| Profile switch | P015 issuance and named downstream consumers | P015-003 Gate B, P015-011, P015-005-ADC, P035-019, LLR-009/012, ADC-001/004 and the four ADC-005 backend/custody cells |

Prove the order-dependent author approval and withdrawal laws before
implementing the join transition. Rust parity exercises the production
transition with the same histories. Runtime supplies effect, durability
and independent-recipient witnesses. Keep short developmental runs in
scratch. Freeze the formal producer and qualifier before a fresh campaign.
File A controls under whisper-contextual-grouping with Whisper ownership
and a P091 reference. The 2026-11-30 owner decision admits operator-only
Gate B evidence in the adopted DEV and BIGBOY stores. Use campaign
`P013-DFR-004` and file its path-free controls under
`whisper-contextual-grouping` within the existing limits. Measure the live
refs, staged files and retention headroom before formal capture. Proofs and test
reports identify their revisions and profile. Historical latency results
retain their existing scope. P013-ADC-005-01 owns the tail diagnosis.

Gate A qualified on 2026-11-29. Its Node record is
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`.
Gate B qualified on 2026-11-30 with one stock Synapse homeserver
and SQLite. Its Node record is
`node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`.
The loose, extracted and fresh two-store verdicts agree. The first formal
attempt refused in the held SQLite release cell. The report preserves its
actual outcome and the distinct fresh attempt after the bounded retry fix.
Manual joining recorded distinct certified sources, one threshold and one
association proposal. Repeating a source preserved the count at two.
SQLite accepted the exact relation after receiving its target and replayed
the original admission after target retirement. The private path passed
relayed PEX v1 and direct PEX v2, explicit approval, observed withdrawal
and both permission controls. The independent Synapse observer matched
the full PDU to the exact author documents and local time observations.

The dependent v5 release regression completed all four backend/custody
cells with receiving relay restart and native offline verification.
An independent Synapse observer checked the complete release PDU.
The held SQLite cell also recovered the exact issuer
decision after a failed AD attempt and A/D restart. Its replay verified
the selected registration and custody observations. This qualification
covers a single publication window and manual retrieval. Schedule-driven
pulling, notice-only targeting and cross-window continuity keep their own
tasks. Historical timing remains tied to its original pins.

The consumer witness map in `node:docs/evidence/whisper-contextual-grouping/README.md`
records which operations were rerun on v5 and which consumers had component
regression only. Gate A's vocabulary boundary and independent interpretation
used the short v3 fixture. The v5 registration and consent witnesses come from B.
