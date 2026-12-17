# Capability Registry

Based on:

- `doc/project/40-proposals/072-capability-registry.md`
- `doc/project/60-solutions/006-capability-binding/006-capability-binding.md`
- `doc/project/60-solutions/007-capability-advertisement/007-capability-advertisement.md`
- `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md`

Related schemas:

- `capability-registry.v1`
- `capability-authorization-policy.v1`
- `capability-advertisement.v1`
- `capability-passport-present.v1`
- `seed-capability-registration.v1`

## Status

Implemented solution.

The 2026-10-19 Responsibility maintenance/shadow-V3 plan names a future consumer:
separate host-local inspect/prepare/abandon/verify/reconcile/compact permissions.
They are unregistered proposals under P072, not additional implemented entries.
Current operator approval remains independent of registry eligibility; case
mandates, module registration and notification acknowledgment cannot grant it.
See `node:docs/development/RESPONSIBILITY-SAFE-MAINTENANCE-SHADOW-V3-PLAN-2026-10-19.md`.

## Date

2026-06-25

## Executive Summary

Capability Registry is the canonical machine-readable source of known Orbiplex
capability identifiers. It defines which capability ids exist, how they may be
used, where they may appear, and which runtime gates must refuse them when they
are unregistered or ineligible.

The registry is not a complete authorization engine. It answers the naming and
eligibility question first: "is this capability id known, active, and eligible
for this surface?" Capability passports, host grants, operator approvals, and
domain-specific policy still decide whether a caller may use the capability in a
particular situation.

The authorization-policy sidecar adds checked policy metadata for capability
families that need it early, such as Sensorium Workbench and Interaction Broker,
without turning the registry into a workflow or governance engine.

## Context and Problem Statement

Before the registry, capabilities could enter the system through several
surfaces: advertisements, passports, host routes, middleware reports, Seed
Directory records, or literal daemon route declarations. If those surfaces each
kept their own allow-set, drift would be easy and dangerous.

The registry gives the node one checked data source for capability id grammar,
wire names, lifecycle status, and surface eligibility. New unregistered
capability ids fail closed until the registry and its projections are updated.

## Proposed Model / Decision

The checked-in registry is a data contract.

Each `capability-registry.v1` entry carries:

- `capability/id`;
- owner/component metadata;
- one or more closed registry surfaces: `federated` and/or `host-local`;
- canonical `wire/name`;
- lifecycle `status`;
- the fixed use-specific eligibility flags: `dispatchable`, `advertisable`,
  `passport/eligible`, `signing-domain`, `host-route`, and
  `federated-discovery`.

Runtime gates derive admission from the registry:

- capability advertisement signing and verification;
- capability passport validation;
- daemon host-capability dispatch and literal host routes;
- supervised middleware module-report admission;
- CI drift checks over docs, fixtures, and runtime projections.

`capability-authorization-policy.v1` is a sidecar. It carries required grants,
caller posture, approval mode, autonomy floor, and COI policy for selected
capability families. It is validated against registered capability refs, but its
runtime enforcement belongs to host-policy consumers.

## Responsibility maintenance M0 (2026-10-20)

The [S040 contract](../040-capability-limited-restrictions/040-safe-maintenance-contracts.md)
freezes separate future maintenance grants and recipient-bound alert references.
No live registry/policy entry or notification action/delivery is added at M0.
The host operator owner must admit current grants and resolve the actual S039
recipient; absent recipient stays pending. Acknowledgment supplies no authority.
M4/M5/Q qualification and full P051-010 alignment remain open.

## Proposed private direct-copy consent

