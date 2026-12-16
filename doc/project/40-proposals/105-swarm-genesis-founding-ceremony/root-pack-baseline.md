# P105-005 – Common root pack baseline

Status: **Design candidate 1, 2026-12-16.** The active
[pack contract](../../../schemas/federation-root.v1.schema.json) still
uses the earlier v1. This review supplies a [candidate shape](root-pack-shape.schema.json)
and [signed test inputs](root-pack-vectors.json). Neither is registered
for deployment. P105-005 stays open until both readers and the canonical
schema pass [RP01–RP10](#acceptance). P105-016 owns the combined D9 check.

## Executive summary

One pack selects a federation, names its authorities and pins what
Guardians reviewed. Distinguish the bytes they sign, the bytes installed
and the external evidence needed for use. A valid signature over a
policy reference cannot admit that policy on its own.

## Context and problem statement

[P076](../076-federation-identity-and-network-selector.md#guardian-root-signing-policy)
owns the root and activation. [P105](../105-swarm-genesis-founding-ceremony.md#decision-record)
owns the ceremony. The current schema, signed development fixtures and
[P104-020 examples](../../../schemas/golden/p104-genesis-signatures.v1.json)
cover different contracts. P104-020 supplies signature primitives and
a synthetic preimage. This baseline puts the common fields and proofs
in complete `federation-root.v1` objects. It keeps federation identity
independent of names, UI language, individual services and their addresses.

## Decisions and boundaries {#decisions}

| Input | Common decision | Remains with the owner |
| --- | --- | --- |
| F-01, P076-BRAND-001 | Restrict Unicode to the three presentation leaves below. Escaping all text as ASCII cannot change the decoded value. | P102-006 and S001 display the admitted projection. |
| F-02, D15 | Admit only selectors already equal to their slug. Normalizing distinct selectors into one profile would merge their workspaces. | P105-002 checks profile creation and resume. |
| F-03, D9/D20 | One closed revised v1. An old development pack stays in history with its original pin. | P076 coordinates the cutover. P105-016 checks the combined format before the first production pack. |
| F-04, P076-043/044/046 | Take the field definitions together. Full runtime behavior depends on the common reader. | The owners test component access, succession and routing with the same fixtures. |
| F-05, P076-048 r1 | Test the four reference shapes in signed packs, with separate tests of policy authority. | P112-003 and P113-003 supply actual evidence. P105-019 measures it. |

### Raw input and identity {#input}

1. Bound the raw file to 1,048,576 bytes inclusive and 64 nested
   containers before materializing it. Parse one UTF-8 JSON object.
   Reject a BOM, invalid UTF-8, unpaired surrogates, trailing data and
   duplicate decoded keys at every depth. Apply the [P105 number
   rules](../105-swarm-genesis-founding-ceremony.md#artifacts) even
   inside extensions. Check before conversion to a map or float.
2. Require the whole `federation-id` to match
   `[a-z0-9]+(?:-[a-z0-9]+)*` in 1–64 ASCII bytes. Reserve `prod` and
   `dev`. Never repair signed input. Bind the profile marker to the
   exact selector and founding ceremony. Retain the immutable ceremony
   ID and the independently trusted Genesis digest across rotations.
3. All member names and string values use ASCII except the decoded
   strings at exactly `/presentation/name`,
   `/presentation/locales/{tag}/tagline` and
   `/presentation/locales/{tag}/description`. Match parsed path segments
   under the root. A similarly named nested object grants no exception.
   Allow Unicode scalar values there, with no C0 controls or DEL.
   Preserve code points exactly. Never normalize, case-fold, translate
   or perform HTML escaping before computing signed bytes.
4. Serialize with P104 JcsV1 as UTF-8. Literal and escaped spellings
   of the same scalar produce identical payloads. Composed and
   decomposed spellings can yield distinct signatures. Keep arrays in
   signed order. The writer emits compact canonical bytes without a
   final newline. Under [§6](../105-swarm-genesis-founding-ceremony.md#assembly)
   a loader accepting alternate layout must still hash the exact file.
   Reformatting cannot preserve a raw pin, previous link or time receipt.
   Invitations, enrollments, descriptors, receipts, standalone indices
   and policy targets retain their own ASCII input rules.

### Inventory for the common slice {#inventory}

Every object is closed except a declared map. Require each mandatory
member once. Omission differs from null. Only an extension value may
be null. Use the candidate JSON Schema for member types and the checks
below for cross-field, raw-byte and authority rules. Only the common
purposes are enabled in this snapshot. For the draft variant replace
the signed schema's signature count constraint with exactly zero.
Keep the member mandatory and all other shape checks unchanged.

| Top-level members | Presence and contract |
| --- | --- |
| `schema`, `federation-id`, `genesis-ceremony-id` | Required. Literal `federation-root.v1`, selector above and [ceremony ID](../105-swarm-genesis-founding-ceremony.md#profile). |
| `pack-version`, `issued-at` | Required. Integer 0–9007199254740991, UTC date-time ending in Z. Use version and raw digest for monotonicity. Issuance time never proves timely quorum. |
| `previous-pack-digest`, `continuity` | Both absent at Genesis, both required on succession. Link the exact previous file. The sole member `kind` selects the [D12 proof](../105-swarm-genesis-founding-ceremony.md#continuity). Verify separate evidence before use. A selector alone proves nothing. |
| `documents` | Required. Exactly one charter and at most one constitution in [role order](../105-swarm-genesis-founding-ceremony.md#documents). Replace top-level `policy_ref`. Keep locators in the external index. |
| `attestation-roots`, `custody-policies` | Both required and nonempty. Resolve sovereign attestations and designated signing authority independently. |
| `guardian/root-signing-policy-ref`, `guardian/root-signing-warm-up` | Required reference, optional closed window. [P076-044](../076-federation-identity-and-network-selector.md#guardian-root-signing-policy) governs the next pack. |
| `bootstrap-seed-peers`, `seed-directory-bootstrap` | Optional. Each peer carries a single WSS URL. Each directory owns its ordered HTTPS routes. See [routing](#routes). |
| `federation-service-endorsement-revocations`, `endorsement-refs` | Optional. Retain the service family's signed object and verification rules. References have no authority. |
| `presentation`, `extensions` | Independently optional. Separate [display and component data](#presentation) from authority. |
| [Four P076-048 keys](../076-federation-identity-and-network-selector/nymosium-policy-references.md#references) | All four or none at parsing. Alpha requires all four. An absent set on a successor cannot retire a configured profile by implication. |
| `signatures` | Required. Empty only in a ceremony draft. Nonempty for the signed schema. Never include the member in the payload. |

Use `sha256:` with 32 bytes encoded as canonical unpadded base64url
for all pack, predecessor, document and policy digests. Decode and
round-trip the wire text. Keep P104 CIDs in their separate encoding.
Use hyphens for multiword pack names, including within namespaces.
Never translate member names inside an already signed foreign artifact.

### Presentation and extensions {#presentation}

[P076-BRAND-001](../076-federation-identity-and-network-selector.md#federation-presentation-metadata-planned)
uses a required name (1–128 UTF-8 bytes), optional HTTPS homepage
(1–2048 ASCII bytes), optional logo and optional visibility
(`restricted` by default). Only explicit `public` permits public display.
If locales are present require 1–32 entries and `default-locale` naming
one of them. Reject a default without locales. Use BCP 47 tags within
the schema's ASCII subset, at most 35 bytes, unique ignoring ASCII case.
Require an exact stored key for the default. Each entry supplies at
least one of tagline (1–256 UTF-8 bytes) or description (1–2048).
Count decoded UTF-8 bytes independently of JSON escaping and the
whole-file budget. Check `media-type`, `data-base64url` and P076's PNG
limits before rendering. Keep fallback and output escaping in the UI.

[P076-043](../076-federation-identity-and-network-selector.md#federation-component-extensions)
owns `extensions`. Require a slug namespace and nonempty `values`.
Check each key against that exact namespace and the local slug grammar.
Preserve unknown components as inert signed data. Extensions cannot
supply absent root fields, authorize a module or introduce a text exception.

### Directory and peer bounds {#routes}

A directory carries one expected node, enabled flag, trust level,
positive weight and any passport, endorsement or policy evidence.
Require 1–8 distinct HTTPS routes per directory. Each route owns
`endpoint` and optionally `tls-certificate-sha256`. Bound each URL to
2048 ASCII bytes. Reject user information, fragments, duplicate routes
and conflicting bindings. Compare parsed URLs after lowercasing scheme
and DNS host, normalizing the default port and empty path, preserving
path case and query. Refuse repeated node IDs and per-route authority.
Use one attempt per eligible route, at most eight per directory per
query, within the caller's existing deadline. No redirect or retry
may renew the budget. A local bound can only narrow it.

Try DNS names first, then literal IPs, keeping signed order within
each class. Preserve the expected identity and pin on every attempt.
Stop on the first verified answer, including an empty one. Try the
next route after lookup, transport or identity failure. Count one
source in this lineage, including its [embedded instance](../054-user-maintained-federated-seed-directory.md#directory-source-identity).
WSS retains one `endpoint-url` per peer. Exclude both P110 discovery
fields. A route grants no trust. Check signed inline artifacts in
their own family against the exact subject, node and scope. No
conversion between `did:key` and `did:obx`. A directory without
compatible verified evidence cannot claim official status.

### Custody and signing {#custody}

A policy has a unique `policy/ref`, one `org/id` and a list of rules
unique by purpose. Reject two policies for the same organization.
Resolve the designated policy exactly once even when its organization
is absent from the endorsement roster. An org attestor must reference
its own policy with matching mode. A participant attestor has no
custody reference. Reject duplicate subjects and unreferenced policies.
Keep the [keyless identifier](../076-federation-identity-and-network-selector.md#keyless-identifiers-for-federation-root-orgs)
separate from every signing credential.

Each rule has a purpose, mode, `custody/suite` and nonempty
`authorized/keys` sorted by ASCII `key/id`. Each member carries its
P104 signing descriptor and recomputed CID. Reject duplicates, a
wrong suite, an agreement key and an unreachable threshold.
`threshold` requires `threshold/min-signers`. `any-authorized`
forbids it. Honor [P104 suite minima](../104-post-quantum-cryptographic-migration.md#72-composite-records).

| Purpose | Contract in this slice |
| --- | --- |
| `federation-root` | Exactly one per policy. Threshold with the Guardian suite. Only the designated policy authorizes pack signatures. Apply C4 and any stronger charter floor there. |
| `capability-issuance`, `capability-revocation` | Together or absent. Threshold issuance and any-authorized revocation retain their separate scopes. |
| `document-index` | Optional explicit threshold. No index authority by default. |
| `agora-authority` | Optional. Either mode. Only this purpose accepts [namespaces and delegation TTL](../105-swarm-genesis-founding-ceremony.md#agora-custody-rule). |

Compute the payload by removing only the top-level `signatures`.
Verify every bare root authorization and every wrapped consent under
its [own domain](../105-swarm-genesis-founding-ceremony.md#custody-consent).
Compare actual assignments with the authenticated predecessor. Check
C1 for every new role, including endorsement-only org seats. Count
distinct eligible bare keys separately for C2 and C3. At Genesis all
Guardians sign. For the founding window apply the predecessor's
[detached receipt](../076-federation-identity-and-network-selector.md#root-signing-time-receipt)
to the exact assembled file. A missing or late receipt leaves the
ordinary threshold in force. No candidate can lower its admission bar.

## Signed examples {#vectors}

The JSON file is a test container. Extract each `cases[].pack` and
serialize it using [the input profile](#input). Compare its length
and both digests. The detached receipt and witness descriptor live
outside those bytes. Signature randomness means a fresh run need
only reproduce the same preimage and verification outcome. To compare
assembly byte for byte, permute the supplied detached records.

| Case | Expected signature evidence | Canonical bytes |
| --- | --- | ---: |
| `genesis` | A/B/C sign. Ordinary 3-of-3, founding 2-of-3. No Nymosium keys. | 150515 |
| `founding` | A/B sign. A also consents to Agora. X/Y/Z consent to index duties, with X/Y also joining Messaging. W witnesses at 23:59:58Z with one second of error before the April 1 cutoff. | 202110 |
| `rotation` | A/B/C meet predecessor C2 after cutoff. A/B meet the new ordinary 2-of-2 C3. C leaves and the separate participant attestor M is removed. No new seat. | 178320 |

These are synthetic OpenSSL 3.6.4 signatures with public descriptors
only. The org ID comes from the existing
[threshold example](../../../schemas/examples/org-threshold.federation-root.json).
It exercises reference resolution, without claiming P076-040 production
derivation. The charter text is `Synthetic charter.` plus LF under
`en` and `text/markdown`. Policy digests commit to ASCII
`synthetic:` plus each target schema name without `.v1`. No valid
targets are supplied. The latter two examples must pass shape and
signature checks and withhold policy activation. No live authority,
runtime capacity measurement or approved installation follows.

## Trade-offs

The bounded presentation exception preserves human spelling and keeps
ordering of names ASCII. Counting decoded bytes needs a check beyond
JSON Schema. Eight routes allow redundancy while bounding work. Changing
the roster or routes still requires another signed pack. Keeping the
candidate outside the active registry prevents a partial reader upgrade.

## Failure modes and acceptance {#acceptance}

Apply each mutation independently to an otherwise valid case. Re-sign
for semantic tests. Keep original proofs for coverage tests. Compare
the CLI and loader at the same stage, with the same history and clock.

| ID | Input and expected result |
| --- | --- |
| RP01 | Match the reviewed common shape in the canonical schema and Node mirror at cutover. Admit the empty signature list only at draft ingress. Reject unknown names, both spellings of a renamed field, decoded duplicates, fractions, exponent tokens, unsafe integers and depth 65. At parsing accept pack version 0 and 9007199254740991, reject 9007199254740992. Exercise raw and assembled size at the limit and one byte over. |
| RP02 | Admit Polish and Czech at the three leaves, both literal and escaped. Compare JCS bytes and both digests under canonical assembly. Change one code point after signing and refuse. Reject a non-ASCII identifier, locale key, extension, lone surrogate and duplicate escaped key. Test each byte limit with multibyte text at and one byte beyond it. |
| RP03 | Accept `a-b` and a 64-byte selector. Refuse `a--b`, `a-b-`, `prod-`, `prod`, `dev`, uppercase, whitespace and 65 bytes before opening a profile. No path or marker changes on refusal. |
| RP04 | Resolve charter alone and both roles. Refuse missing charter, duplicated or unsorted roles, bad digests, unknown fields and a nested signature removed from the payload. Repeat with and without extensions, an absent component and a foreign prefix. |
| RP05 | Exercise a root-only org, index roster independent of root, paired Messaging, both Agora modes, unpaired purposes, duplicate keys and rules, unreachable quorum, empty namespace and zero TTL. Changing a roster, TTL or namespace invalidates the signed bytes. |
| RP06 | Replay all three packs and the [C1 comparisons](../105-swarm-genesis-founding-ceremony.md#custody-consent-acceptance). Refuse a missing class, repeated signer in one class, class substitution, swapped order, unauthorized extra signature, stale consent and candidate self-approval. A participant endorsement alone supplies no Guardian vote or veto. |
| RP07 | Verify the separate witness descriptor, canonical receipt preimage and both components. Exercise every [cutoff case](../105-swarm-genesis-founding-ceremony.md#root-signing-time-acceptance), including equality and ordinary quorum without a receipt. |
| RP08 | Test absent directories, singleton, two DNS aliases with weight two, mixed DNS/IP and eight routes. Refuse empty, nine, duplicate, flat or mixed fields, per-route weight, bad pins and DHT methods. Preserve signed order. After restart compare one trust entry. Exercise the attempt bound and embedded alias with P054-14. |
| RP09 | Run [NR01](../076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance) in both raw readers. Change a single pin after signing. Refuse partial sets, extra members and mismatched target schemas. Zero pins pass shape. Require all four for Alpha admission. With synthetic pins require refusal of activation. Never infer a fifth reference. |
| RP10 | Reverse independent Python and Rust producers and verifiers. With the same detached records require identical bytes, C1 assignments, C2/C3 sets and digests. Check the historical pack remains byte-identical in evidence and fails the revised reader. Verify the replacement bundled fixture under its new pin in the coordinated change. |

## Open questions

Can the two production readers reproduce RP01–RP10, and what roster
combinations fit the signed pack budget? Require measured evidence from
the owners. The three examples are a starting corpus.

## Next actions and implementation recommendations {#handoff}

1. P076-BRAND-001, P076-043/044/046 and P105-002/003 share these
   design inputs. Resolve shape questions together before promotion.
   No dependency on their final UI, activation or routing tests.
2. P105-005 owns Schema Gate, the mirror, raw ingress, both projections
   and RP01–RP10. Reuse P104 descriptor checks, JcsV1, P104-020 record
   verification and S041 parsing. Keep graph and roster checks outside
   the serializer. Use the candidate as input to the single in-place
   change. Never register a second root reader or infer a profile by
   retrying an older parser.
3. P105-004/006 consume the corpus for strict ceremony and continuity.
   Their admission and restore results remain separate. P105-014 and
   P104-019 own measured pack capacity. P112-003 and P113-003 supply
   the real policy targets after the shape handoff. P105-019 owns
   [separate offline measurements](../105-swarm-genesis-founding-ceremony.md#nymosium-measurements).
4. P076-045 with P105-017, P106-002 and P107-001 extend the same
   schema under the [purpose inventory](../105-swarm-genesis-founding-ceremony.md#custody-purpose-revision).
   Keep their additional shapes closed until each owner supplies its
   fixtures. P105-016 checks the combined result before D9.
