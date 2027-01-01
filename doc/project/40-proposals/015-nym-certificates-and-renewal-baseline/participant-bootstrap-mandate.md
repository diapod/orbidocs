# P015-018 – A participant's mandate to receive Whisper replies

**DOK-11 · Revision 1 frozen for design on 2027-01-01.** [Decision](#decision).
[Tracker](../015-nym-certificates-and-renewal-baseline.md#applicant-authorship-and-exchange-tracker).
Implementation and runtime qualification remain open.

Based on:
- `doc/project/10-challenges/098-coherent-participant-experience.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/076-limited-messaging-grants-decision.md`

See [Challenge 098](../../10-challenges/098-coherent-participant-experience.md),
[P015-009](authoring-output-retention.md#participant-certification-and-authorship),
[ordinary exchange](contextual-whisper-authorship.md#narrow-bootstrap-delegation-and-local-consent)
and [P076 limited grants](../076-limited-messaging-grants-decision.md#decision).

## Executive summary

Ola uses a hosted Node. She wants to receive a key offer and later a
certification decision. The installation can authorize her to prepare a
transport mandate. The federation must issue it. Even with the mandate,
Ola approves each incoming reply separately. The operator cannot accept
either reply for her.

For milestone A use four private operations on a parent delegation.
Keep its delegate key under the participant's existing Vault lease. Reuse
the existing grant. Require [P076 to bind withdrawal](../076-limited-messaging-grants-decision.md#mandate-withdrawal)
to that exact grant before enabling the participant route.
The design supplies one input to P015-010 before the first participant
consent in WA02. Issuer readiness, actual delivery and qualification
remain separate.

## Context and problem statement

**F-01 · Missing authority.** P015-009 `bootstrap` prepares an exchange
artifact. `reply` selects an offer. `consent` approves one exact reply.
None requests, installs or enables a reusable parent. The existing
`nym-participant-command.local.v1` and its step digests keep their
meaning. A successful mint, recovery checkpoint or AD handoff grants
none of these permissions.

**F-02 · Scope of the earlier decision.** P076 originally admits the
primary operator of one Node. Its [status acquisition policy](../076-limited-messaging-grants-decision.md#p076-037-status-acquisition-policy-and-contact-renewal)
checks that operator on explicit import. P015 already extends the
transport templates. That extension alone cannot select another
participant, protect the delegate's key or authorize import for them.

**F-03 · Implementation evidence.** At Node `ae53ed572`,
`daemon/src/identity_host/messaging_issuance.rs` selects the operator,
looks up a receipt by the supplied idempotency key and signs through
`PrimaryParticipant`. `daemon/src/identity_host.rs` selects the operator's
operational root for generation and unlock. The consent adapter already
accepts a subject but checks a key cache for readiness. Changing just
the request subject would leave the other decisions with the wrong owner.
These observations concern the existing adapter. They establish no
cross-participant result on a deployed participant port.

Node `7f4b636a7` separates the selected operator from inherited
credentials. The [BM01](#acceptance) starting state with distinct O,
P and Q reached a pending key offer in the development path recorded
in `node:docs/integration/whisper-enrollment.md`. P could read the
offer after restart. O and Q could not. This checks isolation up to
that point. Neither this run nor a preloaded delegate exercises
participant import or the two subsequent consent decisions.

## Participant mandate

### Beneficiary and scope {#scope}

P015 owns this consumer. [P076](../076-limited-messaging-grants-decision.md#participant-bootstrap)
admits the beneficiary, local import and operator consent exception
for this route.
P is one active enrollment on N, Q is a different enrollment, O the
optional operator. The installation manager controls hosting and grants
access to specific operations. [P007](../007-pod-identity-and-tenancy-model.md#local-ownership-and-role-selection)
keeps management, operator selection and participant identity separate.
G is a sovereign grant issuer admitted by the active federation root.
D is the council certification service. Even under common control each
role needs its own authority.

Bind the authenticated session to P. Require P to own the request,
local key, parent, child and reply on the same N. Never infer ownership
from O, a roster position, an endpoint or a caller-supplied identifier.
With P still active and supervision intact, assigning or clearing O
neither transfers nor cancels P's mandate. Changing the manager invalidates
dependent live admissions. The new manager inherits no private decision.

Use only the ordinary profile v4 exchange v3 in one admitted A window.
Keep the singleton `nym-bootstrap-consent-v3` and host-resolved issuance
caller `host:nym-bootstrap.accept`. The template retains key request
and offer v1 plus issuance request and decision v3. On this participant
route the only incoming families are `nym-key-offer-sealed.v1` and
`nym-issuance-decision-sealed.v3`. D needs its own authority for the
other direction. No Messaging template, consent-v4 substitution, standing
contact, onward delegation, publication, B redemption or fallback to
sovereign issuance. A parent conveys no right to a certificate.

**Compatibility check.** Keep the v1 request and delegation, v2 passport
and v1 status. Preserve existing signature domains and legacy v2
withdrawals. For this route require the separately versioned
[P076-053 withdrawal](../076-limited-messaging-grants-decision.md#mandate-withdrawal)
for both parent and child. No downgrade on retry or restore. The signed
parent names P and N. It does not assert which local role requested it.
For authorization of the pair, v1 suffices. G must allow the named
(P, N) pair and the singleton template under its policy, without
inferring a local role. An issuer requiring evidence of that role
cannot serve this route. Only N admits the participant path. Require
durable local provenance through import, key selection and every use.
The operator path must also exclude these keys and grants, even when P equals O. Never adopt an older operator
record by matching names or fields. Verify both directions with old
and new readers before enabling writes. If any verifier needs a portable
role distinction absent from the signed data, stop and version that
contract with P076 and P072. Do not silently reinterpret old bytes.

Distinguish a peer verifying a signed child from N selecting a local
signer. The peer checks beneficiary, scope and current authority under
the existing protocol. It cannot certify which local session acted.
On N require positive participant provenance even for P = O. An older
local writer unable to enforce that separation must have no access to
the new records, including after downgrade or restore. If isolation
cannot be established, keep writes disabled.

### F-04 · Private operations {#operations}

Use a separate host receiver `nym-bootstrap-mandate` with a closed
revision 1 descriptor. The following [P072](../072-capability-registry.md)
IDs have wire names `host/<operation>`. All are host-local, host-routed
only, unavailable to general dispatch, discovery, modules, Passport
issuance and generic signing. Registry installation remains with P015-010.

| Operation | Purpose | Exact owner input and result |
|---|---|---|
| `whisper.participant.mandate-request` | `request-own-bootstrap-mandate` | Confirm the displayed terms and one fresh owner reservation. Return the retained reference, signed request, deadline and separate validity hint for G. |
| `whisper.participant.mandate-accept` | `accept-own-bootstrap-mandate` | Confirm one request and the reviewed signed grant by reference and full digest. Return the installed parent reference, terms and current state. |
| `whisper.participant.mandate-read` | `read-own-bootstrap-mandate` | Select own current scope or one retained reference, including an issued child, and the requested view. Return bounded terms, readiness, pending or committed outcome, or the same signed request for export while live. |
| `whisper.participant.mandate-withdraw` | `withdraw-own-bootstrap-mandate` | Select exactly one target. Stop a pending request, withdraw a parent with its children or withdraw one issued child alone. Return the local stop and external publication state separately. |

For a child show the issuing parent, peer, reply phase, generation,
deadline and known admission state under the same partition. Offer a private
reference even if INAC has yet to record acceptance. Bind the target
kind, reference, exact digest and owner revision to the presentation,
assertion and receipt. Resolve the child and its parent on N. A caller
cannot supply passport bytes or promote a child stop to a parent stop.

Every call needs its own current permission, live supervised session
and P's [P007 unlock lease](../007-pod-identity-and-tenancy-model.md#participant-vault-lease-in-an-explicit-installation).
Use the [P024-009 operation and assertion](../024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1).
Bind the exact receiver and incarnation, versioned descriptor, operation,
purpose, validated input, result view and expected owner revision.
Use P024's canonical digests and fresh one-use challenge. A read cannot
mint a key, query a remote service, activate a grant or sign anything.
It can show an eligible next action. Host preparation of that action
reserves the one-use call separately.

Separate the stable attempt reference from session credentials. Use the
P015-009 random 32-byte reference convention in a distinct owner namespace.
Reserve it for the authenticated P before presenting a mutation, for at
most ten minutes within the current lease. Bind it to the displayed terms
and revision. Expiry ends that presentation. It does not erase the durable
outcome or extend P024's shorter challenge. After a lost response P can
locate the current attempt without disclosing any other partition.
An unresolved attempt prevents another preparation in that scope.
Reuse an unused, still-live reservation only through the original exact
call. A new presentation after interruption requires a fresh challenge.
Resolve the original receipt before preparing another mutation.
The host may discard an unused presentation at expiry. A recorded
effect or an uncertain write still occupies its place. Keep a separate
path to read or stop that attempt under fresh admission.

Use the P015 private port bounds of 16 KiB per command and 256 KiB per
result in JCS. Reject duplicate keys, unknown fields, conflicting
references and oversized input before effects. The supervisor may carry
an inert grant to a bounded private inbox for P. Bind its original bytes
to the displayed digest. A transport receipt or manager delivery does
not install it. Keep raw assertions, keys and credentials out of the
browser. Require an authenticated owner display before every mutation.

Recheck the live installation, enrollment, session, lease, permission,
receiver, owner revision and applicable deadlines at entry, after work,
before each effect, at commit and at result release. Serialize invalidation
with commit. If invalidation wins, refuse the effect. Otherwise retain
the result and suppress stale disclosure. Read it under new admission.
A fresh login never resumes a pending decision automatically.

### F-05 · Ceremony and import {#ceremony}

1. Display N, federation, G, active root version and digest, exact
   template, caller, maximum child lifetime, purpose and planned limits
   on parent validity. Explain which private parties see P and N and
   that each reply still needs approval. Bind the approved terms to
   the local request. Keep the approved G, parent validity bounds and
   role provenance in protected owner state. Those choices are absent
   from the signed v1 request. Check them against the returned grant
   before import. The host supplies the clock, keys and signing input.
   Check the admitted withdrawal profile for N and G before export.
   Refuse if coverage of the planned status service is unknown.
2. Reserve space and persist the attempt before key generation. Under
   the same P and N generate one fresh local delegate key, request ID
   and 256-bit nonce. Produce the exact
   [request](../../../schemas/capability-issuance-request.v1.schema.json)
   with federation, active root pin and deadline. P signs using
   `participant/signing`, N signs as Node and the delegate proves possession.
   Require three distinct keys over the same request payload. Commit the
   encrypted key, request and receipt together before returning any bytes.
   On recovery adopt only that exact committed result. An unresolved
   reservation cannot repeat key generation or signing. Use neither a
   nym signature nor the anonymous bootstrap key.
   Alongside the signed export give G the approved parent interval as
   an unsigned planning hint for this request. Keep it outside v1 and
   the signed request identity. Changing it cannot alter a recorded decision,
   extend authority or bypass the locally retained limits.
3. G checks the live request, possession, root and its own policy for
   this exact pair and template. It makes no claim about P's local role.
   G verifies withdrawal support before signing and again under
   the registration writer. Loss of support after export prevents
   registration. Reconciliation cannot revive the refused attempt.
   Let the request expire and require a fresh delegate key.
   G's offline ceremony signs the
   [delegation](../../../schemas/capability-issuance-delegation.v1.schema.json)
   under the existing issuance authority. For an organization require
   its `capability-issuance` purpose and quorum. Bind the status key
   and endpoint. Check the withdrawal profile and service capacity
   under the registration writer. Register the exact grant durably
   before accepting a positive status. Neither the status service
   nor D can grant by virtue of that role. G binds the request ID
   to the complete signed request and one durable decision. On
   identical resubmission return the same outcome without signing
   again. Refuse changed bytes under that ID.
   A second authentic, different grant for one request is a conflict.
   Stop use and reconcile with G. Unverified input cannot establish
   such a conflict.
4. Before any status lookup verify P, N, G, federation, issuance authority,
   request ID, key possession record, live request, exact active root pin,
   grant signature, registration binding, validity and singleton template.
   Verify that the signed status key and endpoint select the admitted
   withdrawal profile. Require continuity of that binding at every use.
   Check the requested caller and child limit. Show the actual issuer,
   interval, status authority, endpoint and any narrower limit before
   P confirms import.
   Reject substitutions, expansion, a Messaging readmission instruction
   or a conflicting grant under the same ID at one register.
   Across independent requests at distinct admitted issuers and
   registers require unambiguous selection by the full binding
   under [P076-053](../076-limited-messaging-grants-decision.md#mandate-withdrawal).
   Refuse if local readers or writers could alias the two grants.
   Only a verified grant can select its status source. Checking the issuer's signature and
   registration binding locally does not prove that the status service
   has registered it. That requires the signed observation in step 5.
5. For first import verify current active status for the exact ID and
   grant digest. Repeat the checks under the writer with fresh time.
   Install once, bound to the owning partition and key. Read an existing
   receipt without repeating the ceremony. A request stop and import
   must share the same order. If import won, return its state on
   readback. A stale cancellation cannot silently target an installed
   parent. Offer withdrawal of that exact parent. An installed mandate
   outlives the possession request only under its own continuing authority.

### F-06 · Key use {#custody}

[S026](../../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md#operational-unlock-root-and-sealer-tiering)
owns the participant signing role and protection of the new delegate
under P's operational root in the proxy-key wrap domain. Bind the key
record to P's partition, N, its public key and request. Never allow a
generic signing path, export of delegate material or lookup solely by key ID.
Recheck public-key correspondence on use. Preserve any step-up factor.

Unlock P's session explicitly. Require its same live lease generation
for the whole command. A second session starts locked. Readiness means
the owner can use the matching protected key under this lease. Do not
unlock to answer a query. Open private material only for the admitted
operation and discard transient copies on exit, error, lock or loss of
supervision. No separate persistent delegate unlock. While locked leave
the offer pending. Show only the session's unlock action, without reading
private mandate state. Unlocking alone approves nothing.

### F-07 · Replay, capacity and withdrawal {#replay}

Scope durable receipts by installation, P's non-reusable enrollment
partition, N, operation and owner-issued attempt reference. Compare the
complete original intent, including its scope, terms, target and expected
revision. Keep the volatile P024 challenge separate. A fresh call can
recover the same outcome after a lost response. Equal references in Q's
partition disclose nothing about P. A conflicting intent under the same
reference fails. Unknown history requires reconciliation before provisioning
or issuing a child. Keep the safety stop available for an authenticated
target. A spent or expired reference never starts work.

Serialize decisions for one (partition, N, federation, template). Allow
one open request and at most one enabled parent. A planned renewal may
prepare another request. Accept the replacement only after the previous
parent is locally stopped or expired. Retain the old stop through retries.
An unavailable status does not free the slot. Competing imports cannot
replace the enabled parent. Conflicting signed history suspends the
affected scope even if one artifact previously succeeded.

For divergent grants keep both digests fenced. Reconcile the complete
issuance history with G. For every branch prove terminal withdrawal
or expiry, including its children, and wait out any last usable
positive observation. Preserve local stops throughout. If either
remaining rights or the last observation bound are unknown,
keep the suspension. Even a single unresolved branch blocks recovery.
After all branches close, allow only a fresh request with a new key,
ID and nonce. Never select one of the disputed grants or clear a stop.

Bound pending and retained records, keys, bytes and concurrent work per
partition and installation. Admit a partition only with reserved capacity
for its promised work, withdrawals, retries and cleanup. Reserve the full
worst-case cost before creating a request or enabling a grant. Refuse
excess intake without eviction. No participant can spend another's reserve.
Report actual bounds in qualification. The existing shared limit of 64
request receipts supplies no per-participant guarantee. Independently
check [S031 registration](../../60-solutions/031-seed-directory/031-seed-directory.md#limited-messaging-issuance-status-p076).
A local reservation gives no priority over the 64 grants per N at
one service. Denied registration leaves no usable parent. Reconcile
a signed but unregistered grant with G within the original request
window. Never mint a substitute on a timeout.

Stopping a request prevents later local installation. It cannot recall
exported bytes. Reconcile any issuance already made with G. For an
installed parent or single issued child persist a terminal local stop
and a durable obligation for N to sign and publish the corresponding
P076 withdrawal. Bind the full signed parent digest through every
lookup, stop, retry and acknowledgement. Reject a mismatched child
under that parent. Serialize the stop against INAC acceptance and push
as well as issuance. A child stop leaves siblings unchanged. Check the
owner and target even when status is stale. No working delegate key,
remote service or active grant is needed to stop. If signing or delivery
fails, keep the stop and retry the same obligation under N's existing
authority. Distinguish pending publication from verified confirmation.
Never report remote revocation on a local receipt alone.

A bound Node or authorized sovereign may also withdraw under P076.
Loss of hosting fences use before a new occupant can act. N must be
able to retire its own grants even if P cannot unlock. This path grants
no access to P's keys or pending replies. Parent withdrawal covers its
children. Withdrawing one child leaves the parent intact. Preserve
committed events and apply the stop to every later use.

**End of retry.** Keep the [P076 publication state](../076-limited-messaging-grants-decision.md#mandate-withdrawal)
separate from N's durable retry obligation. Finish on verified coverage
of this target. Otherwise keep the obligation until N proves that
every dependent right and potentially usable positive observation
has ended for that exact target. Add the maximum observation
lease of 300 seconds to the signed expiry of the withdrawn object.
For one child use its own expiry. For the parent use the parent
expiry, which bounds all its children. A later observation usable
only for the parent or a sibling cannot extend the child's horizon.
Closing child work releases no parent or registry capacity.
Require complete bounds, the lower clock bound at or beyond that
horizon and all old writers fenced. This margin grants no extra use.
An outage, a 404, a missing row or a restored clock proves none of it.

Serialize receipt of evidence and closure. Record the end without
confirmation once, release the retry reservation and keep the stop.
Do not recycle the target or claim remote success. A later verified
acknowledgement may refine the publication evidence within retention.
It cannot reopen the obligation. With uncertain bounds suspend action
and keep capacity fenced, including after restore. Respect [F-11](#privacy)
even then. Never hold an identifying record beyond its permitted end
to enable recovery. If uncertainty survives erasure, block reuse of
the affected capacity until independent reconciliation.

### F-08 · From mandate to one reply {#selection}

For a live approved exchange derive D, phase, family, artifact ID and
`application/json` from P015. Require its single unambiguous immutable
offer, ciphertext digest, offer key, notification and decision generation.
Before showing the consent step bind the exact parent ID and digest,
local selection generation, key and owner to that step in the private
supervisor's state. Carry the selection from the form through dispatch
into the durable decision. At consumption verify the retained binding
under current authority. A change away and back invalidates the form. Recheck
current status on the same grant. A newer consistent observation alone
does not select a different grant or extend the displayed deadline.

Keep the P015-009 target and signed bytes unchanged. Refuse a stale
binding even if its old target digest still matches. If the private
channel cannot enforce this, require a versioned successor before use.
Never choose the latest, next valid or most recently unlocked parent
during execution.

1. P explicitly approves one offered reply through the existing
   `whisper.participant.nym-consent` operation. Durably bind that decision
   to the exchange, complete offer, generation and selected parent
   before signing. It is neither an INAC acceptance nor permission to
   continue automatically after interruption. The local issuer verifies
   the selection and exact caller, signs and records at most one
   [child passport](../../../schemas/capability-passport.v2.schema.json)
   of type `inac-invitation@v1` for that decision. Bind the receipt to
   P, N, parent digest, complete scope, offer and decision generation.
   Changing parent cannot reset the uniqueness check. Serialize by
   the original owner, offer and decision generation across sessions.
   Check the parent as part of the bound intent. Never put it in a
   second namespace where the same generation could issue again.
   A lost result requires readback first. An unresolved signing outcome
   fences another signature until reconciled.
2. Follow [P015's ordered handoff](authoring-output-retention.md#participant-certification-and-authorship).
   Outside the INAC writer obtain the child. Inside it compare the same
   pending offer and generation and recheck live authority at commit.
   If interrupted, a fresh explicit action may finish only that same
   pending decision with its still-valid child. Otherwise refuse and
   require a new eligible INAC decision generation. Never sign twice
   for the old generation.
3. At push and retry INAC verifies the accepted notification, exact
   passport and current authority before AD admission. Keep the original
   handoff, bytes and deadline. Resolve the enrolled receiver from the
   retained child and exact decision. Require one eligible bound session
   for that owner with live consent permission, private lease and matching
   nym. Never choose between ambiguous sessions. After loss of that
   authority withhold ingress until P015-009 permits it again within
   the original bounds. Recheck at checkpoint commit and before receipt.
   A consumed invitation is neither delivery nor certificate acceptance.
   No recovery worker borrows P's session.

**Two ways to close a pending generation.** Neither path requires
P to lose and re-create an exchange. Both require the original live
offer, no acceptance or consumption, and a fresh approval for the next
generation. They do not change the existing P015-009 command.

**Unused child before acceptance.** Apply the existing unused invitation
rule even if the child committed before a crash and INAC still shows
pending. On a matching re-offer obtain the issuer's authenticated record
outside the INAC writer. Require proven expiry of that exact child and
complete evidence of no acceptance or consumption for the generation.
An earlier local stop prevents use immediately. Parent replacement,
loss of a session or missing status alone never advances the generation.

**Recorded approval without a child.** On a matching re-offer wait
for the exclusive end of the original approved step. Use its
recorded deadline even if the parent stopped earlier. Outside the
INAC writer, serialize a terminal close against signing at the
local issuer. Bind the close to P, N, the exact approved intent,
offer and generation across all parents. Require positive
evidence that no signature was made and durably fence every
writer that could still produce one, including a delayed worker
and a restored signer. The signer must enforce this fence at the
point of use. An empty receipt store, a lost return,
an expired lock or the passage of time cannot prove non-signing.
If a child won the race, only the unused-child path can advance a
pending offer. If signing is uncertain, reconcile or let the handoff
end. A terminal close survives a lost reply and permits no signature.

Under the INAC writer recheck the original immutable offer, generation,
pending state, the applicable terminal proof and absence of acceptance
or consumption. Require current history, unchanged proof and time
still inside the offer and exchange. Compare and advance once,
invalidating every old notification and delayed write. If acceptance
won, follow the existing accepted-invitation rules. If history is
uncertain, withhold. Never reopen a consumed child. A new generation
requires fresh selection, a new displayed step and P's explicit consent.
It reuses the same offered artifact within the original handoff and
exchange limits. At their end stop the handoff. No new certificate
request, quota or extended delivery window follows from this transition.

A single parent can serve both replies while eligible. Each needs its
own consent, passport and one-use invitation. Outgoing requests still
need their separate send decisions. The council checks the actual
certificate request independently. Recheck recovery and the actual
nym issuer's HTTPS status on the owning P015 path.

### F-09 · Independent deadlines {#clocks}

Require the entire trusted time interval to fit every applicable
half-open window. Recheck after network work and under the writer.
Clock rollback, uncertainty across a boundary or missing evidence
withholds use. Staging a root changes no authority. Activation requires
fresh verification against the new active root. A pending request
pinned to a replaced root cannot be imported. For an installed grant
apply P076's current anchor and custody checks. Removed authority fails.

| Object | Start and exclusive end |
|---|---|
| Local admission | P024 reservation to its original deadline, at most 30 seconds and bounded by session, lease, permission, receiver and action. Never wait for G under this reservation. |
| Possession request | Signed issue time to expiry, at most 900 seconds. G must approve and N must complete first import in that window. Use a new request, nonce and key after expiry if no import committed. |
| Parent | Signed issue time to grant expiry, subject to current authority, local admission and earlier stops. Import, unlock and renewal never extend it. |
| Grant status | Signed `as_of` to `valid_until`, at most 300 seconds. Check status key, ID, digest, monotone revision, known withdrawals and revoked children. Missing, stale, conflicting or unregistered status cannot authorize use. |
| Child | Issue time to at most the earliest of issue plus 900 seconds, issue plus the template limit, parent end and all shorter invitation, profile and approved step bounds. Require current authority again at use, even within that lifetime. |

Use the applicable P076 acquisition policy for explicit import, owned
refresh and observed grants. A verified fresh cache is eligible.
Recheck on use even when acquisition is scheduled. An observed-grant
restriction cannot be bypassed by claiming local ownership. A previously
signed positive observation at a remote verifier can outlive a withdrawal
by at most its remaining lease under the honest-service assumption.
Grant status and nym source status have different keys, objects and clocks.

The consent step ends no later than its displayed cutoff, including
the status used to offer it. A refreshed status may support a new
step but cannot lengthen an old step, child or delivery. The general
INAC default of one hour never applies here.

The short P024 reservation bounds one call. Obtain it after review
for the exact live presentation, including on a later acceptance.
It cannot span the offline ceremony. Its expiry does not cancel an
already committed invitation. Remaining authority at ingress follows
[F-08](#selection). The displayed status cutoff is a local limit on
this route. P076's general verifier still checks the child lifetime
and the current status observation separately.

Prefer provisioning before starting a time-limited exchange. Measure
the elapsed time from request issue through transfer to G, human review,
offline signing, status registration, return, verification and durable
import. Its upper bound including clock margins must be less than the
actual request lifetime. Also measure remaining reply time in each phase
after selection, review, signing and delivery. A failed budget leaves
the path unqualified. Never shorten informed review or extend a deadline
on retry. The WA02 runs on Node `d4ea30712`, reported in
`node:docs/integration/whisper-enrollment.md` at `6873d96ab`, end at
a pending invitation before P consents. They do not measure the grant
ceremony.

### F-10 · Restart and restoration {#restore}

On process restart discard sessions, form bindings, challenges and
unlocked material. Recover P's durable records, highest status revisions,
stops and pending withdrawals in the original partition. With fresh
admission read the result first. Do not generate keys, import grants
or approve replies on startup.

After image restore require [P007 image verification](../007-pod-identity-and-tenancy-model.md#verification-of-a-restored-participant-image)
and independent continuity through the last possible write for the
partition, custody, selection, receipts, signer fences, retry closures,
withdrawal queue, status floors,
INAC decisions and AD consumption. An exact older backup and positive
status cannot prove that a later local stop or consumption is absent.
A nym recovery marker alone does not cover the delegate. Keep signing,
import and reception fenced until reconciliation and current independent
rechecks. Do not apply Messaging's `replace` or `continue` semantics.

When continuity cannot be proven, deny reuse. Before fresh provisioning
establish an authoritative bound on all possibly live old requests,
parents and children, close issuance on those requests and prove retirement
or expiry including outstanding observation leases. Fence old local writers
and restored copies. Carry forward replay refusals and require a fresh
ceremony and exchange for lost history. If the affected set, closure or
writer fence is unknown, stay blocked. A new key or a missing row alone
can never clear that state.

### F-11 · Views and erasure {#privacy}

| Observer | Allowed view and limit |
|---|---|
| P and private host owner | Own terms, status, deadlines and outcomes. Only the admitted export carries request bytes and the separate validity hint out to G. No Q inventory or general signer. |
| Manager and O | Service admission and bounded operational failure. An admitted carrier can see the bytes it transports. Neither role receives session keys, private choices or a cross-participant history. |
| G and status authority | G sees P, N, delegate, request terms and the unsigned interval hint. The status owner sees registration, withdrawals with the parent digest and grant queries. Check whether service selection reveals the traffic class. Compare timing and repeated use under separate and shared control. |
| INAC verifier and D | The authorized offering peer can receive the child on a matching offer. Its embedded parent identifies P and N and can link both replies even before D opens the full request. Record actual recipient, timing and retention. Keep the anonymous first-leg payload unchanged. |
| Public readers, diagnostics and support | No parent, request, enrollment, passport, offer digest, key identifier or participant-to-nym map. Report bounded results and aggregate costs only. |

Use P076's bounded local receipt window for each proof independently,
ending 30 days after its own expiry. Retain the minimum owner, intent,
outcome and replay binding. Bound the non-signing fence by the
original decision's proof window, including its replay protection.
Erase it with that record. Require the original deadline and a live,
proved generation even after erasure. Keep exact export bytes only
for the live ceremony while needed. Retain the grant and protected key
binding independently of request cleanup. Drop unused staged bytes
on cancellation or expiry and erase usable delegate material when no
authorized use remains. A receipt does not keep a key usable. Protect
monotone stops and status evidence through their applicable proof and
observation horizons. Check the [retry horizon](#replay) against
the receipt window of the same proof at admission. A long parent
cannot justify retaining a child receipt beyond its cutoff.
Preserve the status authority's separate P076 terminal retention.
Never extend P015 exchange buffers, AD or INAC payload retention
for this purpose. Enforce expiry on restored copies.

At D retain the received child, embedded parent and equivalent identifying
copies only for the corresponding delivery and authorized retries.
Erase at the earliest of terminal handoff, the last permitted retry
deadline, child expiry and the applicable
[P015 identifying-data cutoff](contextual-whisper-authorship.md#erasure-and-keystore).
Determine a safe bound before receipt. A missing map cannot extend it.
This applies to logs, queues, backups and recovery. No new identifying
tombstone or reconstruction from an old copy. The local issuer's
receipt window on N gives D no retention right.

Do not treat an anonymous key-request payload as an anonymous exchange.
Do not copy transport identities into public records or issue a new
index joining a participant to a nym. Review the existing private
P015 authorization-field exceptions before accepting any new view.
Measure the joint view across idle, unused mandate, one and two replies,
withdrawal, restart and failed import. Include status fetches, sizes,
timing, logs, backups and held receipts. Describe remaining correlation
to P before export. A fixed refresh schedule is an option to evaluate.
No anonymity or independent control follows from a separate service name.
This ordinary A path supplies no privacy evidence for P112 B or C.

## Trade-offs

The participant port adds a private workflow and an offline ceremony.
It separates custody from administration and reuses the verifier and
grant and invitation. The new withdrawal needs coordinated readers
before use. Waiting for the original approval deadline can leave
too little time for a second decision. A manager-only path still needs
P's informed action and control of the key. O's grant fails the
beneficiary check when O differs from P. When they coincide, it
still lacks the participant decision. A persistent unlock adds revocation and cache
states. Pulling replies instead would change the transport contract.
Restricting local selection to one parent simplifies recovery but can
interrupt service at renewal. Reserve time for replacement without
relaxing deadlines.

## Failure modes and mitigations

Distinguish unavailable evidence (pending, no use), a definitive
scope or authority refusal, a committed result awaiting authorized
readback, and conflicting history requiring reconciliation. Do not
return foreign existence, key or timing details on refusal. Capacity
loss stops new work before effects. It cannot discard an existing stop.
Exercise each fault both before and after the applicable durable write.

### Model and implementation checks {#models}

| Proposed model | Inputs and output | Invariant, positive trace and weakened control | Consumers |
|---|---|---|---|
| `authorize_parent_step` | Operation, verified subject and generation, terms, active root, possession, clocks, owner history and capacity to disposition and next durable state | One owner and outcome per intent. Reach request, import, read and stop in order. Remove the owner from lookup and Q can recover P's receipt. Remove the final time check and a late import succeeds. | P024, P015-010, S006 and S026 replay BM01–BM05 and BM08. |
| `select_parent_for_invitation` | P, N, installed selection, current evidence and lease, exact offer, decision and retry state to pending, refuse, issue once, reuse or advance on unused expiry or sealed non-signing after step expiry | Reach two separately approved replies. No child under a replaced grant or spent generation. Remove the selection check and the same form can issue under a new parent. | P015-010 and S023 replay BM02 and BM05–BM08 through issuance and INAC. |

Model the withdrawal target, publication evidence and outstanding
work separately in `authorize_parent_step`. Drop the digest and a
stop for P can stop Q at another service. Omit the terminal fence
in `select_parent_for_invitation` and an old writer can sign after
the new generation. Treating a 404 as success hides lost publication.

Replay the same ordered traces in the owner adapters. Compare state,
effect count, refusal and allowed observations. A pure model cannot
establish actual key isolation, clock bounds, transport, storage or
erasure. Preserve failures and distinguish diagnostics from qualification.

### Acceptance BM01–BM08 {#acceptance}

Use fresh independent installations for mutations unless a case requires
retained history. P and Q have distinct active enrollments on N. O is a
third person. G is admitted for issuance, D is the expected peer. Use
one ordinary v4 profile and v3 exchange. Start with current recovery,
P unlocked, all required individual permissions, distinct keys and no
prior parent. Unless varied, all other windows and evidence cover the
tested event. Count effects in the responsible writers as well as the UI.

Times below are offsets in seconds from a fixed positive test origin
with exact clocks. Keep the native time units of each protocol.
Issue the possession request at 0, grant at 40, register at 45, first
import at 60. Request ends at 900. Parent ends at 2400. Status covers
`[50, 350)`. Use fresh admissions and later signed observations for
later steps. Set the template maximum to 900. Bind two genuine offers
to separate decision generations in their respective phases. The boundary
tests are independent of these live exchange timings.

| Case | Expected observation | Repeat |
|---|---|---|
| BM01 | Complete both phases as P. Repeat with O cleared and with O replaced while P stays active. One possession request, one delegate key and one installed parent per run. D uses its own receiving authority. Of the local participants P alone can read the private result. Apply the role and reader probes below. | WA01, WA02, WA04 |
| BM02 | Unlock O only. P's request cannot sign. In a separate run lock P after import. A pending offer remains pending, no child. Unlock P in another session and retry the old form. Refuse. With a fresh eligible P form and explicit approval issue once. Removing supervision or changing manager before commit refuses the stale call. | WA02–WA04 |
| BM03 | Substitute Q, another N, G, root pin, delegate, request, caller, extra Messaging template, v2 or v4 template, increased child limit or longer parent validity separately. Refuse before contacting the supplied status endpoint or installing, even for another admitted G. A wrong signed status digest or stale revision fails after acquisition. A staged root cannot authorize import. Repeat the two-register probe below. | WA02, WA04 |
| BM04 | Race duplicate requests, then identical imports. Lose each winning response, restart and read. One committed key and one request, byte-identical live export, one installation. Fresh read after request expiry still finds the grant. Change terms under the reference and refuse. Give Q the same reference and template. No P result or effect. A conflicting signed grant for the request suspends use. | WA03, WA04 |
| BM05 | Apply the independent clock probes below. No challenge, request, positive observation or expired child can be extended by readback, retries or restart. Measure both the real ceremony and both remaining reply windows. | WA02–WA04 |
| BM06 | Accept the key offer then the v3 decision. Two explicit approvals, two children, one consumption each. Interrupt after child commit and before INAC commit. Read first, then explicitly finish the unchanged pending generation once with the same child. Interrupt after INAC commit and recover the same outcome. A changed offer, digest or peer cannot consume it. Check unused expiry and the distinct no-child probe below. Both require a fresh generation and decision. | WA02–WA04 |
| BM07 | Race logout, parent withdrawal and replacement separately against child and INAC writes. Apply the ordering probes below. Withdraw a child only and check that another valid decision can still use the parent. Disable hosting and verify N can stop while P is locked. | WA03, WA04 |
| BM08 | Restore an image from before a local stop or consumption, even with fresh positive status. No signature, replay or admission. Restore an independently verified current image with complete continuity and recover the committed state under new admission. Run the capacity, privacy and erasure probes below. | WA02–WA04 |

**BM01 · Operator and reader matrix.** Start a native P007 installation
with an empty compatibility store. Select O explicitly. Restart with
the selection intact and no inherited keys or resource access. Repeat
with a verified inherited operator binding on a separate installation.
A missing required projection or a split binding fails that compatibility
check. Do not treat absence of legacy state on a new installation as
a broken projection. Change and clear O during a pending exchange.
With other permissions unchanged P keeps the same mandate. Q and O
cannot read P's private offer after restart.

Repeat with P selected as O. Offer an operator grant to the participant
port and a participant grant to the operator port, with matching P, N
and template. Refuse both substitutions before key use. A matching
participant grant works only under participant admission. Check old and
new local readers, including a restored image. An unsupported reader
must remain fenced from participant state. Verify unchanged historical
artifacts through their original path and the supported peer checks on
the new child. A peer verification alone cannot pass the local test.

**BM02 · New enrollment.** Deactivate P and enroll the same person
again after preparation, then separately after import before consent.
In the first run the new enrollment cannot import the earlier request.
In the second it cannot read, unlock or exercise the old grant. A
matching name or participant key transfers nothing. Keep N's stop
path and restore fences. Require a new ceremony after reconciliation.

Separately deactivate and reactivate the same enrollment in each
run. Keep the partition and committed records. Reject every old
activation, unlock lease, challenge and delayed write. With the new
activation, fresh session, unlock and read permission recover only
the committed outcome. A signed request alone still needs a fresh
import decision while live. An installed eligible parent still needs
a fresh reply decision. Neither is exercised by reactivation.

**BM03 · Scope.** Have P approve a parent ending no later than 2400.
Show G the separate hint. Change it to 2401 in transit. G cannot
derive P's local role or change a prior decision. N still uses 2400.
Try a signed grant ending at 2401. In a separate request set the
child ceiling to 600. A grant offering 601 exceeds the request even
though the template allows 900. Reject both before status I/O.
With a ceiling of 599 instead, show the narrower grant and allow
import only on P's confirmation of those exact bytes.

**BM03 and BM07 · Two registers.** On N in one federation, let G1
and G2 sign independent grants for P and Q with the same delegation
ID and different full digests. Register concurrently at distinct
admitted services. Give the two grants children with matching child
IDs. Stop P's child, then its parent. At Q's service refuse both
signed withdrawals for P before mutation. Keep Q and its child
usable. At P's service apply each once across retry, re-registration
and restore. Reject Q's status as confirmation at P. Repeat with
both grants for P in independent ceremonies under one local scope.
With both grants unambiguously bound, refuse installation of
the second while the first is enabled. Stop the first locally.
With the second request still live, its own status and fresh
approval, install the second once. Preserve the first stop and
its publication obligation across restart. Neither a late receipt
for the first nor an ID collision stops the second. An ID alone
cannot select either grant. Seed an ID-only lookup and block
import even after the first stop. Keep the [BM04](#acceptance)
conflict rule for divergent answers to one request.

At one service race both registrations for the same ID. At most
one commits. Neither a different digest nor a legacy v2 withdrawal
can alter that grant. Separately send the new withdrawal to a
legacy reader and require refusal. With unsupported or mixed
enforcement block the route before export or import. Check that
a legacy target still accepts its own valid v2 withdrawal.

**BM03 · Acquisition.** For each P076-037 mode use separate empty
caches. Permit a valid explicit import and a refresh under proven local
ownership. For an observed grant at presentation permit a fetch only
in `online`. For scheduled observed refresh permit it also in
`scheduled-only`. Check zero status requests when prohibited.
Unregistered status never installs a grant. A newer verified withdrawal
cannot be reversed by a cached positive status.

**BM04 · Interrupted preparation.** Stop after durable reservation
and before committing the key and request. Restart and try both the
old call and a new preparation. No request leaves N. Neither attempt
may generate another key until reconciliation establishes the outcome.
After a committed request, expire the presentation and recover the same
live export under new read admission. Never reuse the old challenge.
Lose G's response after its decision. Resubmit the identical signed
request and recover one grant. Changed bytes under the same request ID
must not produce a second decision. In a separate race stop the request
before import and observe no installation. Reverse the order and observe
one installation, a stale request stop and a separate parent withdrawal.
An invalid conflicting grant leaves the installed one usable. Two
authentic divergent grants for the request suspend the scope.
Stop both locally. Let G confirm withdrawal of one branch while
the other remains live. Refuse a fresh request. Close the other,
including all children, at 200 with the last outstanding positive
observation ending at 350. Even with complete history wait at 349.
At 350 admit a new request only. Repeat with one branch unknown and
keep the suspension. Neither branch can be reinstalled.

**BM05 · Time.** Run each boundary on a fresh copy. Reserve a call
at 100 with deadline 130. At 129 allow it, at 130 and
131 refuse. For first import with fresh status and request expiry 900
allow at 899, refuse at 900 and 901. Start verification at 899 and
reach the writer at 900. Refuse installation. For status `[50, 350)`
allow at 349, withhold at 350 and 351 without newer evidence.
Bounds `[349, 350]` cannot prove current status. Roll back the clock or
remove the issuer from the active root and withhold use independently.

Isolate the P076 child ceiling in the verifier. With a child issued
at 100 expiring at 1000, other bounds later and fresh status at use,
allow at 999 and refuse at 1000 and 1001. For issuance at 2000 the
parent caps expiry at 2400. An earlier offer end of 2100 caps it there.
These are component inputs. On the participant path set the consent
cutoff to 350 and issue at 100 with other bounds later. Expiry cannot
exceed 350. Even a fresh status at 350 cannot revive the invitation.

**BM06 · One approval, two writers.** Interrupt after recording approval
but before signing. With proven absence of a signed result allow only
fresh explicit completion of the unchanged pending decision. With
uncertain signing history defer. Race two admitted calls for that
generation. At most one child and one INAC acceptance can commit.
After a committed invitation let the old call expire. With all ingress
checks current, accept the matching push once. In separate runs remove
the session or present two eligible receivers. Neither admits a push.
Restore one eligible session and retry within the unchanged bounds.

In a separate run commit the child at 100, lose the INAC write and
expire the child at 350 with the offer still live. Before 350 allow
only explicit completion with that child. At 350 race two matching
re-offers with complete history. Advance once. Refuse a delayed old
write. Under refreshed authority and a new explicit decision issue
one new child and accept once. With uncertain history, a consumed
child or an expired offer do not advance.

**BM06 · No child.** Approve generation 7 under A at 100 through
the exclusive end 350. Keep the offer valid until 500. Interrupt
before signature. Stop A at 200 and admit B at 220. Do not complete
the old decision under B or advance at 349. At 350 race matching
re-offers with a proved terminal close and complete unused history.
Advance once to 8. Lose the close response and restore before the
advance in a separate run. Read back the same close and advance once.
At 351 refuse the delayed signer and stale INAC write for 7. Only
after a new display and explicit approval under B may 8 issue one
child. In independent runs allow the first proved advance at 351
or 499 while still live. At 500 stop without reopening. With an
uncertain signature or missing fence withhold even at 499. Repeat
with a lost record after signature. Do not infer the unsigned path.

**BM07 · Ordering.** Invalidation first prevents the contested write.
Child first leaves one durable child and no INAC commitment if authority
then fails. INAC first preserves the decision. A parent stop before
push prevents admission even with a cached positive observation.
Logout alone cannot confer replay authority or erase committed consent.
After a stop, retry under an older still-signed grant, then under a
replacement with identical terms. Neither may finish the old form.
Stop a pending request and deliver its grant late. Refuse installation.
Disconnect the status service during withdrawal. Observe the local stop,
one pending publication, then confirmation on retry. Older status and
re-registration cannot clear it.

Repeat the interrupted BM06 trace with a local parent stop at 200
and an admitted replacement at 220. No new child on the old generation.
After proven unused expiry at 350, require a fresh approval under
the replacement. In separate runs use two independent live offers
and race P's withdrawal of just one child before INAC
commit, after it but before push, and after admission. Prevent the
next effect in the first two runs. Preserve the completed admission
in the third. In all runs check the exact signed child withdrawal,
local denial during publication outage, idempotent retry, an unaffected
sibling and a usable parent. Refuse Q and a separate O. For P = O
refuse the operator route.

At push recheck authority under the AD admission writer. After
INAC consumes the invitation, order a stop before AD commits.
Keep one consumption, no new admission and no revived invitation.
Reverse the order and retain one AD result. Reconcile it after loss
without issuing or consuming again.

**BM07 and BM08 · Publication outage.** Stop locally at 200. Lose
withdrawal delivery and all acknowledgements. Use fresh runs
for the two targets below. Keep all unrelated rights current.

| Withdrawn target | Keep retry capacity charged | Close once with proof | No retry on restore |
| --- | --- | --- | --- |
| Parent ending at 2400 | 2399, 2400, 2699 | 2700 | 2701 |
| Child issued at 100 ending at 350 | 349, 350, 649 | 650 | 651 |

Keep publication unconfirmed. Repeat with a 404 before and after
each boundary. For horizon h a clock interval [h − 1, h] or missing
continuity still blocks closure. Race a verified withdrawal with
closure and retain its evidence in either order. Release once.

Repeat the child run with a parent issued at 40 for 90 days and
a sibling with a valid observation at 650 that does not confirm
the withdrawal. Expect the same child horizon.
Keep the parent registration, sibling and independent obligations
intact. Counting the parent's lease would keep retry work open
past the child's receipt cutoff at 350 plus 30 days. Detect this
error and the converse, closing a parent at its first child's
horizon. Use long validity only in the isolated clock model.

Isolate the local and remote checks of the parent. Use the full
300-second observation budget. Stop locally at 200 with status
`[50, 350)` already cached. On N refuse every later use. After the
status owner records withdrawal at 201, a separate verifier with only
that prior observation still accepts the parent at 349. At 350 it
cannot. In a separate run supply that verifier with
verified withdrawal at 202. Refuse from then on, including after
restart with the old positive observation.

**BM08 · Isolation.** Give P and Q one reserved intake each and separate
withdrawal space. Fill P's receipt allowance with one installed parent.
Refuse its excess renewal before key creation, admit Q and stop both
grants under load. Compare the views in
[F-11](#privacy). Seed an operator read of P's key and a public receipt
containing the parent ID. Both must fail the privacy check. Check each
receipt just before, at and after its own proof expiry plus 30 days,
including a restored image. Erase it at the boundary. Separately test
request cleanup with a parent valid beyond that boundary. Keep only the
independently authorized parent state. Neither test may recreate a
spent operation or reopen a withdrawn child.

Separately fill 63 of S031's 64 grant places for N, leaving service
capacity elsewhere. With local space for both P and Q race distinct
registrations for the last place. Admit one. The loser cannot import
or approve a reply, evict a grant or consume a second registration
on retry. Preserve withdrawal and readback for the winner. Repeat
at 64 with a fresh request and after restore. Require refusal until
space really returns. Never promote a local reserve to a guarantee
of remote service.

At D set the earliest cutoff to 250, with a live retry at 249.
Check the passport is available only for that retry and gone at 250
and 251, including after restore. Isolate terminal delivery, retry
deadline and child expiry in separate runs. Use an earlier synthetic
map cutoff in a storage-only check. Detect a surviving copy in logs
or backups. Repeat the real boundary with WA04.

Also repeat the affected WA01 isolation, WA09 contention and WA10
session and browser checks. Block reuse after step-up failure or key
rotation until freshly admitted under current custody. Confirm that
other sessions stay locked and private results never return via Back.

## Open questions

- Which deployed readers and restore paths can enforce local provenance
  and keep older writers away from participant records? A missing
  local enforcement boundary blocks that deployment.
- Which independent evidence covers every relevant store after restore?
  Until demonstrated, refuse the affected recovery run.
- What measured budget, supervision and withdrawal reserve support real
  ceremonies, status refresh and two replies without starving Q?

## Joint design decision {#decision}

**Accepted on 2027-01-01.** The project owner confirmed the full
scope on behalf of P015, P076, P007, P024, P072, S026 and S031.
Freeze revision 1 at the common Orbidocs candidate
`7d6a506d6dadfbfd552cda38bdc852298d5c3a73` with the clarification
in [ceremony step 3](#ceremony).

**Decision.** Admit a supervised participant as beneficiary
of the single ordinary Whisper v3 parent on their Node. Separate
request, acceptance, readback and withdrawal. Keep delegate custody
under the participant's lease. Require an independent approval of each
reply. The [alternatives and costs](#trade-offs) include the offline
ceremony and the risk of losing a reply window.

**Frozen scope.** This includes [beneficiary and compatibility](#scope),
F-04–F-11, model invariants, failure dispositions and BM01–BM08 including
the probes together with the [P076 exception](../076-limited-messaging-grants-decision.md#participant-bootstrap)
and its [withdrawal requirements](../076-limited-messaging-grants-decision.md#mandate-withdrawal).
P076-053 owns the successor format and reader transition separately.
F-01–F-03 explain the existing boundaries and implementation evidence.
Exclude local implementation choices, measured values, work assignments,
execution reports, plan labels and open questions.

**Clarification of BM03.** On the real path N verifies P076-053
support before any request bytes leave. G verifies it before signing
and again under the registration writer. Import and every use require
the same binding. Cover all withdrawal writers, registers and
verifiers, including restore. Losing support after export prevents
registration even on reconciliation. Let the request expire and
require a fresh delegate key. Keep the v2 boundary and existing
mandates intact. Earlier preparation and isolated test federation
runs are diagnostic only. Never transfer their mandates to this path.

**Review record.** Round 5 of `REVIEW-P015-018-r1` recommended
design freeze on this SHA with F001–F007 verified. Claude had
contributed `wa02-parent-a1`, `bm-termination-a1`, F007 and
`bm-wa02-entry-a1`. The project owner accepted the additional
assessment `DOK-11/independent-7d6a506d` for these design choices.
Codex agent `mandate_independent` reviewed a clean export in a
separate context without the discussion or Claude's prior assessments.
The agent did not draft the candidate. It rechecked its own three
findings from `f9c7b45b` and two further probes from `9faf56f1`.
That part was self-verification. Neither review establishes runtime
independence, implementation quality or WA qualification.

**Inputs.** Compare P015-009, P007, P024-009, P072, P076-037, S026,
S031 and the existing signed schemas at Orbidocs
`68e1a7e01b6ca095a82fc0f59e58a6d9af5fcd9b`.
Preserve historical decisions and evidence. This exception applies
only to the new route. DOK-01 and the P112 and P113 Alpha decisions
are unchanged. They do not authorize any step in this ceremony.

A change to beneficiary, signed meaning, role visibility, custody,
admission, clocks, recovery or a required BM outcome after adoption
requires a new revision. Record compatible clarifications separately.
The design alone grants no permission, activates no writer and closes
no WA case. P015-010 remains the execution owner.

## Next actions

1. Verify the local descriptors and mixed-reader controls.
   Require P076-053 support at each writer, register and verifier
   involved in withdrawal before enabling the participant route.
   Keep P015-009 and its callers intact.
2. Implement and verify the host-only mapping, isolated
   custody and receipt partitions under P015-010. Replay the models and
   failure traces. Check the registry, local schemas, import path and
   recovery evidence with the actual owners.
3. Run WA02–WA04 with a real admitted G, registered grant status, both
   INAC phases, AD, D and the participant's HTTPS source-status path.
   Keep the earlier operator, Messaging, certificate and UI results at
   their original scope. No B or C work qualifies by inheritance.