[P072](../../40-proposals/072-capability-registry.md#f2f-consent) reserves
no live entry at this stage. P024-F2F-001 must check the proposed
`inac.direct-copy` ID against the canonical registry and consumers.
Test refusal before registration and passport-only use after registration.
Use the [P065-F2F-003 control](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#consent)
with a valid local permit. A prepared grant cannot register an ID.
Keep `inac.push` host-local and preserve both existing invitation and
custody classifiers. Include negative advertisement and dispatch tests
and regenerate registry projections with the actual registration.

Run the same registration controls with the
[P024-F2F-002 successor](../../40-proposals/024-capability-passports-and-network-ledger-delegation.md#f2f-cutover).
Verify the exact grant profile and version at the consumer. Leave
the service capability list unchanged.

## Planned Local Capability Guidance

[P072's local guidance continuation](../../40-proposals/072-capability-registry.md#planned-local-capability-guidance-and-controller-discovery)
owns the `capability.catalog.list` / `capability.catalog.describe`
contract, optional pinned guidance and shared acceptance report. Status:
partial local implementation. Both operations are registered as host-local,
dispatchable host routes without advertisement or Passport semantics. Caller
scope, stable paging and redacted describe have focused host tests. A
scripted local inference adapter also exercises the controller with a supervised
provider; P073-GUIDE-001 is complete for the synchronous C/H contract. One bounded
Qwen3-Coder/MLX trial passed native conformance and authored an admitted list read,
then failed at the second inference before describe or a final answer. The full
concrete-model consumer remains partial under P064/P072. See
`node:docs/audits/REVIEW-LOCAL-CAPABILITY-GUIDANCE-2026-10-19.md`.

The host projects existing registry, authorization metadata, admitted
provider/readiness and API-contract sources for the authenticated caller.
For an exact visible provider contract, a bounded P091 operator guidance source
can contribute documentation over the provider default. The host composes it
through the ordered configuration resolver and exposes only effective guidance
and its digest. Operator provenance and the relative source locator remain on
the authenticated configuration inspection route; the catalog remains local
and does not dispatch the described operation. This scoped overlay has focused
C/H evidence in `node:docs/audits/REVIEW-CAPABILITY-GUIDANCE-OVERLAY-2026-10-23.md`.
An unavailable operator source removes optional guidance from a catalog read,
not the visible capability. A stale exact binding removes that binding's
guidance; operator inspection exposes the reason. Source bytes need a matching
completed P091 owner fact, and an old or orphaned entry can be reset through
the reviewed operator API.
Transient readiness changes availability without invalidating the catalog
consistency revision. Default describe returns a bounded schema summary; full
trusted local schemas require an explicit request.
An ambiguous describe reports readiness for each provider operation. Selecting
an operation makes top-level availability describe that provider; no provider's
guidance is selected by an aggregate readiness value.
The original closed result v1 has no per-operation availability field. An
explicit request v2 selects result v2, which requires that field and a closed
reason for unresolved bindings. The controller uses v2; neither version turns
readiness into execution authority.
The revision and ambiguous-operation selector use separate host-keyed HMAC
domains over canonical visible sources and the exact operation respectively;
their wire prefixes are opaque labels, not unkeyed source digests or grants.
The signed, decodable cursor carries a third domain-separated host-keyed HMAC
for the authenticated actor, Agent, binding and visible-capability scope rather
than those raw identifiers; its payload is not encrypted.
Capabilities are description atoms; middleware remains a provider. Visibility,
provider availability and execution authority are separate. Documentation never
grants access, and catalog reads never dispatch the described capability.

Implementation recommendations: reuse registry/admission, authorization sidecar,
host provider projections and S034 schema bindings; keep pure projection separate
from acquisition and authorization. P072-GUIDE-001/002/003 are the single-source
tracker. First delivery is local list/describe plus a bounded S047 controller
continuation, without federation, a second registry or new transport. A
supervised local channel report supplies two provider-owned entries in one
focused daemon-process H run. Separate supervised cases observe provider loss
and restart; concrete-model behavior remains open. Current visibility uses the
Agent spec/binding grant intersection, without a distinct provider-visibility
grant. A describe-only catalog grant refuses list and exposes only the provider
capabilities still visible through that intersection.

The local source path is also qualified with one independently materialized
signed Python instance: current operator admission and launch integrity precede
its retained channel report, and scoped list/describe expose two registered
capabilities without dispatching either handler. That source proof is distinct
from a configured module's own host-call binding and from model behavior.

## Must Implement

### Machine Capability Registry

Based on:

- `doc/project/40-proposals/072-capability-registry.md`

Related schemas:

- `capability-registry.v1`

Responsibilities:

- keep the checked-in registry as the canonical machine source of capability
  ids;
- validate capability id grammar, unique wire names, lifecycle status, and
  surface eligibility flags;
- reject malformed static registry material before runtime surfaces treat it as
  an allow-set;
- preserve legacy runtime projections only as checked projections, not as
  second authorities.

Status:

- `done`

### Runtime Admission Gates

Based on:

- `doc/project/40-proposals/072-capability-registry.md`
- `doc/project/60-solutions/006-capability-binding/006-capability-binding.md`
- `doc/project/60-solutions/007-capability-advertisement/007-capability-advertisement.md`

Related schemas:

- `capability-advertisement.v1`
- `capability-passport-present.v1`
- `seed-capability-registration.v1`

Responsibilities:

- deny unregistered or ineligible capability ids at advertisement, passport,
  host dispatch, host-route, and middleware report gates;
- derive dispatchable and host-route admission from registry flags;
- require dynamic middleware reports to claim only registered and eligible host
  capability handlers;
- keep authorization separate from registry existence.

Status:

- `done`

### Drift and Documentation Checks

Based on:

- `doc/project/40-proposals/072-capability-registry.md`

Related schemas:

- `capability-registry.v1`
- `capability-authorization-policy.v1`

Responsibilities:

- validate human EN/PL registry projections against the machine registry;
- generate the complete host-local catalogues in `CAPABILITY-REGISTRY.en.md`
  and `CAPABILITY-REGISTRY.pl.md`, grouped by registry owner, through
  `orbidocs:scripts/generate-capability-registry-docs.py`; preserve the manual
  semantic prose and curated tables selected by `docs.human-registry`;
- validate passport, advertisement, Seed Directory, and authorization-policy
  fixtures against registered capability refs;
- validate literal daemon host-capability POST routes against the registry;
- fail CI or local checks on code/docs/fixture drift.

Status:

- `done`

### Capability Authorization Policy Sidecar

Based on:

- `doc/project/40-proposals/072-capability-registry.md`
- `doc/project/40-proposals/071-sensorium-workbench.md`

Related schemas:

- `capability-authorization-policy.v1`

Responsibilities:

- express required grants, caller posture, approval mode, autonomy floor, and
  COI policy as checked data;
- validate policy entries against registered capability ids;
- seed policy coverage for Sensorium Workbench and Interaction Broker
  capabilities;
- leave runtime grant issuance and enforcement to host-policy consumers.

Status:

- `done`

### Package Capability Identifiers and Admissible Uses

Based on:

- `doc/project/40-proposals/093-package-scoped-private-capabilities.md`
- `doc/project/40-proposals/072-capability-registry.md`

Related schemas:

- `capability-passport.v1`

Package capabilities name behaviour that a signed extension package provides. They
are a fifth identifier shape beside the four P072 shapes:
`name@<scope-ns>:did:key:<authority>/<package>`, where the namespace token `pkg`,
`node-pkg`, or `peer-pkg` states the exposure scope. This solution owns what such an
identifier is and which uses it may have. Admission by current activation belongs to
Solution 048; admission of one concrete invocation belongs to Proposal 093.

Responsibilities:

- keep one capability identifier grammar with one character set, replacing the
  protocol, parser, registry, and passport-schema copies, and parse identifiers into
  one closed kind – registered, sovereign, or package – matched exhaustively at every
  consuming site in place of the `contains('@')` classification;
- keep the checked-in registry free of package identifiers, and make base
  admission refuse a package identifier with a typed error;
- limit package identifiers to dispatch and host-route use, leaving advertisement,
  registry passport eligibility, signing domain, and federated discovery
  unrepresentable;
- treat the scope token as deny-only: it may refuse an out-of-reach caller by
  parsing, but never admits;
- accept `peer-pkg` identifiers, and only those, in capability passport shape
  validation.

Status:

- `planned`

## May Implement

### Federation Namespace Governance

Based on:

- `doc/project/40-proposals/072-capability-registry.md`

Related schemas:

- `capability-registry.v1`

Responsibilities:

- define public namespace allocation and registration authority;
- define federation-extension revocation and supersession policy;
- keep governance outside the node-local registry enforcement slice until a
  separate proposal accepts it.

Package capabilities (P093) do not need this governance: each is namespaced by the
admitted signing key that anchors it, so two authorities cannot collide on a name.
Governance remains necessary only for bare and other publicly allocated names.

Status:

- `deferred`

## Out of Scope

- deciding whether a caller has a concrete grant for one operation;
- replacing capability passports or operator approvals;
- owning federation namespace governance in this solution slice;
- treating the legacy Rust projection as a second source of truth;
- embedding workflow policy in the registry;
- registering package capabilities in the checked-in registry or letting them
  carry host authority.

## Consumes

- checked-in registry data;
- human capability registry tables;
- capability advertisement/passport/Seed Directory fixtures;
- daemon host-route declarations;
- middleware module reports;
- package capability identifiers in declarations and passports (planned, P093).

## Produces

- fail-closed registry admission decisions;
- checked capability registry projections;
- authorization policy sidecar validation;
- drift-check diagnostics;
- identifier-kind and admissible-use decisions for package capability identifiers
  (planned, P093).

## Related Capability Data

- `037-capability-registry-caps.edn`
