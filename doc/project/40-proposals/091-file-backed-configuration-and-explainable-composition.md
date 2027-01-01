# Proposal 091: File-backed Configuration and Explainable Composition

Based on:

- [Challenge 091: Predictable Operator Configuration](../10-challenges/091-predictable-operator-configuration.md)
- [Ontological Basis](../../normative/90-supplementary/en/ONTOLOGICAL-BASIS.en.md)
- [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md)
- [Vision](../../normative/20-vision/en/VISION.en.md)
- [Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
- [Node](../60-solutions/000-node/000-node.md)
- [Node UI](../60-solutions/001-node-ui/001-node-ui.md)
- [Arca](../60-solutions/003-arca/003-arca.md)
- [Middleware](../60-solutions/019-middleware/019-middleware.md)
- [Temporal Storage Convention](../60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md)
- [Proposal 019: Supervised Local Middleware](019-supervised-local-http-json-middleware-executor.md)
- [Proposal 029: Workflow Template Catalog](029-workflow-template-catalog.md)
- [Proposal 033: Workflow Fan-Out and Temporal Orchestration](033-workflow-fan-out-and-temporal-orchestration.md)
- [Proposal 049: JSON-e Middleware](049-json-e-middleware-transformer-executor.md)
- [Proposal 071: Sensorium Workbench](071-sensorium-workbench.md)
- [Proposal 072: Capability Registry](072-capability-registry.md)
- [Proposal 080: Multiplexed Middleware Channel](080-multiplexed-middleware-channel-executor.md)
- [Proposal 085: Operator-Sovereign Extensibility](085-operator-sovereign-extensibility-and-experiment-packages.md)
- [Operator's Manuals](../../ops/manuals/MANUAL.en.md)
- `node:DEV-GUIDELINES.md`

Related: [Proposal 090: Inference Execution Provenance](090-inference-execution-provenance-and-non-local-disclosure.md).
Configuration explains selected behavior; P090 describes evidence about a realized
inference. Neither descriptor substitutes for the other.

Related UI work: [P095: Node UI Interaction Layer](095-node-ui-interaction-layer.md)
keeps transient panel/focus state in memory. Durable behavioral preferences remain
subject to P091; P095 introduces no browser-local settings authority.

## Status

Proposed. The operator requested this design direction on 2026-09-06. Existing
mechanisms below are antecedents, not evidence that this horizontal contract is
implemented. The dated audit is retained in Node. New schema and CLI names in
examples are design candidates, not
registered contracts or available commands. Implementation remains in the tracker.
The operator resolved OQ-01/02/03 on 2026-09-06 as A/A/B respectively, with a
component-name resolution contract and common-file fallback for OQ-03. These
adopted design choices do not change the proposal's implementation status. The
operator also selected retention of the existing middleware on/off implementation
behind the shared P091 control contract; P091-007a owns the wrapper and call-site
integration, not a replacement lifecycle engine. On 2026-09-25 the operator accepted
the bounded P091-002 contract freeze; see
[contract acceptance](#contract-acceptance-of-the-p091-002-freeze-2026-09-25). The
proposal as a whole remains proposed.

## Date

2026-09-06

## Executive Summary

Adopt the operator-facing rule:

> Every durable setting that controls Node behavior has an unambiguous key, a
> declaration in local configuration files, and explicit composition rules. GUI
> and CLI edit that same configuration. Every effective value can explain its
> sources, scope and derivation.

The objective is cognitive predictability, not the fewest settings. An operator
should know where to look even when a new module adds a new configurable behavior.
One interface must support global, module-instance and workflow-scoped settings,
without making their meanings or authority interchangeable.

This proposal adds a common configuration address space, source-aware resolution,
an inspectable change/apply lifecycle and shared CLI/GUI operations. It preserves
JSON files, small domain-owned contracts and current package boundaries. It does
not require a new configuration language, universal policy engine, or monolithic
configuration service before delivering a useful first slice.

The reuse audit sharpens this direction: extend the existing Rust JSON primitive
with source-aware configuration contracts, retain domain resolvers, and expose
the same values to Python through the existing host capability/channel boundary.
A shared programmer interface does not require two independent policy engines.
Process startup must also work before that bridge is ready, using an explicitly
bound configuration snapshot rather than a second live filesystem resolver.

## Context and Problem Statement

### Reuse baseline and design consequences

The dated Node Configuration Reuse Audit (`node:docs/audits/CONFIGURATION-REUSE-AUDIT.md`)
retains the 2026-09-06 source/workflow tables, errata and scoped evidence.
It was the input to P091-001a/001b; its 2026-09-21 addendum links the executable
inventory completion, which still is not runtime completion.

Reuse `json-utils` for mechanical JSON composition; keep domain interpretation
with existing resolvers. Separate daemon bootstrap/materialization and the raw
loader's retirement-policy check from the new read-only path. Python consumes the
same Rust-owned contract via P080/retained host bridges or explicit snapshots.
Workflow scope reuses definition/handler and executor-instance bindings; Arca
already provides a non-JSON-e-Flow case.

Preserve known legacy source-selection/error profiles, toggle precedence and
factory identity naming until explicit migration. Reuse sealed-registry CAS,
tri-state admission, bounded carriers, field-wise disclosure and temporal storage
as design idioms, not as interchangeable domain types. Decisions below own their
configuration meaning; later code-audit updates belong in Node.

### Affected documents and integration boundaries

This map identifies the configuration surfaces affected by P091, not new
implementation claims or dependencies on completing every linked proposal.
The linked solutions retain component ownership; each proposal links back to
the planned integration. First-slice and wider-inventory work remain distinct.

| Surface | Related proposals | Owning solutions | P091 impact / boundary |
| :--- | :--- | :--- | :--- |
| Host configuration and operator UI | [P052: Node UI desktop host](052-tauri-hosted-node-ui.md) | [S000: Node](../60-solutions/000-node/000-node.md), [S001: Node UI](../60-solutions/001-node-ui/001-node-ui.md) | Shared addresses, source resolution, predicted-value plans and apply receipts; P091-005/006/008. Desktop-specific durable settings join the wider inventory, not the initial four-case acceptance. |
| Supervised modules, Python clients and on/off | [P019: lifecycle antecedent](019-supervised-local-http-json-middleware-executor.md), [P020: bundled modules](020-bundled-python-middleware-modules.md), [P080: current channel executor](080-multiplexed-middleware-channel-executor.md) | [S019: Middleware](../60-solutions/019-middleware/019-middleware.md), [S004: Dator](../60-solutions/004-dator/004-dator.md) | Read-only acquisition, pre-channel snapshots, thin Python consumption and retained on/off wrapper; P091-003/005/007a/010/011. No revival of the retired supervised HTTP executor. |
| Workflow definitions, templates and parameters | [P029: template catalog](029-workflow-template-catalog.md), [P033: fan-out and temporal orchestration](033-workflow-fan-out-and-temporal-orchestration.md), [P049: JSON-e / Flow](049-json-e-middleware-transformer-executor.md) | [S003: Arca](../60-solutions/003-arca/003-arca.md), [S019: Middleware](../60-solutions/019-middleware/019-middleware.md) | Owner-bound durable declarations and source migration; P091-009a/009/010. Run state, template publication and orchestration semantics do not become configuration or a universal Flow language. |
| Separate-process configuration readers | [P035: Agora](035-agora-topic-addressed-record-relay.md), [P067: shared offer catalog](067-shared-offer-catalog-over-agora.md) | [S008: Agora](../60-solutions/008-agora/008-agora.md), [S033: Shared Offer Catalog](../60-solutions/033-shared-offer-catalog/033-shared-offer-catalog.md) | Inventory legacy selection/error profiles, consolidate readers and prove scoped consumption; P091-001a/001b/010a/011/015. No change to record, offer or relay authority. |
| Sensorium connector configuration | [P045: Sensorium](045-sensorium-local-enaction-stratum.md), [P048: OS connector](048-sensorium-os-connector-action-classes.md) | [S030: Sensorium](../60-solutions/030-sensorium/030-sensorium.md) | Wider module-local source/loader adoption in P091-001b/010a/015; observation/directive admission and signed action catalogs stay domain-owned. |
| Workbench configuration and sidecars | [P071: Workbench](071-sensorium-workbench.md) | [S042: Sensorium Workbench](../60-solutions/042-sensorium-workbench/042-sensorium-workbench.md) | Owner/stem resolution and signed-sidecar separation in P091-004/006/010/015; file edits cannot substitute for approval, revocation or actuation authority. |
| Inquirium profiles and adapters | [P063: Inquirium](063-inquirium-model-inquiry-organ.md), [P064: implementation guidance](064-inquirium-implementation-recommendations.md) | [S044: Inquirium](../60-solutions/044-inquirium/044-inquirium.md) | Existing profile derivations feed shared explanation/consumption; P091-004/011/014. Inference semantics and provider execution remain in their existing layers. |
| Extension descriptors and resource envelopes | [P085: operator-sovereign extensibility](085-operator-sovereign-extensibility-and-experiment-packages.md) | [S048: Operator-Sovereign Extensibility](../60-solutions/048-operator-sovereign-extensibility/048-operator-sovereign-extensibility.md) | Descriptor admission/withdrawal and existing limit algebra constrain composition; P091-002/004/006/014. File order is not signer authority or a replacement for an envelope. |
| Federation-derived runtime configuration | [P076: federation identity and selector](076-federation-identity-and-network-selector.md) | [S041: Federation Root](../60-solutions/041-federation-root/041-federation-root.md) | Preserve root-derived values as explicit domain derivations during inventory/resolution/migration; P091-001a/004/010/015. Root activation and authority remain separate, including restart-only application. |
| Discovery and API description | [P072: capability registry](072-capability-registry.md), [P068: API projection](068-api-surface-projection.md) | [S037: Capability Registry](../60-solutions/037-capability-registry/037-capability-registry.md), [S034: API Surface Projection](../60-solutions/034-api-surface-projection/034-api-surface-projection.md) | Register five operations with distinct read-dispatch/operator-control flags and project implemented routes/DTOs; P091-002/005a/015. Discoverability grants no authority and does not advertise unimplemented routes. |
| Commit/application history and recovery | [P062: temporal storage convention](062-temporal-storage-convention.md) | [S028: Temporal Storage Convention](../60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md) | P091-006/007 consume append-only facts and rebuildable projections; the file/journal ordering protocol is P091 work, not atomicity already supplied by S028. |

[P090: Inference Execution Provenance](090-inference-execution-provenance-and-non-local-disclosure.md)
is a related **reuse and semantic-boundary reference**, not a configuration
consumer changed by this proposal. Its carrier, projection, registry-CAS and
inventory idioms inform P091; configuration never proves realized locality or
egress. Likewise, the Corpus examples in the Node audit are precedents, not a
requirement to change Corpus or Room contracts for the first configuration slice.

P091-015 must extend this map and the reciprocal proposal links when later
adoption work identifies another concrete integration owner. Do not link
every domain merely because it has settings, or infer proposal-wide readiness
from a reference or a completed configuration fixture.

### Upstream intent and receiving-layer responsibility

User sovereignty, inspectability, explicit trade-offs and local-first operation
motivate this work. The Ontological Basis is a critical lens, not a deduction of a
particular directory layout. This proposal makes the engineering choice concrete:
operators can locate decisions, inspect their derivation and change them without
depending on one interface or memorizing hidden channels.

The receiving layer adds stable setting addresses, source and activation records,
and testable change semantics. It does not create authority or rewrite the
Constitution, operator-binding, consent, package-admission or revocation contracts.

## Identity and revision vocabulary

The following names are normative within P091. Do not use an unqualified
"generation" for different identities or derive one counter from another.

| Field | Identifies / owns change | Equality and fencing |
| :--- | :--- | :--- |
| `source-set/revision` | An immutable, context-selected source snapshot, including membership, selection rules, order, absent-target markers and content revisions | A canonical digest, not a counter; changes when any bound input changes. A relevant plan subset has its own explicit membership and revision. |
| `descriptor-set/generation` | Revision counter owned by one sealed, admitted descriptor-set artifact | Monotonic JSON-safe integer 1..9007199254740991, paired with `descriptor-set/ref` and `descriptor-set/digest`; expected-digest CAS, checked increment, exhaustion refuses. Never compare counters across different sets. |
| `resolution/id` | Immutable resolved view binding `source-set/revision`, exact descriptor-set identity, context, constraint snapshot and resolver/normalization revisions | Content-bound identity, not an activation counter; equal values alone do not imply equal resolutions. Retained evidence allows replay. |
| `activation/generation` | Durable, per-component-instance application sequence binding the selected `resolution/id` and consumption receipt | Owner-local monotonic JSON-safe counter with the same nonzero range; restart must not reset/reuse it. Pending attempts do not manufacture acknowledged consumption. |

`descriptor-set/generation` follows `InferenceProviderRegistry`'s sealed-artifact
CAS idiom, not a global allocator. Registry admission may reuse
`SemanticRegistryBinding.activation_generation` as an existing domain field;
that field is not P091's `activation/generation`. Source revisions and resolution
identities are not aliases for either counter. Host persistence serializes CAS;
a pure checked increment is not cross-process synchronization.

Exact digests belong to authorized internal bindings. Redacted exports may replace
sensitive identities with audience-scoped opaque handles; a public digest must not
become an oracle for low-entropy settings or secrets. Such a projection is not a
new editable source or an unredacted CAS credential.

## Proposed Model / Decisions

### 1. A setting has an address, not an incidental storage location

A durable behavioral setting is an operator- or user-declared value intended to
control future behavior until changed. Its address consists of:

- an admitted scope, such as node, module instance or workflow definition;
- a canonical key/path owned by the responsible component;
- the relevant definition or contract revision when meanings can evolve.

The physical file is an editable source for that address, not its identity. Use
JSON Pointer for exact tree selection, including escaping namespaced keys: the
literal key `classify/labels-max` occupies the segment `classify~1labels-max`.
Human aliases may exist, but must resolve to one address or report ambiguity.

Domain owners expose setting descriptors with type/schema, default source,
supported scopes, composition rule, validation owner, sensitivity, editable
targets, application mode and manual reference. Share the descriptor mechanism,
not a hard-coded closed list of all components, workflows or profile meanings.
Installed modules may contribute descriptors through host-admitted package data;
configuration cannot invent a new executable merge operation or authority root.

Known active settings reject misspelled keys and unsupported scopes. Uninstalled
or inactive module declarations may be retained as explicitly unvalidated source
material, but must not silently take effect or count as validated coverage.

Descriptor admission, source precedence and runtime consumption are independent.
Use `SemanticEntryHeader`/sealing and `SemanticEntryProvenance` as reference idioms
for descriptor origin, and the registry's explicit unresolved ceilings for
admission constraints. Distribution/operator-enabled inputs are concrete sets in
that precedent; not every axis is already tri-state. Configuration descriptors
specialize the header idiom as `CorpusThematicProfile` does, without importing
Corpus semantics or making the semantic registry a JSON value merger.

For example, uninstalling middleware may withdraw its descriptor while leaving
`50-<config_key>.json` unchanged. Then `descriptor-set/generation` changes and
`source-set/revision` can stay equal; the new `resolution/id` cannot reuse the
old validation result. Retain the old resolution for historical explanation.
Report `descriptor-invalidated` for an affected prior application binding;
re-evaluate current-use authority and the domain's stop/degrade rules before new
work. Neither retained bytes nor an old consumption acknowledgement re-admits the
descriptor. Withdrawal, replacement and re-admission require explicit host facts.

### 2. File-backed declarations are the source of durable behavioral intent

Ordinary durable settings must not exist only in a GUI database, browser storage,
process environment or service manager argument. GUI, CLI and text editing target
the same declared files. A database may index configuration, record transactions
or retain activation history; it must not become a competing hidden source of
ordinary configuration values.

Distinguish the following classes:

| Class | File-facing contract | Independent boundary |
| :--- | :--- | :--- |
| Ordinary durable setting | Editable declaration or inherited default with an editable target | Component validation and application policy |
| Secret | Configured reference to an approved secret source, not mandatory plaintext | Secret-store access and disclosure policy |
| Signed consent, resource envelope, passport or revocation | Inspectable reference/projection and an explicit admission operation | Existing signer, operator-binding, scope, expiry and revocation facts |
| Runtime observation, conversation, counter, result or lease | Read model linked where relevant, not an editable setting | Owning runtime/domain state machine |
| One execution's input or temporary narrowing | Explicit invocation/context source, not silently persisted as a global preference | Caller authority and domain limits |

A source file can request a policy or reference a signed artifact; editing it does
not manufacture approval. P071's approval ledger and derived sidecars retain their
roles. Deleting a projected file is not revocation, and restoring an old file is
not permission to restore an expired grant.

### 3. Preserve recognizable files and make source selection explicit

The initial compatibility baseline is the existing node configuration directory,
module-local configuration and admitted package fragments. Ordinary operator JSON
fragments already fit the existing loader; automatic target selection and the new
diagnostic/recovery contracts remain P091 work. The selected V1 layout preserves
existing workflow declarations and uses per-component operator fragments with a
common fallback (resolved OQ-02/OQ-03):

```text
<data-dir>/
  config/
    10-base.json
    50-<config_key>.json
    80-operator.json
    90-operator-<component-name>.json
  middleware/
    <module-id>/config/
  middleware-packages/
    <package-id>/config/
  storage/
    <configuration-owner-store>/
```

- Keep existing `10-base.json` and module fragments readable during migration.
- `90-operator-<component-name>.json` is the default for sparse interactive changes;
  `80-operator.json` is the fallback defined below. GUI and CLI share selection and
  display its reason. Files are created only on an authorized commit, not inspection.
- For the first JSON-e Flow case, use an existing instance entry in an
  operator fragment, addressed by its admitted identity and revision. For example,
  the inspected typed map is `middleware_json_e_flow_services`; its instance-local
  `limits` remain owned by the Flow contract. The host binds a workflow context to
  that entry; a filename or display label is not workflow identity or authority.
- The earlier `config/workflows/<workflow-file>.json` and `node-scoped-config.v1`
  sketch was not selected for V1. Reuse the declaring owner's current mechanism;
  this applies to other workflows too, not just JSON-e Flow (Decision 13).
- Package configuration remains read-only factory input. Runtime-home files must
  declare whether they are operator inputs or generated projections; a generated
  projection must never be reloaded as a new independent declaration.
- Follow Solution 028 for persistence. Commit intent/outcome and application facts
  use the existing storage/temporal-log boundary (logical streams such as
  `trace/config/commits/<target-ref>` and `fact/config/activation/<component-ref>`);
  active views are rebuildable projections. Stream refs use validated opaque
  bindings, not client paths. Do not create separate `control/config-transactions/`
  or `control/config-active/` semantic stores. The storage owner chooses the
  physical backend; ordinary readers create neither journals nor projections.
  Transaction-local staging beside a target file is not a second source tree.

Source discovery records explicit file bindings, order and content revisions.
Avoid arbitrary recursive includes or ambient searches through the home directory.
The initial loader preserves documented compatibility order, while reporting
legacy inputs and conflicts. New source kinds require bounded host-owned loaders.

Factory defaults must be inspectable by version and key, including defaults
compiled into domain types. A generated reference file/catalog is acceptable;
copying every default into active operator config is not required. Full expansion
is an explicit export/pinning operation, distinct from sparse materialization.

#### Component name and write-target resolution

Reuse the existing factory inventory and admitted runtime/descriptor ownership
bindings. In `identity_store.rs`, `middleware_seed_fragment_path` builds
`50-<config_key>.json`; `bundled_middleware_module_id` reads `module_id` with a
`config_key` fallback. `middleware_settings.rs` already correlates `config_key`,
executor and module identity with a component. Consolidate these lookups behind
one configuration-owner binding; do not derive identity from `module_name`, a
directory basename or the text of a runtime `component_id`.

There is also a domain-owned filename precedent:
`node:operator-storage/src/lib.rs` exposes
`operator_storage_profile_config_filename()` for
`90-operator-storage-profiles.json`, consumed by
`node:daemon/src/operator_storage_host.rs`. Preserve this explicit source binding;
the new default convention must not rename it or capture it for another owner.

For a validated setting address, select the target in this order:

1. Honor an explicitly selected, authorized source binding or an existing
   domain-owned write target. Do not accept an arbitrary client-supplied path.
2. Otherwise resolve exactly one configuration owner. For admitted middleware,
   reuse the existing `module_id`, or its existing `config_key` fallback when
   `module_id` is absent. A host-admitted explicit file stem may override filename
   presentation without changing that identity. Native components use an explicit
   owner binding rather than masquerading as middleware.
3. A filename stem must match `[a-z0-9]+(?:-[a-z0-9]+)*` and be at most 96 ASCII
   bytes. A matching resolved module identifier can be used unchanged. Do not
   lossy-normalize underscores, case, Unicode, slashes or dots into hyphens.
   A valid but non-filename-safe identity needs an admitted stem or the common
   fallback; an invalid explicit stem is an error, not a fallback trigger.
4. A subcomponent without its own admitted filename binding shares the owning
   component's file. Keep its exact key path and instance identity inside the
   declaration. A separate subcomponent stem needs an explicit unique binding;
   do not split `component/middleware/...`, dotted IDs or execution trace paths
   to invent hierarchy. Multiple instances may share one owner file while their
   declarations remain distinctly scoped.
5. When a known setting has no component-specific filename binding (for example
   a node-wide setting), select `80-operator.json` if it is an allowed target and
   report the fallback reason. Missing component files are created on commit;
   their absence alone does not trigger fallback. Unknown setting/owner, ambiguous
   ownership, reserved-name collision, path escape, permission denial or a failed
   write refuses; none redirects the write into the common file.

| Existing identity/source | Selected default or retained target |
| :--- | :--- |
| `config_key=arca`, `module_id=arca` | `90-operator-arca.json`, retaining the `arca` key |
| `config_key=sensorium_workbench`, `module_id=sensorium-workbench` | `90-operator-sensorium-workbench.json`, retaining the `sensorium_workbench` key |
| Subcomponent owned by `sensorium-workbench`, no separate file binding | The same Workbench file, with its own nested key/scope |
| Known node-wide setting without a component file binding | `80-operator.json`, with an explicit fallback reason |
| Existing operator-storage profile writer | Retain `90-operator-storage-profiles.json` through its domain-owned binding |

Validate uniqueness of owner/stem and reserved target bindings before admission.
Do not choose a winner by discovery order, auto-number a collision, or rename
existing `50-*.json` files. A changed owner/stem is an explicit source migration.
The common fallback file may hold several owners; authorization stays per setting,
not per filename. Group multi-owner patches by their selected targets and preview
each group; do not silently collapse them into the fallback to obtain one write.

Retain existing deterministic filename ordering: `80-operator.json` naturally
precedes `90-operator-<component-name>.json`. No special comparator, source-group
priority or new filename parser is needed. Specific ordinary values may override
common ones; neither prefix bypasses domain constraints or scoped authorization.
An existing `90-operator.json`, if present, remains an explicit legacy source until
an authorized migration previews its move/merge into `80-operator.json` and proves
the intended effective values. Do not maintain two fallback files or silently
discard a later legacy override. Other source classes retain their declared order;
explanations and source-set checks bind actual order and owner-mapping revisions.

Multiple sources may declare the same address: that is layering, not an ownership
error. For every affected address, `plan` must predict the effective value after
the proposed commit under the pinned resolution inputs. Editing `80-operator.json`
while `90-operator-arca.json` still wins yields an unchanged predicted value and
a derived `shadowed` diagnostic. An explicitly confirmed shadowed commit is
allowed; its receipt says no resolved-value change for those addresses, not
"applied". It does not assert equality with an already different active runtime.

Reset removes only the selected declaration. If the shared file becomes `{}`,
retain that empty object and its file permissions/identity; it contributes no
setting values. Removing the empty file is a separate authorized cleanup, not an
implicit side effect of reset or inspection.

### 4. Scope, precedence and authority are separate axes

Select sources for an exact context before composing their values. A typical
ordinary setting sees distribution/package defaults, applicable operator files,
and an admitted workflow overlay. File order is deterministic within each source
class; scope selection must not silently change source authority.

There is no universal rule that the most specific scope wins. A workflow may
replace an ordinary preference where allowed, but cannot widen a host safety
ceiling merely by being more specific. A module cannot replace another module's
namespace or an operator restriction through a late-sorting filename.

For every selected source retain its actual class: a copied factory value is not
proof of signed operator approval, and peer policy is not local operator policy.
Federation-root activation and other post-load domain transformations must remain
explicit derivations rather than being mislabeled as a file override.

Bootstrap needs a small exception: CLI/environment can locate the node data/config
root before those files can be read. Secret-source mechanisms are explicit too.
Every other legacy behavioral CLI/environment input receives an inventory entry,
a canonical setting address and a migration path. Do not add new environment-only
behavioral settings. Existing invocation overrides remain visible as ephemeral
sources until migrated; they never silently write themselves into durable intent.
An active diagnostic snapshot records their non-secret contribution so online
inspection can explain behavior which offline file inspection alone cannot know.

Authority context must be supplied by its admitting owner and pinned explicitly;
file presence, a package name or a copied factory value is not that context.
`CorpusReasoningAnswerV2::bind_unknown` is an analogous boundary rule: it requires
an explicit owner-supplied processing boundary instead of inferring it from the
respondent. P091 reuses this discipline, not Corpus's inference DTO.

### 5. Composition is deterministic and remembers its derivation

Separate source acquisition from a pure operation of the following shape:

```text
resolve(retained_inputs, detail = values-only | with-derivation)
  -> resolution + diagnostics + optional derivation_index
read(resolution_id, admitted_address) -> immutable value_or_refusal
explain(resolution_id, admitted_selection, projection) -> bounded explanation
```

The pure resolver performs no filesystem, network, secret-store, process or
activation I/O. Host adapters acquire and authorize bounded snapshots; existing
domain resolvers own policy meaning and current-use revalidation.

Default composition rules:

| Value/contract | Rule |
| :--- | :--- |
| Ordinary object | Recursively compose declared keys |
| Ordinary scalar or array | Later applicable source replaces the earlier value |
| Identified collection | Domain-declared replacement, keyed composition or append-only rule; never guessed from JSON shape |
| Safety limit or permission set | Domain-owned `min`, `max`, intersection or another registered relation |
| Signed approval/profile | Existing admission, revision, validity and domain composition rules |
| Incompatible values or unsupported operation | Typed refusal, not silent coercion or arbitrary selection |

Omission means inherit. An explicit value remains an explicit declaration even
when equal to today's default; this does not falsely claim that it narrowed a
P085 limit. `null` retains schema-defined meaning and is not a universal delete
operator. Removing a declaration from a chosen writable source restores
inheritance from that source; it does not remove another source's constraint.
If a domain supports tombstones, they are a separately declared operation.

Separate retention from materialization. Before a resolution can be provisioned
or acknowledged, retain bounded replay inputs: selected source values/revisions,
the exact descriptor artifacts and admission context, constraints, scope,
resolver/domain-port versions, and normalization inputs/record. Secret values
are not copied into public history; retain protected evidence or explicitly mark
a historical explanation unavailable when it can no longer be reconstructed.

The startup `values-only` path need not construct contributor lists. A later
explanation deterministically replays these pinned inputs and lazily builds an
index by JSON Pointer, never reconstructing provenance from the final JSON or
today's files/descriptors. A merge/normalization log captured during resolution
is valid source evidence. The indexed view, not an unstructured event list, is
the query contract. Cache it in memory; authorized host materialization may persist
a rebuildable artifact keyed by `resolution/id`. Ordinary inspection still writes
nothing. Both modes must return identical values and validation/refusal decisions.

A subtree has per-pointer contributors, not one guessed owner. Preserve decisive,
equal, shadowed and rejected inputs where needed to explain intersections,
replacement of arrays/ancestors, empty objects and domain-derived paths. Do not
promise one winner for an intersection, or allocate only for declared leaves
while losing implicit defaults, structural replacement or derived values.

### 6. Declared, resolved, active and observed are distinct

| View | Meaning |
| :--- | :--- |
| `declared` | Exact declarations in selected source revisions, with validation status |
| `resolved` | Candidate values validated for the pinned inputs of one `resolution/id` |
| `active` | Resolution acknowledged as consumed by the owning component instance, bound to `activation/generation` |
| Runtime observation | What happened during an operation; linked separately, never inferred from a save |

Use separate closed, kebab-case types for application state and operation refusal.
`ConfigApplicationState` contains `provisioned`, `active`, `pending-reload`,
`pending-restart`, `approval-required`, `application-rejected`,
`descriptor-invalidated` and `unknown`. A reason code and owner binding accompany
every non-active result. `ConfigRefusal` is an operation failure, not one of these
states: `missing-key`, `denied`, `unavailable-context`, `host-unavailable`,
`unsupported-contract`, `invalid-source`, `source-conflict`,
`descriptor-conflict`, `constraint-conflict`, `resolution-unavailable`,
`invalid-target`, `limit-exceeded`, `persistence-failed` or
`recovery-required`. Refusal detail codes are versioned and bounded, not raw
error text. Serialization uses `#[serde(rename_all = "kebab-case")]`.

`provisioned` means the host delivered the named resolution but has no consumption
acknowledgement. It must not be reported as `active` or collapsed into an
unexplained `unknown`. Component unavailability is a separate observation;
retain a last-known acknowledgement with freshness rather than claiming current
liveness. An apply failure preserves any prior acknowledgement and reports the
failed target separately. Descriptor withdrawal invalidates current admission,
not the historical fact that an older resolution was consumed.

P091-002 freezes a table-driven transition/receipt contract: provision precedes
acknowledgement, pending/approval states do not imply delivery, refusal is not
activation, and descriptor invalidation prevents automatic re-admission. An active
query uses retained inputs for the acknowledged `resolution/id`, not current files.
Multi-component queries return per-instance `activation/generation` and mismatch;
there is no invented atomically active whole-node counter.

#### Historical replay does not renew time-limited authority

Replay evaluates the retained inputs at their recorded validation time. It may
correctly reproduce a historical admission that is no longer usable. Keep that
preimage and `resolution/id` unchanged; current-use admission is a separate
evaluation bound to that resolution, phase, current constraint evidence and a
fresh host-owned time context. Record its `evaluated/at`, outcome and evidence
refs separately, not as a replacement historical verdict.

`commit` rechecks the plan's commit deadline and applicable authority windows.
Every `apply`, including queued dispatch, restart recovery and retry, rechecks
time-dependent authority/constraints immediately before applying behavior. A
commit receipt or provisioned snapshot is not a lease extending their validity.
Use the owning domain's interval semantics (an exclusive `valid/until` refuses
at or after its boundary); client-supplied replay time cannot establish current
validity. Unavailable/unreliable time evidence refuses as `unavailable-context`
with `time-context-unavailable`, rather than assuming the recorded time is current.

Expired constraints return `ConfigRefusal::ConstraintConflict` (wire
`constraint-conflict`) with reason `constraint-expired`; a not-yet-valid window
uses `constraint-not-yet-valid`. The attempted application is
`application-rejected`, with that reason and no new consumption acknowledgement.
Preserve the durable save and any prior historical acknowledgement. Renewal or
fallback that changes resolved values or admitted inputs requires a fresh
resolution and applicable approval, not silent recomposition during `apply`.
No additional application-state variant is needed for expiry.

Retain `config-time-expiry-between-phases`: plan at T under an envelope valid
until T+1h, commit at T+50m, apply at T+70m must refuse without lifecycle effects,
while historical replay still reproduces the original verdict. Controlled-clock
fixtures also cover pre-commit expiry, the exact expiry boundary, not-yet-valid
constraints, unavailable current time, and expiry during queued/recovered apply.

In-flight work retains its admitted binding, subject to expiry, immediate
revocation and safety checks. Replay cannot bypass current-use authority or
rewrite operation evidence. P090 locality and egress observations cannot be
inferred from an active configuration. Atomic activation groups require a
separate owner/protocol.

### 7. Explain any key or subtree through one read contract

The proposed CLI spelling is illustrative:

```sh
orbiplex-node-daemon explain-config /inquirium/resource_profile --workflow research --view resolved
orbiplex-node-daemon explain-config /inquirium/resource_profile --workflow research --view active --format json
```

The same bounded host read contract serves CLI and GUI. An explanation includes:

- exact address, context and requested view;
- value or explicit unavailable/redacted status;
- source ref, source class, revision/digest, file and JSON Pointer where applicable;
- the per-key derivation rule and participating, shadowed or rejected declarations;
- descriptor and resolver revision, and the bound constraint context;
- requested `resolution/id`, acknowledged `resolution/id`, per-instance
  `activation/generation` and application status;
- writable targets, permission/approval requirements and a manual reference.

Read access is scoped independently of edit access. The host checks the caller
and requested scope before acquiring sources; a key query must not become an
arbitrary-file reader or reveal another participant's private configuration.
An unavailable workflow, hidden source or denied scope produces a bounded refusal
without leaking its contents. Source paths are resolved only through admitted
bindings and confined loaders, not directly from a caller-supplied path string.

For example, a hypothetical `classify/labels-max` value of 8 can explain
`min(distribution: 32, node: 16, workflow: 8)`. Another key in the same queried map
may inherit only its distribution value. An equal-valued declaration remains
visible without changing the existing domain resolver's narrowing semantics.

Offline `declared`/`resolved` inspection reads the selected files and available
versioned descriptors without starting middleware, fetching remote packages,
materializing defaults or retrieving secret values. Missing authority/context
produces an explicit unresolved constraint, not an optimistic approximation.
For package-supplied descriptors, offline validation is explicitly unresolved
unless a pinned export supplies the admitted descriptor set and its owner-issued
admission/constraint context. Use the semantics of
`SemanticRegistryCeiling::Unresolved`, never infer admission from installed files.
A historical export proves only resolution at that bound context, not current
package approval, revocation status or permission to execute.
Offline inspection does not claim `active`; a retained acknowledgement is shown
only as last-known with its `resolution/id`, `activation/generation` and freshness.
Authenticated CLI-to-host transport is compatible with read-only online
inspection; the prohibition concerns implicit source fetching and producer I/O,
not transport of the inspection request itself.

Separate a local diagnostic projection from a redacted export using per-field
`Retain | Redact` choices for values, source identities, paths and secret refs.
These choices request disclosure; they do not grant it. Redaction must not turn
an unresolved/refused result into an apparently validated one. Secret values must
not leak through losing declarations, diffs, diagnostics, hashes or error text.
Sensitivity follows overlapping value paths in the same scope, independently of
descriptor owner or contract revision. A retained sensitive ancestor protects
its descendants, and a selected subtree inherits sensitivity from its described
children. Owner/revision still constrain address admission, not declassification.
Retained withdrawn/unavailable descriptors can restrict disclosure but never
grant address coverage. If an overlapping descriptor cannot be inspected,
inspection refuses rather than assuming ordinary data. Fresh resolution still
requires admitted descriptors; this rule also protects historical query inputs.
Conversely, selecting an ancestor
does not authorize disclosure of sibling values without admitted descriptor
coverage. A query must refuse such an incompletely described subtree.
Use opaque secret refs/revisions, not public hashes of low-entropy secret values.
Absolute local paths may be shown in authorized local inspection, but are not
written into committed documentation or portable/durable audit exports.
Bound source count, bytes, depth, derivation fan-out, subtree size, output size and
history retention. At a fan-out bound, require an authorized aggregate reference
or return `limit-exceeded` with a conservative summary; never silently drop a
constraint, refusal or contributor. Details may be unavailable, not falsely
complete. Compose diagnostic summaries through an explicit conservative decision
table (admit/warn/deny idiom), keeping reasons distinct.

### 8. GUI, CLI and file editing share the change semantics

GUI/CLI submit a source-targeted patch, expected `source-set/revision`, pinned
descriptor-set identity and constraint context, and intended application mode.
The host:

1. checks caller authority, target ownership and path confinement before acquisition;
2. acquires bounded inputs and binds the plan to a base `resolution/id`;
3. patches the declaration, not the expanded effective tree;
4. resolves/validates the candidate through the same domain ports as inspection;
5. returns the source diff **and predicted effective values for every affected
   address**, including derived dependents, with shadowing, impact and approvals;
6. rechecks all plan preconditions, the commit deadline and current authority
   windows under writer coordination;
7. persists intent, atomically replaces the target, records durable outcome, then
   separately requests and records application with Decision 6's fresh time gate.

"Relevant source set" means every input that contributes to, or could shadow,
a touched address or its dependent result: ancestor/object/array replacements,
defaults, ephemeral overrides, and membership/order/selection rules too. Bind
directory/source-selection membership so a newly appearing fragment conflicts
even if no formerly selected file changed. If a domain cannot safely narrow this
dependency closure, bind the full selected set. Descriptor-set and constraint
preconditions are separate: unchanged source bytes do not preserve validation
after withdrawal. Any changed bound input requires a new plan; diagnostics name
the changed class without leaking unauthorized data.

A narrowed source precondition must not authorize activating stale, untouched
values from a broader old resolution. Bind the complete application unit's inputs
when that unit is replaced; otherwise require its owner's explicit scoped-apply
contract. V1 may conservatively use the full selected set.

Keep `source-conflict` as the refusal family, with a closed, bounded reason:
`affected-input-changed`, `unrelated-source-content-changed`, or
`source-change-unclassified`. The second reason requires host proof that only
content outside the affected dependency closure changed, with source selection,
order, descriptor bindings and constraints unchanged. An ancestor replacement or
an unknown dependency is not an unrelated edit. Classify from retained/current
inputs, not merely the final value; disclose no unauthorized paths or values.

For example, an edit of owner A's independent address in `80-operator.json` can
invalidate owner B's plan through whole-file fencing. The host may identify that
as unrelated; it still refuses the stale commit. A client may request a bounded
automatic **replan** preserving B's exact patch and target, but receives a new plan
with fresh preconditions and predicted values. This is not permission to reuse
the stale plan, silently commit/apply, or transfer its approval. Existing explicit
automation authority must independently cover any subsequent write. If safe
classification or disclosure is unavailable, use `source-change-unclassified`.

Host seeding, including `middleware_seed_fragment_path` writes, participates in
the same serialization protocol. Bootstrap materialization and pending recovery
finish before operator commits are admitted; later seed/package source updates
take the same host lock and invalidate affected plans. Reads never seed. Manual
non-cooperating writers remain a documented filesystem limitation, not an excuse
to omit coordination between the host's own writers.

GUI must expose the affected key and file, allow authorized target selection, and
support explicit inheritance restoration. A later source that shadows the write
must be derived and reported before saving; a saved-but-shadowed change is not
an applied value. Commit may accept that explicit plan, with a receipt indicating
no resolved-value change for the affected addresses. Redacted callers receive
authorized projections of predictions, not leaked secret values or fingerprints. Persist only requested deltas, preserving unrelated declarations.

Manual editing remains a first-class path. A read/validate/apply operation sees
file edits through the same loader and validators without requiring GUI state.
For pre-existing or externally edited files, startup/explicit apply records an
admitted durable source snapshot and its `resolution/id`, not a fictitious GUI
commit or retroactive intent. This observed-source admission is separate from
the intent/replace/outcome protocol for P091-owned writes; both feed the same
application boundary. File access does not bypass approval of activation. Simultaneous
GUI/CLI edits use conflict detection rather than silent last-writer wins. External
editors should participate in the documented lock/edit protocol; do not claim
atomic compare-and-swap against arbitrary non-cooperating filesystem writers.

Successful configuration commit does not automatically authorize a separate
external effect. Reload, restart, signed approval and irreversible operations
retain their own contracts. Partial activation or an unavailable component is
reported and reconciled, not disguised as successful whole-node application.

#### Existing middleware on/off remains behind the shared interface

Retain the existing middleware on/off implementation. P091 adds a thin host-owned
wrapper around its settings and application operations, not another supervisor
or a second implementation of toggle semantics. This follows P019's component
control boundary and P080's dependency-aware lifecycle contract.

The shared P091 contract becomes the single programmatic control path for durable
`enabled` changes: GUI, CLI and retained middleware-settings endpoints use the
same source selection, validation, commit and application accounting. Existing
entry points remain compatibility adapters; they must not retain an independent
writer that bypasses the shared contract. Manual file edits remain first-class
declarations consumed through the same resolution and explicit apply path.
One control contract does not mean one physical configuration file.

Keep toggle eligibility, protected-component checks and runtime application with
their existing host/domain owners. Preserve dependency ordering, bounded shutdown,
`operator_stopped`, readiness and current authority checks. Operational start,
stop and restart remain distinct from changing durable `enabled`; the wrapper
must not silently persist those commands as configuration. A successful save is
not proof that the component is running or ready, and a shadowed requested value
must not be applied as though it were the resolved configuration.

For an approved dependent operation such as [P097 catalog setup](097-fresh-identity-onboarding-and-messaging-readiness.md#enabling-contact-catalog-after-saving-the-draft),
bind a single enable request to the exact reviewed setting. Use the
`sha256:` base64url digest of the JCS array
[`orbiplex.middleware.reviewed-enable.v1`, private attempt key,
complete P091 setting plan]. The caller records that commitment privately
before dispatch. P091 admits only a matching, eligible `set` to true,
without archive side effects. Check the live permit after revalidation
under the shared writer. Preserve the existing transition guard, source
selection, file commit and supervisor application fence.

When two approved changes share a settings file, review both against the same
source set and descriptors. Derive the second step by applying exactly
the first reviewed change in memory and running the ordinary planner.
An already enabled first service leaves the original source unchanged,
including an absent override. Require unchanged second-service inputs
and no withheld service in the pair. Rebuild the selected plan from
actual sources at start and under writer ownership before saving. Any
other source change invalidates this continuation. Each purpose retains
its own receipt. A predicted file or a matching current setting alone
cannot settle an earlier write.

Record only the opaque commitment as `plan/ref` alongside the ordinary
audit of a changed setting. Omit participant identity, private draft,
route and request key. Recovery requires a unique successful transaction
for that target, owner, path and commitment, with the original setting
and attempt bound to the retained plan. An already enabled setting
requires no write or lifecycle request. Recover that observation only
while the same enabled plan remains current. Missing evidence cannot
authorize retry or establish that a component is running.

The current `control/middleware-settings.json` may remain an explicitly declared
legacy source behind the wrapper until Decision 9's migration. Preserving the
implementation does not freeze its hard-coded file target or mutating read path:
small extractions and call-site changes are required to join the shared contract.
Do not create a permanent mirror between that file and operator fragments.

### 9. Compatibility and migration preserve intent

Migration is an explicit operation with a source inventory, preview, recoverable
backup, exact before/after resolution comparison and post-restart verification.
No automatic migration runs as a side effect of `explain-config` or validation.

The initial migration must handle:

- middleware toggle files, naming drift and their current precedence;
- factory seeding, generated runtime sections and copied defaults;
- module-local versus node-wide loading, including Python consumers;
- legacy file-selection behavior and filename ordering;
- standalone Node UI arguments and non-bootstrap environment/CLI settings;
- existing signed artifacts and domain-specific sidecar projections.

Do not guess whether an old materialized `enabled` was intentional. Preserve its
effective behavior as an explicit legacy declaration with uncertain intent, then
let the operator choose inheritance. A dry run must show which old sources remain
active; obsolete sources are retired only through an explicit transition, without
maintaining permanent bidirectional mirrors.

Restoring a previous configuration is a new validated change against current
contracts and authority. Retain a protected pre-migration backup plus the source,
descriptor, constraint and resolver inputs needed to establish its effective-value
baseline. A restore fixture must prove equal effective values at all covered
addresses, not just identical bytes. With incompatible current descriptors or
authority, report incompatibility/refuse instead of passing a byte-only test or
silently re-admitting an obsolete descriptor. Compare historical values using the
pinned baseline, then independently validate the proposed restoration for current
use. Counters must not roll back.

Restore does not reverse external effects, resurrect revoked permissions or
justify fallback after integrity failure. Fresh startup with invalid inputs
refuses or enters a named safe degraded mode. A running component may retain its
last admitted resolution only under its domain's current-use rules.

### 10. Documentation is part of the interface

Add a shared Node configuration manual describing source locations, ordering,
scope selection, the three configuration views, inheritance and change lifecycle.
Component manuals retain the meaning of their settings and link to that common
model. Their configuration tables should expose exact keys, types, default
sources, allowed scopes, composition rules, sensitivity and reload behavior.

Reuse descriptor data for mechanical tables and CLI help where practical; domain
rationale remains human-authored. Ship task-oriented HOWTOs for bootstrap, locating
a value, editing a workflow, resolving shadowing and restoring inheritance.
Every interactive setting should lead to its key, explanation and manual.

### 11. A bounded first slice, then an explicit coverage gate

The first retained vertical contains four cases:

1. An ordinary daemon setting, such as `logging.level`.
2. A middleware `enabled` setting edited through GUI and a file.
3. One workflow-scoped configurable parameter, initially demonstrated with an
   existing JSON-e Flow instance. An Arca non-Flow contract fixture must also
   demonstrate that the common scope is not specific to this executor.
4. An Inquirium resource limit using P085's actual narrowing/envelope semantics.

Each case must support locate, explain, edit, validate, save, apply, inspect after
restart, and restore inheritance. A full subtree case must combine inherited and
overridden leaves, including a value constrained by multiple sources.

This vertical does not prove coverage of every component. P091-015 closes the
remaining inventoried durable settings and introduces a gate for newly added ones.
Completion of this proposal requires that wider coverage, not just a useful demo.

### 12. One programmer contract, existing host bridges, explicit standalone mode

Expose a small data-oriented interface rather than requiring each consumer to
know directory order or reconstruct host policy. The following operation names
describe candidate contracts, not registered capabilities:

| Operation | Input | Result / boundary |
| :--- | :--- | :--- |
| Describe | Admitted scope and bounded key selection | Domain-owned descriptors, supported operations and source targets visible to this caller |
| Read / explain | Admitted scope, JSON Pointer, view and `resolution/id` (active also binds component receipt) | Immutable value/subtree, validation status and bounded derivation; no implicit reload |
| Plan change | Source binding, sparse patch/reset, base `resolution/id` and expected input identities | Candidate resolution, predicted effective values and semantic impact; no writes or activation |
| Commit | Authorized plan and expected source/descriptor/constraint bindings | Durable save receipt or typed conflict/refusal; no implicit application |
| Apply / inspect application | Durably admitted `resolution/id`, admitted component instance and expected `activation/generation` where present | Existing lifecycle operation and separately queryable application receipt |

The port has the same value, refusal and identity semantics in Rust and Python,
not necessarily identical function signatures. Distinguish missing key, denied
scope, unavailable context/host, unsupported contract, invalid source, source-set
conflict and pending/rejected application. A getter must not silently turn any of
these into a local default; defaults belong to admitted descriptors/sources.
Acquire/resolve once, then query an immutable handle explicitly carrying
`resolution/id`. The high-level CLI may acquire that handle for the operator;
low-level `read(resolution_id, address)` must not rescan files per key. Unknown,
expired or evicted identities return `resolution-unavailable`, not a fresh view
under an old ID. Reading a newer view never activates it.

Recommended reference implementation:

1. Rust consumers use the pure configuration contract and domain ports directly.
   Extend/reuse `json-utils` for ordinary mechanical merging; keep source identity,
   configuration validation and domain policy out of that utility crate.
2. Supervised Python uses a small non-UI configuration client. Once attached, it
   invokes the same host operations through P080 `host-capability.invoke`, using
   `ChannelJsonRuntime.invoke_host_capability`. Retained HTTP deployments use the
   existing `/v1/host/capabilities/<capability-id>` family. Both terminate in one
   handler/contract; transport is not a second semantic implementation.
3. Before process launch, the host can supply a bounded, immutable, module-scoped
   snapshot bound to component/instance, schema and `resolution/id`. Python startup
   decodes that snapshot instead of depending on a not-yet-ready channel or merging
   mutable directory contents again. Reuse supervisor provisioning and admitted
   runtime-home projections; the snapshot is derived, not another editable source.
   Read-only access and source binding are enforced by the host, not inferred from
   a module's claim about a file digest. A component reports successful consumption
   separately from the host merely making the snapshot available (`provisioned`).
   Use a digest/size/inline-or-ref carrier; 16 KiB is the initial inline ceiling,
   with smaller transport limits allowed and finite total limits frozen in
   P091-002. Above it, reuse the admitted object store. Before channel readiness,
   the supervisor provides a verified scoped file/handle; startup cannot require
   a capability call to retrieve the snapshot that initializes the channel.
   Process environment carries a locator/binding, not the whole configuration.
   Content addressing alone grants no access.
4. A Python unit test or standalone library may receive an explicit value snapshot
   by dependency injection. Offline operator resolution can use the same Rust core
   through a one-shot CLI adapter without starting the daemon. A Python-only
   installation can consume an exported snapshot; full live resolution without a
   Rust helper is outside selected V1 scope (resolved OQ-01), not an implicit fallback.

This follows `inference.policy.evaluate` and `service.order.result.prepare`: Python
packages requests and checks bound responses; Rust owns shared semantics. It does
not require all configuration clients to depend on the UI helper package. Reuse
its environment/HTTP mechanics through a non-UI seam where justified.

Read access is separately admitted by scope/key, including for a module reading
its own configuration. Operator plan/commit/apply stays on the operator control
boundary; a middleware host token or self-asserted component id is not a daemon
control credential. Any delegated write needs a separately scoped grant.
Register all five operations in one discoverable P072 inventory, with the
following policy. P091-002 registers these contract identities; runtime routes
remain unimplemented and unavailable:

| Candidate operation | `dispatchable` | `host-route` | `docs.human-registry` | Invocation boundary |
| :--- | :--- | :--- | :--- | :--- |
| `config.setting.describe` | `true` | `true` | `true` | Scoped host read |
| `config.value.explain` | `true` | `true` | `true` | Scoped host read, including value-only selection |
| `config.change.plan` | `false` | `true` | `false` | Authorized operator control |
| `config.change.commit` | `false` | `true` | `false` | Authorized operator control |
| `config.activation.apply` | `false` | `true` | `false` | Authorized operator control |

`docs.human-registry` denotes `docs: {"human-registry": ...}`, separate from
`flags`. It selects the curated `CAPABILITY-REGISTRY.en.md` / `.pl.md` tables;
it is neither a visibility permission nor a general "documented" flag. Include
the two common read contracts there, following `inference.policy.evaluate`;
keep the three operator-control entries out of that table, following
`operator.extension.lifecycle`. All five still belong in the machine registry,
appropriate API projection and operator documentation. P091-002 synchronizes the
two human tables and passes `make check-capability-registry` on registration.

All use `surfaces: [host-local]`, `advertisable: false`,
`federated-discovery: false` and `passport/eligible: false`. Do not invent a
signing domain for an unsigned local operation (`signing-domain: false`). Registration/discovery is not a
grant: generic module dispatch must refuse the three non-dispatchable operations,
even when it knows their schemas. Host routing independently checks operator
credentials and target scope. Discoverable descriptors are projected only within
the caller's authorized scope; no unrestricted enumeration.

Do not send the complete node configuration or secret values to every module.
Secret references retain their independent access rules; a configuration snapshot
does not issue or renew a grant.

No silent switching is allowed from the host-managed mode to ambient file/env
loading after timeout, denial, version mismatch or channel failure. Retaining an
already admitted snapshot is a domain-governed action, never evidence of current
authority. Migration may retain an explicitly selected legacy loader with visible
coverage limits; it must not claim P091 conformance or mix old and new sources.

### 13. Workflow configuration is an owner-bound scope, not an executor synonym

In P091, workflow settings are durable declarations controlling a named workflow's
future behavior: for example parameters, dependency/selection policies and limits
supported by that workflow's owning contract. This is broader than JSON-e Flow
and independent of the plan language or implementation language. One run's inputs,
results, retries already performed and progress remain invocation data or facts,
not editable configuration. A template example is not active operator intent until
explicitly selected and instantiated/admitted.

Reuse existing owner-specific definitions and configuration mechanisms (OQ-02 A),
with a thin configuration binding containing:

- the admitted owner/handler identity and definition or instance identity;
- the definition/source revision and relevant plan/setting contract revision;
- an exact setting path, editable source binding and domain-owned validation;
- the bound run context when inspecting an invocation's effective values.

`workflow_kind` selects a handler family, not a unique workflow, filename or grant.
Resolve it through the existing supervisor contract and bind the actual owner;
missing or ambiguous handlers do not become JSON-e Flow or another default engine.
For JSON-e Flow, the port uses the existing executor/instance binding instead;
do not invent a workflow-kind registration merely to expose its configuration.
CLI workflow aliases must resolve to these identities, not just match a label.

Arca's `arca.workflow` configuration and JSON-e Flow's existing instance fragments
provide two concrete source adapters. Their parameter schemas, normalization,
merge constraints and apply rules remain domain-owned. Future workflow handlers
can supply the same small descriptor/resolution port without a central enum of
workflow meanings or a mandatory JSON-e representation. P091 is not a replacement
orchestration engine and does not claim that every declaration is executable by
every handler.

The generic definition CRUD currently stores open `plan` values in append-only
records. P091-001a classifies fields needed for first-slice bindings; P091-001b
classifies the remaining fields. Neither exempts durable behavioral controls
merely because they are stored as domain resources. Such controls need file-backed
sources and owner-mediated projection/admission to claim P091 coverage. Retain
definition/run identity and historical records; migrate selected controls with
explicit source/revision bindings rather than adding an unsynchronized JSON copy
of the whole workflow store. Authoring or editing a file never triggers a run.
Non-file-backed controls remain a named migration gap until P091-010/P091-015
cover them. This preserves 2A without pretending that all current workflow CRUD
already satisfies the file-backed rule.

The first live acceptance can remain JSON-e Flow. P091-009a requires an early Arca
contract fixture for scope, source selection and refusal; P091-015 owns the
remaining actual consumers. This demonstrates an open boundary without making
all of P029/P033 or every orchestration extension a prerequisite of the first slice.

## Implementation Recommendations

### Adopted service-control delivery amendment — 2026-10-18

Deliver Messaging `enabled` and ordinary `logging.level` through two separately
qualified deliveries: D1 full pages with real browser preview/write/result and
D2 the P095 component/configuration panel with its own WebView acceptance.
The Node [delivery contract](https://github.com/diapod/node/blob/master/docs/integration/configuration-service-control.md)
owns the code-coupled chunk/evidence map. Each substantial chunk is reviewed and
corrected before advancing. These bounded deliveries do not complete all tasks.

Preserve the existing file order, `80-operator.json`, per-component
`90-operator-<component-name>.json` and explicit legacy `90-operator.json`.
Ordinary declarations retain ordered JSON semantics. A separately described
`operator-decision-wins` strategy protects explicit middleware eligibility
decisions without overriding current admission, dependencies, recovery,
operator-stopped state or participant authority. New installations persist only
actual decisions; old entries of unknown provenance remain protected as
`legacy-unattributed` until explicitly adopted or removed. Factory/seed values
are not evidence of consent. Removal is an explicit operation with predicted
effective value and fresh approval; enabling by external deletion requires the
same exact-revision confirmation as an external true.

Optional `seed_config_pointers` select module-relative RFC 6901 factory values.
With `seed_config: true`, absence retains whole-object materialization, an empty
list writes no seed, and a nonempty list selects only the named values and
necessary parent objects. A list with false/absent `seed_config`, missing or
malformed pointers, duplicates, overlaps and traversal into array elements
refuse before writing. Whole objects/arrays may be selected; the empty pointer
selects the whole settings object exclusively. Strip control metadata. Preserve
create-only and existing-module-declaration guards, never refill deleted fields,
and allow seeding disabled modules without starting them. Materialization is a
separate authorized phase using the common serialization/CAS writer.

An omitted leaf in a newly materialized selective source inherits the factory
value, including `enabled`. The host records the source/address profile
`explicit-enabled-inheritance:v2` in its publication fact, not in config JSON.
That binding remains after ordinary operator edits; it never regenerates fields
or grants edit/start authority. Historical unregistered declarations retain their
explicitly named legacy implicit-module-enable profile. Do not implement this
distinction by copying an unselected `enabled` leaf or treating seed pointer
metadata as a permission. Bind the registered profile into resolution and preview
identities. Unresolved bootstrap publication requires explicit recovery before
ordinary configuration construction, without regeneration or lifecycle effects.

Use sorted keys, two-space indentation and a final newline for written files;
keep JCS semantic identity separate from raw-byte write preconditions. Use the
existing temporal journal, receipts, decision facts and retained active/recovery
evidence; no mandatory JSONL or complete edit history is introduced. Writer
metadata belongs in operation facts, not `_meta` inside configuration.

S020 owns bounded source reconciliation with a file-configured one-second
default interval. Inspection never reconciles or writes. External false follows
normal disable; an external true that raises previously admitted effective
eligibility from false to true, or an enabling deletion, waits for confirmation
of the observed revision. Recording true over inherited true does not stop the
module or create a pending elevation. An already pending elevation cannot
approve itself after an ordinary-source edit. Unchanged decision keys remain
usable after another key changes. Invalid protected-decision documents withhold
all managed toggles and request their normal disable, including running modules;
this revocation-safe policy deliberately does not reuse old true decisions.
It trades availability for refusal of a potentially hidden revocation. Invalid
ordinary layers refuse new application rather than being skipped; preserve the
last accepted active configuration and refuse startup when none is available.
Use actual dependencies to bound failure scope, otherwise withhold the entire
application unit. Expose observation freshness/unavailability and retain only
observed revisions without attributing an external writer or exact edit time.
Persisting an observation does not mean that its lifecycle transition was
attempted. Budget exhaustion must retain still-current unattempted work for a
later tick, while uncertain attempted effects must not be automatically retried.

A disable must also compare current admission with the last lifecycle request:
an approved remove, explicit start and external false may fit between two ticks
that both observe false. Equality of observations is not equality of application
history. Do not lose that first disabling request or reinterpret a reserved
uncertain disable as unattempted. Unchanged true remains insufficient to start a
module or undo an operator stop. The Node consumer, not S020's timing primitive,
owns this distinction and scoped reservation diagnostics are not acknowledgements.

Inspection projects only the admitted setting and its source locators, with no
neighbor values or whole-file digest. It exposes `module/origin`, explicit
unique/missing/ambiguous binding, declared/resolved/admitted/active distinctions,
decision provenance and owner-supplied next operations. Process lifecycle and
participant-scoped `messaging-readiness.local.v2` remain separate axes.
Values and source admission must refer to one private source revision; a
concurrent edit must cause a read conflict, not a mixed-revision projection.
This is a race during a fresh read, not a requirement to wait for S020's next
persisted observation. UI conflict guidance identifies a repeatable read and
last completed observation time/age, without claiming a new observation is
running or treating it as owner unavailability. Advertised next operations are
state-dependent: removal requires a present decision, while adoption requires
pending confirmation or legacy-unattributed provenance.
The scoped operator configuration view composes the existing participant-context
Messaging readiness owner for a valid session matching the current unlocked
participant, with bounded acquisition and identity/session rechecks. Project
owner statuses/reasons and observation time, not passports, bindings or new policy.
Without that context, refuse the composition explicitly rather than substituting
operator access or knowledge of a local participant for participant authority.
Console presentation fencing must include that session's validity without
renewing it merely for a presentation probe. Full-page and panel clients share
this composition; its runtime evidence is separate from the dedicated endpoint.
Preview binds all sources, including factory/seed inputs, and shows scoped
redacted declaration/effective diffs, decision establishment/removal, shadowing
and application mode. Recovery neither renews approval nor starts a service.

D1 is gated by its CSRF/cache/full-navigation isolation and direct runtime
security/recovery tests. `logging.level` must actually save and honestly report
application or restart-required. D2 additionally requires the P095 Stimulus
spike, hardening, lifecycle/focus/late-response behavior and full-page fallback.
Use the same pre/post operator scenario, with qualitative sample-size limits.
The non-elevating-true clarification above was explicitly accepted on 2026-10-18.
Full-page forms remain usable without JavaScript; their optional pinned privacy
guard addresses actual BFCache restoration when scripts execute. With scripts
disabled, functional acceptance does not prove restoration confidentiality:
retain this limitation without waiving the plan's privacy requirement.

The D1 logging file editor uses the owner descriptor's explicit `node-restart`
mode. Saving never invokes the separate daemon reload control. Its result binds
the saved declaration and predicted resolution, while the read projection labels
launch-configuration evidence separately from a process-filter acknowledgement.
The controlled restart/reload gate must verify the new configuration afterward.
Ephemeral `--log-level` remains a final invocation source and may shadow the saved
ordinary declaration; it must not be materialized into that file.

### Ownership and minimal reusable core

Follow `node:DEV-GUIDELINES.md`: immutable data, domain-owned semantics, validation
at boundaries, pure transitions, and refusal/replay evidence before promotion.
Use `configuration-core`, not `config` (an existing data directory). Extract
`configuration-host` only when multiple host consumers justify that seam; do not
create an empty architectural layer. Add dependency-boundary checks with every
current higher-layer consumer listed, including provider/runtime adapter crates.

| Responsibility | Recommended owner | Must not absorb |
| :--- | :--- | :--- |
| Mechanical JSON value transformations | Existing `orbiplex-node-json-utils`; keep its public value behavior compatible | Configuration source order, provenance, I/O and policy |
| Setting addresses, source records, source-aware composition and derivation index | `configuration-core`, over existing `json-utils`; usable by daemon, standalone Rust and offline helper | Filesystem, daemon lifecycle, UI, inference-domain types or domain authority |
| Domain descriptors, constraints and semantic derivations | Existing component core/host contracts | Other domains' policy meanings |
| Bounded source acquisition, target authorization, durable writes and activation coordination | Node host/daemon adapters | A second implementation of domain merge rules |
| CLI and GUI | Clients of shared read/change/apply contracts | Hidden settings stores or client-side policy authority |
| Signed approvals and revocation | Existing P071/P085 and signing owners | Ordinary configuration becoming a signing bypass |
| Materialized module inputs and Python access | Supervisor-provisioned scoped snapshots plus a thin client of the shared host contract | Independent ad-hoc Python/Rust precedence rules, broad config access or a bootstrap RPC cycle |

Do not repurpose `config-sidecar-core` as a generic overwrite engine: its
append-only conflict contract is intentional. Reuse Inquirium's existing profile
resolver and retain its digest encoding and source semantics. P091 may wrap or
reference that result; it must not silently redefine existing signed bytes.

Extract shared owner lookup and a validated filename builder from the current
factory/seed helpers rather than creating another component-name registry. Keep
legacy `50-<config_key>.json` spelling unchanged, including underscores. Apply the
new safe-stem contract to newly selected operator targets only. Reuse explicit
domain filename functions as admitted target bindings; a prefix match alone does
not enroll an existing file into the new ownership model.

### Data contracts before endpoints

The following V1 families now have canonical schemas and Node mirrors. P091-002
still owns completion of their relational freeze gate; schema registration alone
is not proof of complete semantics or implemented routes.

| Candidate artifact | Required semantics / representative fields |
| :--- | :--- |
| `config-setting-descriptor.v1` | `setting/address` (scope, pointer, contract revision), `value/schema-ref`, `scopes/supported`, `composition/rule`, `validator/ref`, sensitivity, `application/mode`, `targets/editable`, `manual/ref`, descriptor provenance and canonical digest |
| `config-source-binding.v1` | `source/ref`, `source/class`, content `source/revision`, optional file/pointer, `order/index`, explicit `admitted/by`; absent targets and selector membership represented in the source-set snapshot |
| `config-resolution.v1` | `resolution/id`, `source-set/revision`, descriptor-set identity, pinned inputs/constraints/context, resolver/normalization revisions and `resolved/at`; activation identity belongs only to the separate receipt, never this preimage |
| `config-derivation.v1` | `derivation/digest`, `derivation/size-bytes`, inline or `derivation/ref`; per-pointer contributors (`source/ref`, role, rule), completeness and `aggregate/ref` when required |
| `config-describe.request.v1` / `config-describe.response.v1` | Admitted bounded selection and projected setting descriptors; refusal before acquisition |
| `config-explain.request.v1` / `config-explain.response.v1` | `view: declared \| resolved \| active`, exact binding, detail selection and field-wise disclosure policy for values/sources/paths/secret refs; validated value or explicit unavailable/refused result |
| `config-change-plan.v1` | Source-targeted patch/reset, base and candidate `resolution/id`, explicit `expected/source-set-revision`, expected descriptor-set identity/constraints, predicted values/impact and expiry |
| `config-commit-receipt.v1` | Transaction/plan refs, verified source outcome, candidate `resolution/id`, per-address resolved-value impact; never an application acknowledgement |
| `config-activation-receipt.v1` | Component-instance binding, `resolution/id`, `activation/generation` where allocated, `ConfigApplicationState`, reason and consumption/freshness evidence |

Freeze separate closed enums for `ConfigView`, source classes and contributor
roles (`decisive | shadowed | equal | rejected`); domain refusal codes extend only
through a versioned contract. Descriptor provenance follows
`SemanticEntryProvenance` (`distribution-default | operator-package`); it is not
the value source-class enum. That enum must also represent compiled defaults,
module/node/operator declarations, invocation overrides and admitted constraints
identified by P091-001a. A generated projection is never an independent source.
Use typed `ConfigApplicationState` and `ConfigRefusal` from Decision 6.

Reuse JCS through `CanonicalJsonProfile::JcsV1` and
`sha256_base64url_canonical_json_prefixed`, with a distinct declared domain per
artifact. Keep display labels/manual text out of semantic identity using a
specified canonical preimage, not arbitrary field deletion. Source content
revisions bind the admitted source content; commit/recovery additionally binds
exact file bytes. Freeze these distinct preimages. Resolution identity excludes
presentation and bookkeeping timestamps such as `resolved/at`, but includes any
time/expiry context that actually affects historical validation. Decision 6's
current-use time evaluation is separate and cannot renew this preimage. Full
internal digests may be sensitive; projected handles/digests must not expose a
hidden preimage.
When signatures are needed, use existing `DomainTag` / `apply_domain_wrap`;
do not change another contract's signed bytes.

Reuse bounded carrier and projection idioms from P090, not its inference DTOs.
Index derivation by JSON Pointer (for example `BTreeMap<JsonPointer, ...>`),
including structural and derived nodes needed to explain a declared selection.
Bound contributor count independently of pointer count: a map alone is not an
O(number-of-declarations) guarantee. Lazy materialization reduces startup work,
not mandatory retention or validation. Digest/ref/size and aggregate consistency
need negative fixtures; refusing excessive detail must preserve the decision.

DTOs crossing P080/HTTP or export/import are middleware contracts: use Schema Gate
with the appropriate `Ingress`/`Egress`/`Import`/`Export` checks at the actual
boundaries. Editable local configuration files may use a direct local JSON Schema
validator as allowed by DEV-GUIDELINES; document the local-only rationale. This is
not a requirement to turn every source file into a middleware DTO.
JSON Schema validates shape; pure core/domain ports enforce relational rules and
authority. Every conditional `if` carries the discriminating `required` fields.

New schemas carry `x-dia-workflow`, `x-dia-status` and `x-dia-basis` naming
`doc/project/40-proposals/091-file-backed-configuration-and-explainable-composition.md`.
Register plan/commit/apply request/response bindings as well as their plan/receipt
values; use the five-operation route matrix in Decision 12. Synchronize schema
mirrors, generated index and COVERAGE only when those artifacts actually exist.

### Reuse ports and transport without copying semantics

Keep transport-neutral request/result DTOs and pure source/derivation operations
outside daemon internals. Do not introduce FFI, PyO3, another long-running process
or a custom RPC protocol merely to let Python read configuration. Existing P080
channel and host dispatch already provide that seam. Register new operations
through P072 and Schema Gate; use the existing operator control family for writes
and lifecycle. Under the retained-on/off decision, existing
`/v1/middleware/settings` endpoints become compatibility adapters to those
operations, not a second write path.

When derivation is requested, capture contributors during composition/replay,
including equal and shadowed declarations. Startup may retain only Decision 5's
complete replay inputs. Differential fixtures cover both modes; the final merged
object alone is never provenance. Domain ports return their existing result plus
explainable references, not instructions for Python to repeat domain policy.

The Python facade belongs with shared middleware helpers, not under an Inquirium
provider adapter or UI-only dependency. Inject a snapshot reader/host-call function
so domain tests do not need a daemon. Verify response schema, selected scope/key,
`resolution/id`, receipt bindings and declared completeness before exposing values.
Bound request/response bytes, depth, deadlines and queues on both sides; the
inspected generic HTTP
`HostClient` uses an unbounded `response.read()`, so it is a transport starting
point, not proof of P091 resource safety. Bind caller identity from the admitted
session/token and host mapping, not a caller-supplied header or JSON field.

At bootstrap, project only the configuration needed by the admitted component;
keep snapshots out of directories read as editable config layers. Missing or
mismatched launch snapshots refuse startup in managed mode. After startup,
reads target named `resolution/id` values; apply additionally fences
`activation/generation`. Reading a newer resolution does not activate it. Pin an
offline one-shot Rust helper through the existing installation/launch contract;
use bounded
structured I/O without shell interpolation, and report missing binary or contract
mismatch. Never download a helper or fall back to a different resolver implicitly.

### Wrap existing middleware toggles and repoint callers

P091-007a integrates the shared contract with the existing implementation:

1. Reuse the domain checks in `node:daemon/src/middleware_settings.rs` and the
   application behavior of `apply_middleware_enabled_runtime` in
   `node:daemon/src/middleware_supervisor_host.rs`. Extract narrow helpers where
   the current operations combine validation, materialization, persistence and
   snapshot reads; do not copy their domain rules into the generic resolver.
2. Repoint the middleware-settings route handlers and their Node UI/CLI callers
   to the shared use case. The one-way call chain is client or compatibility
   endpoint -> P091 host wrapper -> retained domain/persistence/application
   primitives. The wrapper must not call a compatibility endpoint back into itself.
3. Route the selected source update through P091-006's commit contract, reusing
   compatible low-level persistence code without a second legacy-file write.
   Bind runtime application to the validated `resolution/id` through
   P091-007. Existing live start/stop stays available; do not replace it with an
   unconditional restart requirement. Separate explicit bootstrap materialization
   from reads, as required by P091-003.
4. Retain regression fixtures for both compatibility and new entry points:
   identical source/value resolution, one declaration commit per change, no
   duplicate lifecycle dispatch on retry, protected/unauthorized refusal, provider
   dependency closure and operator-stopped behavior. File edits, shadowed writes,
   live application, save-success/apply-failure and post-restart inspection must
   preserve the distinction between desired, active and observed states.

This is a bounded integration and call-site refactoring task, not a middleware
rewrite. P091-010 separately owns physical source migration and retirement of
obsolete inputs; wrapping alone does not establish migration completion.

### Read path and derivation retention

Separate `discover/read`, `resolve`, `plan`, `commit` and `apply` functions. Remove
seeding and toggle-file writes from the read path; keep explicit bootstrap and
materialization commands. Preserve evidence of defaults and later normalizations
before typed decoding or projection discards their origin.

Use immutable bounded replay inputs (Decision 5). Online active inspection binds
the component's acknowledged resolution, while offline resolution uses explicit
admission evidence or an unresolved constraint. Configuration acquisition must
detect changes during reads and return a consistent snapshot or conflict; even
one source changing cannot produce a mixed-revision answer. Pin the descriptor-set
artifacts as well as source content. Retain them before provision/acknowledgement,
without granting a historical export present-day authority. Expired/evicted evidence
is explicitly unavailable, never silently reconstructed from current inputs.

Keep legacy acquisition profiles explicit until migration: selected suffixes,
ignored files, root shape, missing-directory behavior, read/parse failures and
module/node ordering. New admitted P091 sources fail on malformed or unreadable
selected input. This is a visible compatibility change for Agora's skip behavior,
not something to "preserve" by reporting a partial configuration as fully valid.

### Write, activation and recovery boundaries

V1 commits one target file. Use Solution 028's append-only facts plus rebuildable
read projections; reuse `StorageWrite::append`, `StorageRead::read_stream` and
the temporal-log helpers as appropriate to the owning storage adapter.
`append_corpus_inference_evaluation` is a precedent for decision-before-transition,
not an existing atomic file/journal implementation.

The ordering contract under the shared writer lock is:

1. Revalidate plan, authority, source selection/membership and descriptor/constraint
   bindings. Persist a durable `intent` with transaction/plan ID, confined target,
   old byte digest or explicit absence, intended new byte digest, expected identities
   and a protected recovery payload/reference. No mutation before durable intent.
2. Prepare a unique target-directory temporary file, preserve required permissions,
   validate bytes, flush it and atomically replace the target. Apply platform
   directory/file durability primitives. The atomic rename protects target-file
   shape, not atomicity with the journal or non-cooperating editors.
3. Append a durable `outcome` bound to that intent and verified replacement.
   Return save success only after that outcome. If outcome persistence fails after
   replacement, return recovery-required with the known save uncertainty, never
   "unchanged" and never start application.
4. Apply is a separate authorized operation after a reconciled committed outcome.
   Re-evaluate time-dependent constraints with fresh host time at the application
   boundary, including deferred/recovered attempts, as required by Decision 6;
   expiry refuses without lifecycle effects. Append per-instance application and
   consumption facts. Rebuild active projections from those facts, not from the
   currently editable file.

Recovery scans bounded unresolved intents under the same coordination. If the
target equals the old binding (including expected absence), record not-committed;
if it equals the intended new binding, record a recovered committed source outcome,
then independently revalidate for any requested application. Equal old/new digests
permit a no-op outcome but do not prove that this process performed a replacement.
A third digest, unexpected absence, invalid bytes or unreadable target requires an
explicit conflict/recovery result; never overwrite it from an old intent. Digest
comparison proves content equality, not which writer produced it. It cannot
establish causality against arbitrary outside writers or restore their lost intent.

Retain idempotency keys and bounded recovery inputs; a retry cannot duplicate
declaration commits, application dispatch or external effects. An uncertain external
effect requires owner reconciliation, not a blind retry or an exactly-once claim.
Test interruptions
before/after intent, rename and outcome, plus disk-full, retention eviction,
permission failure and journal corruption. Garbage collection cannot discard an
unresolved intent or its required recovery evidence. No cross-file atomicity is
claimed by V1; multi-target plans expose separate commits and visible partial
completion rather than silently collapsing targets.

A restart-only setting is acceptable when its owner cannot reload safely.
Neither recovery nor restart may weaken current-use revocation, roll counters
back, rewrite historic operation evidence or label last-known consumption as
current liveness. New file bytes and new resolution identities do not create
permission to execute.

Reuse middleware supervisor start/stop and daemon control operations for application.
Inventory their actual capabilities before labeling a setting reloadable or
restart-only. V1 requires an explicit apply action (which may be explicitly combined
with save), not a new filesystem watcher that silently activates every file edit.

### P091-001: Inventory sources, writers and semantic ownership

Foundation guidance recorded on **2026-09-21** and implemented by
P091-001a/001b as an auditable map before changing loaders. Start from the dated
`node:docs/audits/CONFIGURATION-REUSE-AUDIT.md`, then verify its claims against
current symbols and tests; the audit is neither exhaustive nor current runtime
acceptance. Follow `node:DEV-GUIDELINES.md`: data and contracts first, narrow
mutation, validation at the owning boundary, explicit failures and scoped evidence.

#### Inventory record and discovery algorithm

Use one entry per semantic setting at an explicit scope, not one entry per JSON
file or UI widget. Separate reusable seam, writer, legacy-profile and verification
records and reference them by stable inventory-local IDs. Several settings can
share a loader without sharing a validator, application mode or retirement plan.
These are candidate inventory shapes, not P091-002 runtime DTOs or a new registry
of domain authority. Every setting entry must supply the following information,
directly or through checked references:

| Field | Required content |
| :--- | :--- |
| `id`, `classification`, `status` | Stable inventory ID; ordinary durable setting, invocation input, bootstrap input, secret locator, projection or non-setting with justification. Use the inventory status vocabulary below, not tracker `todo`. State the exact coverage claim. |
| `address` | Scope, semantic owner/subject or instance binding, JSON Pointer and contract revision. Keep the semantic address separate from each physical source pointer; array position, filename and display label are not owner identity. |
| `semantic_owner` | Existing component/contract that defines meaning, constraints and allowed transitions; link its code and manual. Distinguish this owner from acquisition, persistence and application owners. |
| `sources` | Ordered source bindings/classes, selectors, default origins and missing-source behavior; include invocation inputs and pinned domain constraints where applicable. Record locators and identity recipes, not secret values. |
| `writers` | Every production write/materialization path, caller and target, including manual edits, bootstrap, CLI, UI and domain projection. Record create/replace/append behavior, trigger, coordination/recovery and which source membership or content it can change. |
| `selection_precedence` | Named/versioned selection profile: filename filters, ignore rules, ordering, absent/invalid/root-shape behavior, overlay stages and domain derivation. Keep observed legacy behavior separate from the proposed admitted behavior. |
| `validator` | Actual parser/schema/typed guard and domain-policy ports, their order, refusal behavior and owner. Schema-backed protocol/middleware boundaries use the Node schema gate; local configuration validation does not become a substitute for that boundary. |
| `resolver` | Mechanical primitive plus domain normalization/constraint functions, with input/output bindings and code references. Mark impure orchestration and undeclared inputs; a merged `Value` is not provenance. |
| `application_mode` | Proven startup, reload, start/stop, next-invocation or other owner-defined behavior, affected instance/unit and acknowledgement boundary. Record requested, supported and observed behavior separately; unsupported/unknown is not silently reloadable. |
| `legacy_profile` | A named acquisition/interpretation profile with current compatibility differences and migration conditions, or an explicit justified not-applicable value. A profile names a gap; it does not grant P091 conformance. |
| `retirement_owner` | Component responsible for removing/repointing each legacy reader/writer, linked tracker task and equivalence/rollback gate. Keep this migration responsibility distinct from the retired-executor policy owner. |
| `evidence`, `verification` | Repository-relative path plus symbol, inspected revision/date, manual/discrepancies, executable command refs, expected fixtures/assertions, retained result and scope. Distinguish source inspection, legacy behavior, new contract proof and actual consumption. |

Do not infer that an omitted field means not applicable. An unknown has an owner,
reason and tracked completion condition; it blocks any claim that requires that
knowledge. Keep audit coverage and runtime-adoption claims distinct: recording an
existing test does not make a setting P091-compliant. Non-settings retain a reason
and owning contract, not an invented setting address.

Discover in two directions. First enumerate readers, merge calls, configuration
environment reads, CLI parsers and write/materialization functions within reviewed
source roots. Trace each reader upstream to inputs and downstream through typed
decoding, normalization and consumption. Then trace each UI/CLI/domain writer back
to its persisted target and forward to every affected reader/application unit.
Join these maps by explicit source/owner bindings; flag unclassified candidates,
unreferenced writers and contradictory manuals for review. Use deterministic
sorted records and ID-to-record indexes, with referential-integrity checks rather
than an inferred call graph as proof of coverage. Bound discovery inputs and
verification work; do not traverse runtime data directories or execute discovered
command text automatically.

#### Three daemon entry seams and a separate retirement-policy port

Record all three entries in `node:daemon/src/identity_store.rs` independently,
including callers and transitive effects, even when one delegates to another:

| Entry seam | Responsibility to inventory | Separation required by P091 |
| :--- | :--- | :--- |
| `load_merged_config_json` | Raw directory acquisition: sorted non-ignored regular files, missing/empty directory, parse/I/O errors, root shapes and per-source retirement validation before `deep_merge_json`. The current selector is not simply `*.json`. | Host owns acquisition; `json-utils` owns mechanical merge; daemon policy owns retirement refusal. Do not call the whole function a pure merger or silently narrow its accepted legacy file set. |
| `build_effective_runtime_config_json` | Factory-module discovery, initial node read, missing seed creation, node re-read, middleware-settings materialization/read, settings overlay, conditional factory inclusion, final composition and runtime-default projection. | Model the ordered stages and their inputs/outputs explicitly. Bootstrap/materialization is a write phase; default projection is a named derivation. Read-only resolve/explain cannot wrap this orchestration unchanged. |
| `load_layered_daemon_config_json` | Delegating public-to-crate loading boundary used by typed daemon configuration. It inherits the effective builder's writes and policy, despite its read-like name. | Keep a distinct call-site inventory and redirect callers deliberately; do not introduce a third resolver or treat delegation as independent purity evidence. |

Inventory `node:daemon/src/retired_middleware.rs::reject_in_config` as a separate
daemon-owned policy port. Its input is a selected parsed declaration plus source
binding; its output is acceptance or a typed, safely projected refusal. The
mechanical JSON algebra must know neither retired executor names nor daemon error
types. P091-003/004 extract/bind that policy without weakening it: validate every
selected source before ordinary folding, so a later overlay cannot hide a retired
root or nested executor reference. Keep `reject_in_package_manifest` at its separate
package-admission boundary. An empty retired root still refuses; unrelated product
HTTP configuration does not. Test both positive and refusal paths and the
"retired declaration shadowed by a later source" case. P091-001 records these
requirements; it does not perform the extraction or retire the safety guard.

#### Writers, bootstrap and invocation inputs

- Inventory `seed_missing_factory_module_fragments`,
  `materialize_middleware_last_settings`, `write_daemon_config_file` and their
  callers in `identity_store.rs`; also include explicit materialize commands and
  migration writers. Preserve `50-<config_key>.json` spelling and the actual
  `control/middleware-settings.json` target. Record `module_id`/`config_key`
  fallback separately from newly validated operator-target stems.
- Include `middleware_settings_snapshot` as a read-labelled path that can
  materialize, and `update_middleware_enabled` as a retained write path in
  `node:daemon/src/middleware_settings.rs`. Trace the supervisor handler and
  `apply_middleware_enabled_runtime` separately. Generated initial defaults and
  later explicit operator toggles need distinct migration evidence; an existing
  materialized `enabled` value alone does not establish operator intent.
- Classify CLI/env at the consuming seam, not by spelling alone. Trace daemon
  `DaemonCliOptions`, `DaemonConfig::apply_overrides` and `main.rs::resolve_config`,
  Node UI startup configuration, and supervisor/Python launch inputs. Record
  whether each value is a durable declaration, ephemeral override, bootstrap
  locator, explicit secret source or transport binding, including its precedence
  and lifetime. A CLI override must not be persisted merely because it wins.
- In particular, `--log-level` is an invocation override; Node UI's `password_env`
  is an explicit secret locator with its own exclusivity/authentication rules.
  `MiddlewareEnv.from_env` and host-provided directory/channel bindings are not
  automatically behavioral settings. Trace actual module/node projection before
  adding overlays; no duplicated node layer, silent host-denial fallback or
  expanded ambient host authority.
- Compare factory seeds, toggle storage, manual edits and planned 80/90 operator
  files as distinct writer/target bindings. Record concurrent creation as source
  membership change. P091-010 owns explicit first-slice migration; P091-010a owns
  remaining loader consolidation. Preview, protected backup, pinned effective-value
  equivalence and restoration evidence are required before retiring a writer.

#### Four first-slice inventory cases

Each case must instantiate the full record above; the following are concrete
starting bindings and required evidence, not pre-completed inventory entries.
Use named legacy profiles derived from the observed stages rather than one
universal "legacy merge" profile.

1. **`logging.level`.** Address `/logging/level` at node scope; daemon logging
   owns meaning through `DaemonLoggingConfig` and `DaemonLogLevel`. Map compiled
   defaults, selected node files and final `--log-level` override through
   `with_config_dir_overrides`, `apply_overrides`, `apply_cli_overrides` and
   `main.rs::resolve_config`.
   Writers are manual/config-materialization paths and, later, the shared
   operator target; the CLI is an ephemeral source, not a writer. Validator and
   resolver are typed level decoding plus ordered ordinary composition, not a
   tracing-library side effect. Trace startup `init_tracing` and control-path
   `reload_tracing` before claiming reload/application success. Name the legacy
   daemon effective/CLI profile and daemon-owned retirement work in P091-003/010.
   Retain source probes plus the Step 3 fixture: default/file/CLI precedence,
   invalid level, no read-time writes and saved-versus-consumed distinction.
   No existing source probe alone proves the new read-only contract.
2. **Middleware `enabled`.** Bind the module identity and its physical
   `/<config_key>/enabled` source pointer explicitly; daemon middleware settings
   and supervisor lifecycle own eligibility and application. Sources include
   factory/default/seed/node declarations and the legacy last-settings overlay;
   writers include bootstrap materialization, retained toggle API/UI callers and
   manual edits. Record `default_middleware_enabled`, persisted-settings decoding,
   protected-module/dependency guards and conditional factory inclusion as separate
   rules. Application can be eligible live start/stop, pending or restart-bound;
   an enabled JSON value is not a running-instance receipt. Name the legacy toggle
   materialization profile. Retirement belongs to those same daemon owners through
   P091-007a/010, preserving the on/off mechanism. Baseline tests below cover seed,
   overlay and refusal behavior; add no-write inspection, shadowing, save/apply
   separation and restart/consumption fixtures before claiming P091 adoption.
3. **JSON-e Flow, with Arca as a non-Flow control.** Create two owner-bound
   entries, not one generic workflow blob. For Flow, select an existing executor
   instance under `middleware_json_e_flow_services`, bind its exact identity and
   declaration pointer, and use `JsonEFlowExecutorConfig::validate` plus its schema
   gate. For Arca, bind a concrete `/arca/workflow` declaration/owned setting and
   the relevant definition/handler revision; retain
   `WorkflowDefinitionRecord`, `WorkflowKindHandlerRegistration` and
   `normalize_plan_from_trigger`. Inventory factory/node/module declarations,
   Python launch projection, manual/config writers and owner-mediated definition
   or template materialization. Classify per-run inputs/history separately; record
   non-file-backed durable controls as migration gaps. Selection, normalization,
   validation and next-run/restart behavior remain owner-specific; authoring must
   not trigger a run. Name separate Flow-instance and Arca legacy acquisition
   profiles, with middleware-runtime/daemon and Arca owners respectively retiring
   them through P091-009/010/010a. Existing Flow schema and Arca normalization
   checks are baseline evidence; P091-009a adds exact scope/source/revision,
   ambiguous-handler refusal and no Flow-schema coercion without claiming live
   Arca consumption. P091-001a includes enough pre-channel Python binding to
   freeze the shared DTO without inventing a universal plan language.
4. **An Inquirium resource limit under P085.** Use the existing
   `classify/labels-max` axis as a concrete candidate; the declaration pointer is
   `/inquirium/resource_profile/limits/classify~1labels-max`, with the profile,
   operation and class/context bound separately. `inquirium-core` owns limit
   algebra; daemon Inquirium/resource-envelope hosts own acquisition and current-use
   admission. Map distribution defaults, local operator profile, admitted signed
   envelopes, distributor safety ranges and task/session narrowing as distinct
   inputs. Ordinary config/manual writers do not become envelope issuers; signed
   sidecar/envelope and revocation writers retain their append-only/admission
   contracts. Reuse profile validation and
   `resolve_inquirium_resource_profile_sources_with_envelopes_and_safety_ranges`:
   axis-specific min/max, bounded signed widening, applicable-envelope intersection
   and final task narrowing are not last-writer-wins file order. Keep the existing
   digest encoding and pre-policy boundary-safety limits. Record legacy profile
   acquisition and the exact future-operation/application boundary, including
   `require_active_exact(..., &now)` and fresh expiry/revocation checks; historical
   resolution is not current authority. Retirement belongs to the Inquirium/daemon
   owners through P091-004/010, not removal of P085 policy. Baselines below cover
   narrowing/envelope semantics; add wrong-context, expired/revoked constraint,
   unchanged-bytes/changed-authority and no generic-merge bypass proofs.

#### Verification commands and foundation completion

Attach reviewed commands as structured `argv`, repository-relative `cwd`, bounded
timeout/output, expected tests/assertions and retained result references. The
following are concrete baseline commands to verify when populating the inventory;
listing them here does not assert they were rerun or that P091 exists. CWD is
`node` except the Arca row. A zero-test filtered run is not a pass. Source probes
establish locations only; record missing behavioral fixtures as pending work.

| Coverage | Command / evidence boundary |
| :--- | :--- |
| All three daemon seams and materialization | `rg -n -e 'fn load_merged_config_json' -e 'fn build_effective_runtime_config_json' -e 'fn load_layered_daemon_config_json' -e 'fn seed_missing_factory_module_fragments' -e 'fn materialize_middleware_last_settings' daemon/src/identity_store.rs` — inspect bodies/callers; presence alone proves no behavior. |
| Ordinary mechanical merge | `cargo test -p orbiplex-node-json-utils` — no source-selection, policy or consumption claim. |
| Retirement policy | `cargo test -p orbiplex-node-daemon --lib retired_middleware::tests` and `cargo test -p orbiplex-node-daemon --lib persisted_middleware_settings_reject_retired_executor_on_restart` — add the cross-source shadowing fixture if absent. |
| Logging acquisition/application | `rg -n -e log_level -e 'logging.level' -e resolve_config -e init_tracing -e reload_tracing daemon/src/config.rs daemon/src/main.rs daemon/src/lib.rs` — source probe; add the Step 3 behavioral test command after implementing that fixture. |
| Toggle bootstrap and persistence | `cargo test -p orbiplex-node-daemon --lib middleware_last_settings_` — test names mentioning restart do not prove live application. |
| Flow contract | `cargo test -p orbiplex-node-middleware-runtime --test runtime json_e_flow_story009_fixture_configs_validate` — owner-schema baseline, not a P091 operator run. |
| Arca non-Flow normalization | From `node/middleware-modules/arca`: `python3 -m unittest test_service.ModuleReportTests test_service.ArcaWorkflowPlanTests` — local owner/plan baseline, not cross-process consumption. |
| Inquirium profile and envelopes | `cargo test -p orbiplex-node-inquirium-core resource_profile::tests` and `cargo test -p orbiplex-node-daemon --lib inquirium_resource_envelopes::tests` — domain/core and host checks; bind each claimed invariant to actual test names. |

The implemented P091-001a delivers the inventory, checker, structural tests and
day-one CI hook specified below, with reviewed foundation entries for these cases, all three seams,
the policy port, writers, Agora/Node UI differences and minimum launch/workflow
bindings. Test the checker with a missing seam, dangling writer/profile ref,
unclassified override, renamed symbol, unsupported status, empty/zero-test evidence
and a hidden required migration gap. Run structural mode and `--verify-current`;
reserve `--promote` for completed required adoption, not inventory creation.
The implemented P091-001b extends the same map to remaining module-local and
record-backed controls.
P091-001 closes the audit when coverage, discrepancies and owned gaps are explicit;
it does not close those migration gaps or promote runtime status. Unknowns needed
to freeze ownership, inputs or cross-language bindings still block P091-002.

#### Implemented audit foundation — 2026-09-21

P091-001, P091-001a and P091-001b are complete at their deliberately bounded
inventory layer. The canonical artifacts are
`node:docs/configuration-inventory.v1.json`,
`node:tools/check-configuration-inventory.py`, its 18 negative-control tests and
the dated completion addendum in
`node:docs/audits/CONFIGURATION-REUSE-AUDIT.md`. Node documentation CI executes
the structural suite and `--verify-current`.

The inventory contains 120 deterministic entries, the three distinct daemon
seams, the separate retirement-policy port, ten writer/explicit-absence records
and all discovered daemon override fields, daemon CLI fields, workflow-record fields,
Node UI options, eight Python layered loaders and 35 static environment inputs in
the reviewed roots. Two projection/non-setting claims are `done`, nine
legacy-evidence claims are `partial` and 109 migration/adoption claims remain
`pending`. Accordingly, `--promote` still refuses: audit closure is not shared
runtime adoption. The executable baseline additionally retains the cross-source
retired-declaration shadowing regression required above.

This completion changes no runtime reader, writer, route, capability, ledger row
or MVP claim. P091-002 was the next dependency-ordered task at inventory closure;
its subsequent contract freeze is recorded below. P091-003/010/010a
own the recorded reader/writer migrations, and P091-015 still owns the separate
source-boundary checker and broad promotion gate.

### Conformance and drift checks

Maintain `node:docs/configuration-inventory.v1.json`, mapping each behavior to its
address, sources/writers, validator, resolver, application mode, manual, evidence
commands and retirement owner. Reuse the structural/status/verification idiom of
`check-inference-provenance-inventory.py` and the middleware listener inventory,
not their domain-specific field enums. P091-001a delivered the initial artifact
and `node:tools/check-configuration-inventory.py`; CI runs structural checks and
`--verify-current` in `node:.github/workflows/docs.yml` from the first day.
Only `done`/`partial` entries assert current executable evidence.
`planned`/`pending` remain visible gaps; an empty verification set is not
completion. Bound verification count (initial maximum 64), execute only
repository-reviewed commands, and use `--require ID` for scoped checks.
P091-015's `--promote` rejects unfinished required coverage.

Track non-settings and legacy exceptions explicitly. Add
`node:tools/check-config-source-boundaries.py` for configuration acquisition,
behavioral environment reads and duplicate configuration merging outside approved
seams. Use a reviewed source inventory/allow-list with ownership and narrow
exemptions for bootstrap, explicit secret sources, transport plumbing and tests.
Do not ban all `std::env`, `env::var` or JSON transformations. In particular,
Node UI's explicit `password_env` is not an undeclared setting fallback.
New durable env-only behavior and unregistered configuration loaders fail the gate.
Named legacy acquisition profiles may remain visibly incomplete during migration.

Test ordinary merge order with reference/golden cases; it is not generally
commutative or associative across type replacement. Property-test only laws valid
for the specific domain algebra, such as monotonic narrowing or intersection.
For all covered settings, test determinism for fixed inputs, equivalent CLI/GUI/file
changes, exact replay of acknowledged resolutions and no mutation by inspection.

Retain shared golden fixtures for Rust direct calls, the Python facade and each
supported transport/offline mode: nested maps, arrays, null versus missing,
scalar/object replacement, equal-valued layers, escaped JSON Pointers and mixed
subtree origins. Parsing fixtures include duplicate keys, non-finite numbers and
numeric representation limits; freeze a common admitted JSON profile rather than
inheriting Python's permissive `json.loads` behavior. Test invalid selected files,
source ordering, defaults isolation, source/descriptor/resolution/activation mismatches, unauthorized namespace,
bounded response refusal and absence of fallback after host denial/unavailability.
Under OQ-01 A, independent Python source resolution is not a second conformance
target. Tests cover the thin client, injected/exported snapshots and the installed
Rust offline helper; host refusal never activates a native legacy resolver.

Target-selection fixtures must cover both Workbench spellings (JSON key versus
module name), missing `module_id`, subcomponent inheritance, explicit domain
targets, reserved-name collision and refusal without fallback. An ordering fixture
must use the ordinary loader with `80-operator.json` and detailed `90-operator-*`
files, plus an explicit legacy `90-operator.json` migration case. Workflow fixtures
cover JSON-e Flow and Arca without translating one into the other's plan schema.

Security is a prerequisite to exposing new read/control routes, not a late UI
polish step. P091-005a owns these named executable fixtures:

| Fixture ID | Required refusal/disclosure proof |
| :--- | :--- |
| `config-security-path-escape` | Traversal, symlink escape and unsafe target bindings refuse without reading/writing an escaped source |
| `config-security-cross-module` | A scoped client cannot read or edit another module's settings |
| `config-security-losing-secret` | Secret-bearing losing/equal/rejected declarations remain protected in values, derivation and errors |
| `config-security-diff-secret` | Plans, predicted values, receipts and failed changes do not leak secrets |
| `config-security-digest-oracle` | Low-entropy hidden values cannot be tested through exposed digests, sizes or equality fingerprints |
| `config-security-scope-enumeration` | Describe/list cannot enumerate unauthorized owners, addresses or source existence |
| `config-security-deny-before-acquire` | Instrumented loaders prove zero acquisition, source fetch or secret-store calls on denied requests |
| `config-security-control-dispatch` | Generic module dispatch refuses plan/commit/apply; registry visibility and host attachment do not confer operator authority |

These are fixture requirements, not an invented existing `security-review`
command. Verify each supported transport and offline/export boundary as applicable;
a later adapter cannot inherit untested security coverage.

When implementation changes coverage, reconcile
`node:docs/implementation-ledger.toml`, regenerate
`node:docs/IMPLEMENTATION-LEDGER.md` through
`node:tools/generate-implementation-ledger.py`, and synchronize
`node:docs/MVP.md` for any affected hard-MVP scope. P091-002 (contract surface),
P091-014 (retained acceptance) and P091-015 (wide rollout) each include this
checkpoint. Docs-only planning does not promote runtime status.

### Four implementation steps after the foundation inventory

After the [P091-001 foundation inventory](#p091-001-inventory-sources-writers-and-semantic-ownership),
use the following engineering guidance recorded on **2026-09-21**. These four steps refine the
existing tracker under `node:DEV-GUIDELINES.md`, especially Data and Contracts,
Implementation Style, Host-Owned Runtime Primitives and Code Reviewing Guidelines.
The type names and record sketches below are implementation candidates; P091-002
still owns the exact wire contract and freeze gate. They do not register schemas,
enable routes or promote implementation status. Keep code-specific API documentation
and measured evidence beside their Node owners when implemented.

| Step | Tracker ownership | Reviewable result |
| :--- | :--- | :--- |
| 1. Freeze executable contracts | P091-002, after P091-001a | Versioned shapes, identity preimages, transition tables and shared positive/refusal fixtures |
| 2. Build resolution and domain ports | P091-003 and P091-004 | Pure deterministic composition plus owner-bound validation/derivation ports; both workstreams use Step 1's contracts |
| 3. Prove read-only `logging.level` | A bounded checkpoint within P091-003/004 and preparation for P091-005 | Direct describe/resolve/explain tests over one immutable resolution, without exposing a route |
| 4. Add change, application and exposure | P091-005/006/007, P091-005a, then P091-007a | Durable source outcomes, separately acknowledged consumption, security fixtures and retained toggle integration |

The completed P091-001b inventory remains an input alongside these steps. The
single-setting checkpoint is intentionally narrower than any claim of complete P091-003/004,
P091-005 or four-case runtime acceptance. Implementation dependencies remain those
in the tracker; Step 4 is an integration sequence, not one atomic milestone.

#### Step 1: Freeze data shapes, identity functions and transition tables

Begin with representative input/output fixtures from all four first-slice owners,
including the Arca non-Flow binding and Python pre-channel launch. Infer shared
structure from these cases while retaining domain validation in the owning port.
Use small immutable records and tagged alternatives for mutually exclusive cases:

| Candidate structure | Data and invariant |
| :--- | :--- |
| `SettingAddress` | Admitted scope kind, owner/subject binding, JSON Pointer and contract revision. A workflow binding retains its exact definition/handler or executor/instance identity; a label never selects an owner. |
| `SourceSlot` | Stable source ref/class, selector position and `Present(content-revision, retained-value-ref)` or `Absent(target-binding)`. An absent interactive target participates in membership fencing. |
| `SourceSetSnapshot` | Selection-profile revision, scope, owner-mapping revision and ordered source slots; an explicit digest identifies this immutable selection. |
| `DescriptorSetBinding` | Exact ref, digest and checked generation, with retained descriptor and owner-issued admission evidence. Admission availability is explicit and is not an empty descriptor list. |
| `ResolutionInputs` | Source snapshot, descriptor binding, pinned constraint/context evidence, resolver/domain-port revisions and normalization inputs, including historical validation time where semantically relevant. |
| `ResolutionResult` | Validated values or a typed refusal/unresolved result, with input binding and bounded diagnostics. Requested explanation detail is separate from the semantic result. |
| `DerivationEntry` | Output pointer, rule ref/revision, ordered contributor refs/roles and structural or domain dependency refs; completeness is explicit. |
| `ChangeIntent` | Exact source target, bounded declaration edits, expected identities, application-unit binding and requested apply policy. |
| `ApplicationBinding` | Component instance, resolution id, owner-local activation generation when allocated, consumption receipt and freshness. It is separate from a commit receipt. |

In Rust, distinguish source revision, descriptor digest/generation, resolution id
and activation generation with validated newtypes. Keep closed protocol states
as enums with exhaustive handling and explicit wire spellings; keep the repertoire
of domain owners and versioned rule implementations open through admitted ports.
Deserialize neutral DTOs at the responsible boundary, then construct validated
values. A valid DTO or a type named `Admitted` does not itself prove host authority.
Use `Result` for failure; distinguish missing, explicit JSON `null`, unavailable
context and denial rather than encoding all four as `None` or an empty map.
Serializable transition data remains necessary even if local typestate proves
some sequencing constraints.

Specify each identity as a named projection into canonical JSON followed by the
existing domain-separated digest helper. A proposed preimage decomposition is:

```text
source-set preimage = selection profile + scope + owner mapping + ordered slots
descriptor-set preimage = set identity + generation + admitted descriptor revisions
resolution preimage = source-set revision + descriptor-set binding
                    + constraint/context binding + resolver/domain-port revisions
                    + normalization inputs and semantic historical time
activation binding = component instance + durable owner sequence + resolution id
```

Freeze exact fields, domain tags and normalization rules as test vectors. Include
the evidence revisions that change admission; exclude presentation labels,
`resolved/at` bookkeeping and requested detail/projection from resolution identity.
Keep admitted-content revisions distinct from exact file-byte digests used for
commit/recovery: a whitespace-only edit may preserve content identity while
invalidating the file precondition. Encode absent targets explicitly rather than
hashing them as empty objects. Counters reject zero and any increment beyond
9007199254740991; that upper value is valid, but cannot be incremented. Never wrap,
saturate or reset counters on restart. Storage locators and arena indices stay
outside semantic preimages; retain content revisions and semantic source bindings
instead. Preserve existing domain encodings, such as Inquirium's effective-profile
digest, behind their own types instead of recoding them as P091 identities.

Freeze a common JSON admission profile before typed decoding: reject duplicate
object keys, non-finite numbers, unsupported numeric representations, malformed
pointers and invalid active-setting fields. Use a duplicate-detecting parser at
the bytes-to-value boundary; a later validator cannot recover overwritten keys.
Decode pointer escapes once into segments, retain their canonical encoding and
match ancestry by segment boundaries. Require object roots for admitted
configuration documents while preserving `json-utils`' generic value contract.
Version intentional extension objects explicitly; avoid a blanket unknown-field
policy that either hides misspellings or closes every domain's extension point.

Represent limits in a validated `ResolutionBudget` and separate host
acquisition/output/history budgets. The initial measurement candidates, qualified
on 2026-09-21 as finite first-slice contract defaults (not deployment capacity), are
64 selected sources, 1 MiB per source,
8 MiB total retained input including descriptors/context, depth 64, 65536 visited
JSON nodes, 262144 contributor links and 1 MiB response bytes. Preserve Decision
12's 16 KiB inline carrier ceiling. The measured four-case corpus and complete
axis table are retained in the
[Node freeze evidence](https://github.com/diapod/node/blob/master/docs/audits/P091-002-FREEZE-EVIDENCE.md).
V1 additionally freezes 4096 descriptors, 262144 dependency edges, 2048-byte
pointers, 65536-byte strings, 1048576 work steps, 1024 history records and 64 MiB
history bytes. Ordinary retention is an explicit 90-day engineering policy, not
a benchmark-derived lifetime. Protected unresolved/active evidence cannot be
evicted to admit new work. Replans are bounded to three per request, each with a
fresh whole-plan approval. Account before allocation, use checked
addition/multiplication, and specify which owner enforces each limit. Exceeding
one returns a bounded refusal; callers cannot disable structural ceilings.

Use an executable transition relation of the form
`(prior-state, event, verified-bindings) -> next-state + facts-to-record | refusal`.
Give commit/recovery and per-instance application separate relations. Cover every
Decision 6 state, duplicate events and mismatched receipts without adding a
generic boolean `success` that erases pending or unknown consumption. Freeze
phase-specific current-use time checks separately from historical replay.

**Verification checkpoint:** positive/negative schema fixtures plus relational
tests cover substituted identities, expiry, counter boundaries, conditional
required fields, all state/event pairs, disclosure and inline/ref consistency.
Run the same JSON vectors through Rust DTOs and the thin Python snapshot decoder;
Python tests check binding and refusal propagation, not a second merge algorithm.
Register all five operations with Decision 12's flags and complete the final
P091-002 freeze gate, including schema mirrors, registry projections and the
contract-only ledger entry. Routes remain disabled until P091-005a.

#### Step 2: Implement the pure fold and owner-bound derivation ports

Keep three explicit transformations:

```text
authorized host acquisition -> immutable ResolutionInputs
resolve(ResolutionInputs, domain ports, detail) -> ResolutionResult
project(ResolutionResult, admitted selection, disclosure policy) -> read DTO
```

The host supplies snapshots and authority evidence. The resolver borrows values
and builds a new result; mutation is confined to its local accumulator. Store
sources in an ordered vector, descriptors in an address-indexed map and retained
values once per source. A deterministic `BTreeMap` is a reasonable initial index
for addresses and JSON Pointers; it does not replace JCS serialization or define
source precedence. Share immutable inputs across consumers only when ownership
requires it; avoid an `Arc<Mutex<...>>` around an entire mutable configuration.

For ordinary JSON composition, use a **left fold in admitted source order**.
Visit object keys deterministically, recursively combine object/object pairs and
replace the slot for other pairs. Arrays remain whole replacement values;
omission inherits and `null` retains the descriptor's meaning. Keep the mechanical
walk in `json-utils`: if instrumentation is needed, add a narrow observer for
structural events with the existing public functions delegating through a no-op
observer. Configuration interprets these events; the utility receives no source
identity, policy, filesystem or activation types. A depth guard or explicit stack
must bound the walk before descending, including inserted/replaced subtrees.

Do not parallel-reduce or regroup ordinary layers. For example, composing
`{"a":{"x":1}}`, then `{"a":0}`, then `{"a":{}}` yields `{"a":{}}`;
merging the last two first can preserve `x` incorrectly. Differential fixtures
against the existing primitive pin this behavior. `values-only` and
`with-derivation` run the same validation and value algorithm; the optional
observer changes evidence materialization only.

For explanation, retain a bounded arena/vector of structural contributions and
index entries by output pointer. Store source indices/refs and input pointers
instead of copying entire JSON subtrees into every contributor. Record replacement
at an ancestor, then resolve affected descendants through that ancestor edge;
do not report displaced child declarations as current winners. Empty objects,
arrays, equal declarations, defaults and derived nodes need explicit coverage.
Contributor roles describe the selected result: an overwritten declaration is
shadowed; equality remains visible; rejection records the owner's reason and
cannot silently remove a constraint. Multi-source narrowing may have several
decisive inputs. Compact structural edges are acceptable only if queries expand
them completely within bounds or report unavailable detail.

Budget actual traversal, value-copy and contributor work. With `V` visited nodes,
`E` retained contribution/dependency links and `P` indexed pointers, index work is
approximately `O((V + E) log P)` plus parsing, copying and domain validation; it
is not automatically linear in the number of declared leaves. Count subtree
replacement/replay expansion too. Measure this simple baseline before introducing
tries, persistent trees or interning.

Let a host-admitted registry map an exact rule/validator ref and revision to a
small domain port. A candidate port takes ordered scoped declarations, pinned
constraints/context and a budget, and returns the existing domain result plus
bounded derivation/dependency refs or a typed refusal. The port is deterministic
and performs no I/O; host adapters obtain signatures, revocation views and fresh
time before calling it. Use a trait object for heterogeneous runtime-selected
ports when needed and ordinary functions for local fixed algorithms. Never
dispatch by an incidental component name or execute code supplied in JSON.

Reuse Inquirium's resource-profile functions, including their per-axis min/max,
envelope and task narrowing behavior. The adapter preserves the existing output
and digest and enriches evidence at the owning derivation seam; generic P091 code
does not recompute policy from a final value. Keep retirement checks, toggle
eligibility and signed-sidecar validation with their owners. Missing, ambiguous,
withdrawn or unsupported port bindings refuse before producing validated values.
An offline export supplies exact admitted bindings or explicit unresolved context.

When domain-derived settings depend on other settings, use declared read/write
sets and a bounded directed graph. Topologically order it with Kahn's algorithm
and a stable ready-set order; reject cycles, missing inputs and ambiguous output
ownership before evaluation. This graph orders configuration derivations only.
Store reverse edges for later impact analysis. If a domain cannot expose a safe
dependency closure, bind and recompute its entire declared application unit; never
guess dependencies from the shape of its returned JSON.

Retain input artifacts and resolver/port versions for lazy explanation. Replaying
an old resolution uses those inputs, not the current registry; an unavailable
historic implementation or retained input yields `resolution-unavailable`.
Cache derived indexes in memory by resolution and detail contract. If caching
projected output, also bind caller disclosure context and recheck access on every
read. Optional detail-budget exhaustion preserves the semantic resolution/refusal
and reports incomplete/unavailable detail; it cannot turn a denied value into an
admitted one or make a truncated explanation appear complete.

**Verification checkpoint:** determinism, immutable inputs, parity of both detail
modes, scalar/object/array replacement, equal layers, escaped pointers and lazy
historical replay. Use property tests for applicable laws such as P085 narrowing,
with explicit non-associative counterexamples for ordinary merging. Domain tests
cover descriptor withdrawal without a source change, offline missing authority,
Arca/Flow owner mismatch, graph cycles and budget refusal. Dependency guards
enumerate current workspace consumers and forbid host/UI/provider dependencies
from `configuration-core`; no helper extraction may retire a domain refusal.

#### Step 3: Exercise `logging.level` through a read-only local seam

Use `logging.level` as the first concrete setting, addressed by `/logging/level`
in an admitted node scope. Bind its descriptor to the daemon's `DaemonLogLevel`
vocabulary (`trace`, `debug`, `info`, `warn`, `error`), existing default source and
validation semantics. Reuse the owner and safe-target lookup from Decision 3;
the fixture may bind `80-operator.json` explicitly without inventing a component
stem for the daemon. A proposed local test input is:

```json
{
  "selection": {"scope": "node", "pointer": "/logging/level"},
  "layers": [
    {"ref": "compiled-default", "value": {"logging": {"level": "info"}}},
    {"ref": "10-base.json", "value": {"logging": {"level": "warn"}}},
    {"ref": "80-operator.json", "value": {"logging": {"level": "debug"}}},
    {"ref": "invocation:log-level", "value": {"logging": {"level": "trace"}}}
  ]
}
```

This is a fixture recipe, not a complete wire DTO: its builder must supply the
source classes/revisions, descriptor/context bindings and budgets from Steps 1/2.
The expected resolved value is `trace`; without the explicit invocation source it
is `debug`. Removing only the operator declaration in a new in-memory candidate
restores `warn` when no invocation override exists. A same-valued operator
declaration remains explicit. Offline acquisition without an invocation snapshot
must not claim to reproduce a running process's `--log-level` override.

Exercise `describe`, `resolve`, `read` and `explain` as direct library/host-adapter
calls in tests. First inject immutable inputs, then add a confined temporary-file
acquisition test with explicit caller admission. Separate the raw reader from
`build_effective_runtime_config_json` and its seed/materialization behavior;
retain `retired_middleware::reject_in_config` at the appropriate owner validation
boundary. Do not call an existing mutating loader merely because its return type
is JSON. Keep legacy selection/error profiles named during extraction.

The acquisition algorithm admits scope first, enumerates a bounded selected set,
opens confined source handles, reads bounded bytes and builds the pinned snapshot.
Cooperating source writers use shared coordination. Detect changes in membership
and content while acquiring, and return a coherent snapshot or `source-conflict`
after a finite retry budget. Metadata/mtime checks alone are insufficient; even
repeated digest passes do not provide atomic snapshots against arbitrary
non-cooperating editors. Keep that limitation explicit and never re-read a source
inside an individual getter. Look up `resolution/id` once, then query its immutable
handle; different file bytes produce a newly acquired candidate, never a changed
answer under the old identity.

**Verification checkpoint:** assert the fixture values and contributor roles,
including a `/logging` subtree; preserve the old explanation after changing its
source or current descriptor. Unknown level, duplicate key, wrong scope, changed
source set and exceeded budget return exact refusals. Instrument reads and
effects: denied scope performs zero acquisitions; inspection performs zero
writes, directory creation, secret/provider calls, tracing reloads and process
starts/stops. Compare temporary-file membership/content/permissions before and
after to complement the effect counters. Existing daemon behavior remains the
value oracle on explicitly prepared legacy fixtures, not a callable dependency
of the new read path.

The descriptor may advertise an owner-supported apply mode after inventory
verification, but these tests never invoke it. The daemon's tracing reload path
is the later application seam; a resolved JSON value is not evidence that its
subscriber accepted the new level. This step has no active-consumption claim and
does not expose CLI, HTTP or P080 operations before the security gate.

#### Step 4: Compose planning, durable commit, application and exposure

Implement read adapters and the write/application host use cases behind disabled
routes, retaining the Step 2 pure resolver as their common value oracle. Start
with one-file transactions and full selected-input fencing. Narrowing the fence
is an optimization requiring a proven dependency closure and compatible scoped
application semantics.

Represent declaration edits as a bounded ordered sequence of
`Set(pointer, JSON-value)` or `Reset(pointer)` against one admitted target. These
are candidate edit operations, not JSON Merge Patch: `Set(..., null)` must not
mean deletion. Reject duplicate or ancestor-overlapping edits in one V1 plan
rather than inventing ambiguous patch order. The owner defines allowed targets
and paths; use whole-array replacement unless it explicitly supports narrower
edits. Reset removes only that declaration and preserves unrelated values plus
the empty root `{}`. It does not remove the file or manufacture a default.

A concrete planner copies the target declaration once, applies edits, constructs
a candidate source snapshot and runs the same resolver/domain ports. Compute
impacted addresses from edited paths, ancestor replacements and the reverse
dependency graph, conservatively widening to the full application unit when
needed. Compare base/candidate resolved values and separately record declaration
changes and effective-value impact. Derive `shadowed` from contributions, not
just equal output: an explicit equal declaration and a shadowed declaration can
both leave the value unchanged for different reasons. A plan binds its target,
ordered edits, old/new byte digests, source membership, descriptor/constraint
identities, base/candidate resolution, predictions, expiry and application unit.
Authorization is checked independently against that exact plan at commit time.

Use Decision 8's conflict family and three reason codes. Compare pinned/current
membership, order, source content and domain dependencies; classify a change as
unrelated only with positive host evidence. Even an unrelated content change
refuses the stale plan. A bounded replan returns a new id, fresh authority checks
and new predictions; no approval transfers implicitly. Exact-byte fencing also
catches formatting edits without treating them as changed semantic values. Use a
specified deterministic source serializer to prepare the candidate bytes during
planning, preserve unrelated declarations and revalidate the exact bytes before
replacement. Hash those bytes separately from canonical semantic preimages.

For durable commit, reuse Solution 028's append-only facts and rebuildable
projections. A candidate `CommitIntent` carries transaction/idempotency key,
plan binding, confined target, explicit old absence or old byte digest, intended
new byte digest and a protected recovery payload ref. A separate `CommitOutcome`
records the verified source result. An indexed pending-intent projection allows
bounded recovery pages; it is rebuildable from those facts.

Under shared host-writer coordination, revalidate current bindings/authority,
append durable intent, prepare and flush a unique sibling temporary file,
atomically replace the target and persist the durable verified outcome. Include
bootstrap/package writers in the same protocol. Keep storage transactions short;
do not hold them across provider/lifecycle work. A target replacement can be
visible before the outcome is durable, so failure then means `recovery-required`
and no application. Do not claim filesystem/journal atomicity or hide uncertainty
behind an automatic restore.

Implement recovery as a pure classifier over a bounded observation, followed by
explicit host actions:

| Observed target versus retained intent | Recovery decision |
| :--- | :--- |
| Old bytes or explicitly expected old absence | Record not-committed; no apply |
| Intended new bytes, distinct from old | Record recovered committed outcome; any apply needs fresh authorization |
| Observed bytes match both identical old and new bindings | Record no-op content outcome; do not claim which process wrote it |
| Third version, unexpected absence, unreadable or invalid bytes | Record conflict/recovery-required; preserve the observed target |

After validating the observed target, check whether it matches both old and new
before choosing either exclusive case. Equal planned digests alone do not classify
a third version or unreadable target as a no-op. Retention
must protect unresolved intents and their recovery payloads, active/pending
resolution evidence and acknowledged bindings needed by the supported history
contract. If protected evidence fills the budget, refuse new admission instead
of evicting recovery data. Temporary-file cleanup is scoped to owned transactions.

Application consumes either a reconciled commit outcome or an explicit durable
observed-source admission for manual file edits. Use a pure decision table over
the prior per-instance application state, requested resolution, fresh domain
admission and consumption events. Serialize concurrent apply admission with
owner-local expected-generation checks and durable allocation. Persist attempts
and generation allocation before lifecycle dispatch; record `active` only after
an exact bound consumption
acknowledgement. Keep the previous acknowledgement when the attempted new apply
fails. A delayed acknowledgement for a superseded instance/generation cannot
advance the current projection. Reconstruct durable sequence allocation on
restart; an uncertain dispatched effect requires owner reconciliation before
retry, not a fresh generation and blind repeat.

Classify each concrete effect using DEV-GUIDELINES' recovery classes and record
its owner, key, deadline and reconciliation/disposal policy. File replacement
uses the journal protocol above; stopping a process cannot undo work it already
published. Reuse the existing supervisor dependency graph for provider-first
startup, dependent-first drain, readiness and `operator_stopped` behavior. Recheck
expiry/revocation at queued dispatch, retry and recovery; a saved or provisioned
resolution never renews authority. Long application operations use the existing
[Bounded Deferred Operations](../60-solutions/029-bounded-deferred-operations/029-bounded-deferred-operations.md)
contract, with bounded reconciliation through the
[Replay Scheduler](../60-solutions/020-scheduler/020-scheduler.md).
Link operation and application ids explicitly; do not add a private polling loop.

P091-005 adapters share the same scoped request/result bindings and thin Python
facade, including exported/injected and supervisor-provisioned snapshots. Reuse
P080 dispatch and existing operator-control routes with Schema Gate at actual
ingress/egress/import/export boundaries. Retained Rust HTTP clients use the
host-owned HTTP runtime and bounded bodies prescribed by DEV-GUIDELINES; Python
uses bounded reads and validates the requested scope, resolution and completeness.
The one-shot offline helper remains installed/pinned and uses bounded structured
I/O. No adapter adds a resolver fallback after denial or outage.

**Exposure and verification checkpoint:** P091-005a must pass all eight named
`config-security-*` fixtures on the relevant adapters before enabling any new
route or repointing UI/compatibility callers. P091-007's consumption/recovery
evidence is also required before P091-007a integrates middleware on/off. Repoint
compatibility handlers to the shared use case, with one source commit and one
authorized lifecycle dispatch; retain eligibility and dependency checks behind
it. Physical legacy-file migration remains P091-010.

Retain tests for each crash boundary around intent/replace/outcome, file and
journal failure, third-version recovery, shared-file conflicts, stale/revoked
plans, expiry after successful save, lost/duplicate acknowledgements and restart
fencing. Test shadowed `enabled` edits against the actual resolved value, saved
but not applied outcomes, repeated compatibility calls and provider loss. Assert
effect counts as well as receipts; an idempotency key alone proves no effect
guarantee. Update the exact contract/runtime ledger scope and generated view at
each completed milestone; P091-014/015 still own the four-case and broad coverage
claims respectively.

## Trade-offs

- **Benefit:** one discoverable control model reduces memorized locations and
  makes GUI changes reproducible without making GUI mandatory.
- **Benefit:** per-key derivations explain layered maps, constraints and shadowing
  without forcing operators to manually reconstruct merge order.
- **Cost:** retaining source identity and application history adds bounded metadata
  and requires explicit reload/recovery contracts.
- **Cost:** manual editing and concurrent UI writes require cooperation and conflict
  handling; an ordinary filesystem is not a distributed transactional database.
- **Deliberate limit:** uniform operations do not make every limit overridable or
  eliminate signed approvals, secrets stores and domain state machines.
- **Migration risk:** blindly flattening defaults or deleting legacy toggles can
  change behavior. Preserve current intent before improving inheritance ergonomics.

### Alternatives considered

1. **One giant file:** easy to locate, but obscures ownership and increases write
   conflicts; keep a common address space across bounded sources instead.
2. **GUI database plus periodic export:** leaves files as a secondary mirror and
   violates the promise of first-class text editing for ordinary settings.
3. **Universal deep merge:** simple mechanically, but unsafe for permissions,
   append-only approvals and P085 limit algebra.
4. **More manuals only:** useful immediately, but cannot explain exact active
   sources, detect stale resolution bindings or enforce shared write semantics.
5. **New configuration DSL first:** defers operator value and adds another model
   to learn; keep JSON and typed data contracts for the initial implementation.

## Failure Modes and Mitigations

| Failure | Required behavior/evidence |
| :--- | :--- |
| GUI stores a preference outside the declared file sources | Inventory gate rejects coverage; UI names the source it actually changes |
| A read seeds or rewrites files | Snapshot-before/after test proves zero filesystem mutations, producer starts and implicit source-fetch network calls |
| Removing an override writes today's default instead | Inheritance test changes the lower source and observes the inherited update |
| A file edit is silently shadowed | An `80-operator.json` / `90-operator-arca.json` fixture predicts unchanged effective values plus `shadowed`; explicit commit reports no resolved-value change, not activation |
| A map is attributed to one file despite mixed leaves | Per-leaf derivation fixture with at least three source classes |
| Workflow specificity widens host authority | Domain refusal test; scope order does not replace admission |
| Stale GUI or a host seed write invalidates a plan | Relevant source membership/order/content and descriptor/constraint preconditions conflict; all cooperating host writers serialize; new shadowing file and ancestor replacement fixtures |
| An unrelated shared-file edit invalidates another owner's plan | Host-proven `unrelated-source-content-changed` permits bounded replan, never stale commit or carried-over approval; affected/ancestor/unclassified changes and redaction have separate fixtures |
| Save succeeds but activation fails or only partly completes | Separate durable save outcome and per-instance application state; preserve prior acknowledgement, do not claim whole-node activation |
| A legacy on/off endpoint bypasses P091 or the wrapper writes/applies twice | Compatibility-path fixtures prove the same source resolution and commit path, bounded retry without duplicate dispatch, and retained domain/lifecycle guards |
| Restart fabricates history from current files | Replay pinned source, descriptor, constraint and normalization inputs for the retained `resolution/id`, or report unavailable history |
| Secret leaks through a losing value, diff or digest | Redaction fixtures cover successful and refused queries and exports |
| A key query reads an arbitrary file or another participant's scope | Read authorization and source-confinement fixtures refuse before source acquisition |
| Migration changes default inheritance or drops an old source | Dry-run equivalence report and explicit operator resolution before commit |
| Unknown module/schema/merge rule becomes active | Typed unsupported/unvalidated result; no implicit execution or authority |
| Python recomputes settings after host refusal or reads mutable files after launch | No managed ambient fallback; startup and later reads bind exact scoped `resolution/id` and consumption evidence |
| Two loaders disagree on selected files or invalid JSON | Differential fixtures and explicit legacy profiles; migration reports changed admission instead of claiming parity |
| A config client becomes a route to host control or all node settings | Read/write grants remain separate; cross-module and forged-identity requests refuse before disclosure or effects |
| A module cannot start until the channel it initializes is ready | Supervisor supplies a bounded launch snapshot; startup test requires no configuration RPC |
| A display label, component path or duplicate stem selects a file | Resolve admitted owner bindings; reject ambiguous/reserved/unsafe targets, never auto-sanitize or redirect failed writes |
| Common defaults overwrite detailed settings due to naming | Use existing sort order with `80-operator.json` before `90-operator-<component-name>.json`; legacy `90-operator.json` requires explicit migration |
| Workflow scope only works for JSON-e Flow | Arca non-Flow fixture uses the same binding contract with its own schema/normalization; unknown kinds and wrong definition/run bindings refuse |
| Descriptor withdrawn but its `50-*.json` remains | `source-set/revision` stays equal, descriptor-set changes; `descriptor-invalidated` blocks new admission, while the old resolution remains historically explainable |
| Snapshot delivered but never consumed | `provisioned` remains distinct from acknowledgement, component outage and `unknown` |
| Authority expires between plan, commit and apply, including queued/recovered apply | `config-time-expiry-between-phases` preserves the historical verdict and save but refuses current apply as `constraint-conflict` / `constraint-expired`, reports `application-rejected`, and records no lifecycle effect or new consumption acknowledgement |
| Crash leaves intent without outcome | Old/new/third/absent/unreadable/no-op fixtures reconcile or refuse; no automatic overwrite, successful receipt or application before a durable outcome |
| Offline package files are mistaken for approval | No owner-issued pinned descriptor/admission export means unresolved validation; historical exports grant no current authority |
| Lazy explanation uses today's descriptor set | Values-only and detailed modes replay identical retained inputs, even after withdrawal/file edits; evicted evidence is explicitly unavailable |
| Reset leaves an empty shared file | Retain `{}` with unchanged unrelated declarations/permissions; no value contributor, no implicit deletion |
| Backup restore passes on byte equality but behavior differs | Compare pre-migration effective values under pinned baseline inputs; independently validate current authority and report incompatible descriptors |
| Excessive derivation silently omits a denying constraint | Bound exceeded requires admitted aggregate or refusal; summary cannot become more permissive |
| Registered operator route becomes module-dispatchable | All five operations are discoverable within scope; only describe/explain permit module dispatch, with independent read admission |

## Planned Capability Guidance Overlays

[P072 local guidance](072-capability-registry.md#planned-local-capability-guidance-and-controller-discovery)
defines optional model-facing documentation, not a configuration-based authority
source. Operator overlays are a follow-up, not a dependency of the first local
list/describe/controller slice.

### Implementation Recommendations

Declare only guidance fields as editable settings and reuse P091's descriptors,
ordered resolver, source provenance and explain/plan/commit boundaries. Bind the
effective guidance digest to the resolved content and exact capability contract.
Provider defaults and optional seeds are not operator approval. No local deep
merge, separate prompt loader or mandatory history store is introduced.

An overlay may specialize description, usage advice or examples. It cannot
replace capability identity, request/response schemas, effect classes, provider
admission, grants or fixed host instructions. Reject disallowed fields and stale
contract bindings explicitly. Source provenance remains host-derived; do not
export private source paths to models. P064 alone owns prompt assembly.

| ID | Work | Status | Depends on / completion gate |
| --- | --- | --- | --- |
| P091-GUIDE-001 | Expose guidance-only overlays through existing configuration contracts. | done (local C/H) | The bounded local source, Schema Gate, P091 preview/commit/recovery, exact provider-contract check and catalog projection pass focused owner and supervised daemon tests. Provenance and digest revisions change on commit, while an inert preview does not. Forbidden fields and stale pins refuse. Evidence: `node:docs/audits/REVIEW-CAPABILITY-GUIDANCE-OVERLAY-2026-10-23.md`. No concrete-model or signed-package qualification is inferred. |

The implemented source is `capability-guidance-overlays.local.v1` at the
host-confined `control/capability-guidance-overlays.json` path. It contains at
most 16 entries and 64 KiB; each entry is at most 4 KiB, with at most 2 KiB
of combined description and usage text. Its key is the canonical digest of
capability id, provider id, local request-contract ref and exact schema digest.
An operator can preview one set or reset through `config-change.plan.request.v1`,
commit an unexpired plan through `config-change.commit.request.v1`, and inspect
the current value through an operator-only explain response. Preview is inert;
commit rechecks the provider report, source bytes and resolved plan under the
shared P091 writer. An explicit, targetless local recovery request classifies
only this source's retained intent without supplying bytes or starting a
provider. The current file bytes must match the completed owner fact (or the
expected prior bytes after a not-committed attempt). A manual edit or unowned
file is refused as operator provenance; restoring the exact approved bytes is
required before another preview. A pending intent needs explicit recovery.
An old schema pin or an uninstalled provider does not make the whole document
uneditable: the operator can reset that exact stored entry through the normal
preview/commit path without treating its former pin as current authority.
An older committed `plan/ref` returns its retained receipt without replaying
the write or claiming that its bytes are current.

An unavailable operator source does not disable capability discovery. The host
omits optional guidance if source ownership, recovery or byte integrity fails,
and omits only an affected binding when its contract or resolution fails. It
retains a bounded refusal code and reason in the operator log; the exact
operator inspection route returns a refusal for a stale selected binding.
Provider default failures are likewise diagnostic, never catalog admission.

Provider defaults remain module declarations; the operator source is a distinct
`operator-component` contribution in the ordered resolver. The host validates
the exact binding, schema and examples but does not judge the semantic intent
of notes. The effective guidance and its digest enter only an already visible
local catalog operation; source paths remain operator-only. Changes to
documentation do not alter grants, effect metadata, provider readiness or
prompt policy. The operator source is neither package provenance nor approval
of a provider's original notes.

## Implementation Tracker

Operation-result lookup amendment — adopted 2026-10-19: for the first two
settings, historical read-by-reference is a separate GET, not a replay of the
approved mutation. Current operator authority gates every read. An opaque
reference never renews an old UI review or grants authority. The owner reads
one bounded snapshot of the existing intent/outcome journal, independently of
current target bytes, writer ownership and application; later writes do not
erase earlier recorded results. UI full pages/panel and CLI remain thin clients.
Retained committed, pending, terminal and unknown states are distinct from owner
unavailability and from current application/readiness. Neither unknown nor a
terminal conflict proves non-execution or authorizes resubmission. Intent-record
time is not completion time. No lookup performs recovery or writes a projection.

The shared journal retains 1,024 events / 64 MiB, including source observations,
and refuses new writes at capacity without automatic eviction. Five-minute
volatile review expiry does not expire committed history. A distinct fresh
approval of an already admitted unchanged state records its own intent/outcome
pair with exact fresh pin checks, without a second file publication/application;
this costs two events in that same bounded journal. Equal bytes alone do not
exclude application when explicitly adopting a withheld value. Exact
same-approval replay is unchanged. This is
write-path correlation bookkeeping, never an effect of a result read.

History-pressure amendment — adopted 2026-10-19: bookkeeping capacity must not
gate the safe direction. S020 reserves and attempts an admitted disable before
persisting its observation. Failed persistence is visible as
`observation-unpersisted`; subsequent ticks retry the fact, not an uncertain
lifecycle effect. The running owner retains that observation as its admission
baseline, so a later enabling edit cannot inherit consent from the older durable
true. New automatic enabling application waits for a persisted observation.
This exception is a safe lifecycle restriction, not a successful file commit or
a claim of durable audit. A process restart cannot reconstruct an unpersisted
intermediate edit that the external editor has already erased.

Of the shared 1,024-event / 64-MiB value budget, 64 events / 1 MiB are reserved
for owner-classified disabling writes and observations; previously promised
outcomes retain their reservation. Ordinary writers, including safe binding
metadata, cannot spend this reserve. Inspection exposes capacity and a warning
before exhaustion. A finite reserve is not an unlimited-write guarantee.

The operator explicitly previews/approves private text export → durable
checkpoint → pruning. A `false` preview at pressure may include this operation;
the visible approval binds its summary and the private exact history revision.
Unattended direct approval cannot silently add archival. A separate authorized
maintenance operation is also available; no periodic eviction is introduced.
Export and sync precede the checkpoint/prune transaction, with a second exact
revision check; export I/O is outside the SQLite write transaction. Active heads,
pending intents and their recovery inputs, latest source observations and the
restricted owner's safe current metadata remain live. The restricted integrity
journal is not exported. Interrupted attempts can leave an additional immutable
export, never deletion without an export. Unarchivable active data, unavailable
storage or a corrupt active head can still refuse maintenance; explicit Stop or
an admitted external false remains the safe direction, not permission to delete
the journal. This is domain-approved bounded retention, not completion of the
general 90-day retention/profile or multi-target P091 campaign.

Malformed retained intent history deliberately refuses the whole selected-target
lookup, rather than pretending the row was absent. Explicit archival preserves
old unadmitted raw rows in the private export/quarantine; corrupt active evidence
still refuses. Older pruned references are unknown in the live journal, not
proof of non-execution; the text export preserves their evidence. Export files
are private operator-maintained data, with no automatic deletion/import.

The owner also provides a single-snapshot read of at most ten recent retained
results **per setting**, newest transaction first. It needs current authority but
no remembered reference, plan, old UI token, writer lock, recovery or application.
Filtering the setting precedes the limit. The live 1,024-event bound is unchanged;
a new reference index is not required for this bounded scan and remains a
separate measured scaling decision if the live bound is increased.

Presentation availability review — adopted 2026-10-19: source refusal must not
remove the diagnostic UI. Startup may select conservative `full-page`, including
explicit CLI full-page, while retaining `presentation-source-refused` and no
resolved value/admitted declarations. This is an owner-defined degraded
presentation, not successful substitution of an earlier layer. Explicit `panel`
requires admitted resolution. Source repair does not retroactively admit the
fallback launch: restart only UI. Current valid sources offer `edit-source`;
current refusal offers `repair-source`. Existing bind/authentication, selection,
redaction, writer and service-lifecycle boundaries are unchanged.

| Next bounded follow-up | Status | Owner / completion gate |
| --- | --- | --- |
| Read-only operation-result lookup by exact approval reference | done; first-pair scope only | No-JS full-page/browser-panel profiles pass 14 each; actual application WebView profile passes 13, exit 0. Each uses exactly four approved POSTs with two completed-response losses; repeated GET/CLI reads, UI restart, later history and unknown/unsubmitted refs preserve authoritative facts. Current operator access is required. Browser covers concurrent tabs; native later writes are sequential. Forced review expiry is owner-unit evidence, not elapsed runtime qualification. Shared retention is 1,024 events / 64 MiB, no automatic eviction; no repeated mutation, recovery or renewed consent. |
| Historical Logging preview and older unclassified scheduler 409s | attribution unavailable from retained evidence | Controlled current mechanisms are reproduced/fixed; missing historical response/trace/reason is not reconstructed or marked explained. |
| History pressure, recent results and controlled preview diagnosis | done in the first-pair feature scope; campaign not clean | External false before persistence, visible explicit archive, recent per-setting GET after completed-response loss/UI restart and 30 fresh previews per no-JS/browser-panel/actual WebView profile pass. See the dated Node history-pressure report; whole proposals/general retention stay partial. |
| Diagnose the hardening JS error | scoped mechanism repaired and qualified; unique historical attribution unavailable | Controlled old-loader network failures reproduce undefined rejection in 3/3 Chromium trials and real XHR aborts reproduce it in 3/3 WKWebView trials, with clean controls. The fixed loader/deadline pass browser 12/native 6, D1 21, hardening 10 normal/fault, primary pair 15/14 and private browser 6/native restores 3. Missing historical phase/stack is not reconstructed. |
| Strict-Clippy maintenance and current-base integration | done in the bounded static/code/first-pair scope | Final Node test-only source a7bc322b passes four strict profiles without suppressions, code22, fresh D1 21 and the unfiltered gate: 7868 passed/0 failed/94 ignored, none filtered. Actual browser15/WebView14, lookup14+14/native13, hardening/private/restoration and bootstrap smoke retain runtime source 0cd7b647 on verified byte-identical production images. The closed Task-Pack v1 projection preserves grammar, authority and safety reserve. A separate device-free fixture observer counterexample and retained-entry correction preserve all time/TTL limits; the original unphased timeout remains unassignable. See `node:docs/evidence/configuration-service-control/CLIPPY-INTEGRATION-20261019.md`; failed evidence and broader P091/P095/P096 or release limits are unchanged. |

The private-loader follow-up preserves current authority, full-page/no-JS
configuration, data-free sensitive shells and the prohibition on retrying unknown
mutations. A local initial-read completion handler and source-owned HTMX deadline
do not change P091 composition, writers, decisions or application semantics.
Exact delivered JS/SRI, not executable hashes alone, select the differential.
See `node:docs/evidence/configuration-service-control/PRIVATE-LOADER-JS-20261019.md`
for the retained original failure, controlled mechanism, eight primary runtime
capsules and separate historical/platform limits. Earlier campaigns remain dated;
whole P091/P095 and release readiness stay partial.

The lookup was selected at the presentation-review checkpoint and is now
qualified separately; it never requires repeating an operation of unknown
outcome. Common-image regressions pass D1 21, pair browser 15/native profile 14,
hardening 10 and private browser 6/native trusted restores 3. See
`node:docs/evidence/configuration-service-control/OPERATOR-RESULT-LOOKUP-20261019.md`
for exact candidate/fixture distinctions, reviewed cross-capsule verification and
the immutable failed/intermediate capsule map. The separate preview timeout stays
open; this does not promote whole P091/P095 or release status.
The preceding availability repair is qualified
separately from the earlier durable-rollback candidate.
The bounded availability repair is **done** on one frozen repair candidate:
pair browser 15/native profile 14, D1 21, hardening 10 and private browser 6/native
trusted restores 3 pass. See
`node:docs/evidence/configuration-service-control/PRESENTATION-REFUSAL-REVIEW-20261019.md`
for pins, review corrections and the per-file historical candidate map. The next
lookup row has its own evidence gate; broader proposal statuses remain partial.

Durable first-pair rollback amendment — adopted 2026-10-19:

- Node UI owns ordinary `node_ui.operator_presentation`, defaulting to
  `full-page` in its bundled factory document. The shared confined reader selects
  lexical ordinary node files; P091's pure resolver composes them, followed by
  an explicit CLI override. No seed or protected service decision is synthesized.
- The operator read adapter shows only the selected setting declarations and
  separately the active UI launch value. New invalid sources do not replace the
  running presentation. Application restarts only UI; desktop proxies that same
  server rather than launching it or owning another setting store. Manual file
  editing is supported; a generic mutation adapter is outside this slice.
- Read-only middleware preview never owns the S020/lifecycle transition lock.
  Its bounded opaque review registry has separate short synchronization. Commit
  and recovery retain transition ownership; exact source/descriptor validation
  under writer ownership still refuses stale approval and never replans consent.
- Qualification requires file rollback across repeated flag-free UI starts,
  visible CLI precedence, unchanged service decisions/receipts/application, and
  real browser/application-WebView previews while periodic S020 remains active.
  The existing paused exact-interleaving proof remains a separate scenario.

This supersedes only the invocation-only rollback choice below, not historical
candidate evidence or broader partial statuses. Current implementation/evidence
belongs in `node:docs/evidence/configuration-service-control/DURABLE-ROLLBACK-20261019.md`.
The reviewed four-image set passes D1 21, rollback browser 12/native profile 11,
hardening 10 and private browser 6/native trusted restores 3. Both actual clients
perform twelve previews with periodic S020 active; the deterministic handler
regression separately holds transition ownership. Durable rollback/source
inspection and current-versus-active remain bounded manual-edit/read capabilities,
not general editor/adoption or platform completion. This follow-up slice is done.

First-pair delivery closeout — 2026-10-19: D1 full pages and D2
component/configuration browser/application-WebView delivery gates are **done in
that scope**, not the general P091-009/013/014 rows. The
[common final report](https://github.com/diapod/node/blob/master/docs/evidence/configuration-service-control/FIRST-PAIR-CLOSEOUT-20261019.md)
pins one daemon/UI/Desktop/Messaging set, actual remove → explicit Start → external
false without an intermediate S020 tick, and UI-only full-page rollback/re-enable
with unchanged owner files, completed relations, receipt and process facts.
Controlled logging restart remains separate. Current no-JS, readiness, refusal,
intent/rename recovery, privacy and native compatibility/IPC regressions have
their own exact boundaries. The UI selector is an ephemeral invocation input,
not a new durable setting or configuration writer. A captured pre-effect busy
refusal corrected fixture scheduling/diagnostics; it did not change production
policy, retry uncertain effects or explain a prior lost commit response.
The current audit has 124 entries and 121 unfinished adoption claims. Existing
broader task/platform statuses remain unchanged; historical ergonomics stays
unavailable-closed and retained baseline/v1 is for future comparisons only.

Scoped Unix binding review (2026-10-06): P094-006b uses one intent/outcome
journal, with no production raw binding-write bypass. Source diagnostics warn
at 80% of the node-wide 1,024-event budget, including pending-outcome
reservations; at most 512 ordinary changes fit. No supported archival, rotation
or reset command exists yet, so history exhaustion is a known write-availability
limit rather than completion of P091 retention/reconciliation. No-op adoption
approves current exact bytes under current authority, not their unknown past
editor. See P094's dated binding review decisions and
`node:docs/operations/TASK-PACK-BINDINGS.md` for that scoped boundary.

P091-001/001a/001b are complete at the bounded audit layer; the remaining rows
retain their implementation status below. The tracker vocabulary is
`todo | partial | done`; an abandoned task must retain an explicit dated
supersession, not silently disappear. Inventory vocabulary is
`planned | pending | partial | done`: planned/identified unfinished items map
to tracker `todo`, not a literal inventory state named `todo`.
The dated Node audit is input, not complete machine-readable coverage.

Dependencies are completion prerequisites; fixtures can be authored earlier.
Code/DTO registration can exist behind disabled routes while security evidence is
pending. No new route is enabled before P091-005a covers its boundary.
On non-Unix platforms, source acquisition additionally requires P091-005p;
the current fail-closed stub is not portable runtime completion.
A task cannot be `done` while the ledger marks **the same claimed surface**
partial. A completed contract-only slice may coexist with a partial component
only when both explicitly delimit that narrower claim.

| ID | Work item | Depends on | Status | Completion gate |
| :--- | :--- | :--- | :--- | :--- |
| `P091-001` | Close the configuration/reuse inventory audit | `P091-001a`, `P091-001b` | `done` | Completed 2026-09-21 at the audit layer: source/writer and retirement ownership are mapped, discrepancies are retained in the dated Node audit and every remaining migration/adoption gap is represented in the machine-readable inventory. No runtime-completion claim. |
| `P091-001a` | Inventory foundation sources/writers and establish the executable inventory | — | `done` | Completed 2026-09-21: delivered `node:docs/configuration-inventory.v1.json`, the bounded checker, 18 structural/negative-control tests and CI `--verify-current`; mapped the three daemon seams, policy port, bootstrap/toggle writers, Agora, Node UI, four first-slice cases and minimum Python/Arca/Flow bindings. Pending/partial inventory states remain explicit. |
| `P091-001b` | Inventory remaining module-local and record-backed controls | — | `done` | Completed 2026-09-21: the common inventory covers production Python loaders, workflow record fields, daemon/UI CLI, reviewed environment inputs, launch projections, the operator-storage non-setting and named retirement owners. This does not turn domain resources into settings. |
| `P091-002` | Freeze shared contracts under resolved operator choices | `P091-001a` | `done` | 2026-09-21 follow-up closes Review 283's contract-only gaps: measured five-owner/four-case corpus and finite budget boundaries; executable retained replay/detail-mode and disclosure relations; predicted values, exact approval/replan, durable-data attempt/receipt and old/new/third/no-op recovery vectors. See the Node freeze evidence map below. Existing 21 schemas, 20 positive/6 conditional-negative vectors, Rust/Python DTOs, Schema Gate and five-operation registry remain synchronized. The bounded reference model is not P091-003's production resolver; disk/crash/cross-process acceptance stays with P091-006/007/013. No route, writer or component application is enabled; P091-005a remains mandatory. |
| `P091-003` | Implement pure source-aware resolution over reused JSON primitives | `P091-002` | `partial` | 2026-09-21 logging checkpoint: production `configuration-core` resolver folds immutable retained inputs through an observed `json-utils` primitive; default/base/operator/invocation precedence, values/detail parity, `/logging/level` plus `/logging` evidence, historical replay and in-path budgets pass. See the Node evidence note below. Review 284 additionally verified bounded preflight, child-closed structural provenance and ancestor replacement barriers. 2026-09-25 retirement-policy checkpoint: `configuration-core` owns the owner-neutral `SourceAdmissionPolicy` port and `resolve_admitted_ordered_json`, which admit every selected source after preflight and before any fold; the daemon owns `RetiredMiddlewareSourcePolicy` over the same predicate as its legacy loader guard. 2026-09-25 Step 3 checkpoint: the daemon's read-only `logging.level` seam admits the node scope before any read, acquires the legacy node configuration files through a confined, bounded reader with two agreeing passes and a finite `source-conflict` retry budget, and resolves them with the production `DaemonLoggingPort` and the retired-middleware policy bound in production; `ResolvedSnapshot` answers describe, read and explain from one resolution identity. Remaining: general domain dependency evaluation, acquisition for other scopes and owners, and bootstrap/materialization separation beyond this read seam. No route, writer, apply or read-time mutation. 2026-10-06 scoped P094-006b checkpoint: the pure keyed-collection resolver preserves every canonically equal contributor and refuses unequal keys, substituted content and finite-budget overflow. Task-pack acquisition uses the bounded node selection seam and confined owner files; no other scope/owner is promoted. **2026-10-18 delivery checkpoint:** Middleware ordinary/decision resolution now uses the shared pure resolver and named operator-decision-wins port; no other domain merge is promoted. |
| `P091-004` | Bind descriptors, admission and domain derivation ports | `P091-002` | `partial` | Reuse registry sealing/CAS and explicit unresolved constraints with separate identity axes. First-slice owners retain validation/merge policy, P085 and sidecar semantics. Withdrawal with unchanged source bytes invalidates new resolution/admission but preserves historical explanation; offline admission never inferred from file presence. 2026-09-25 checkpoint: the first production owner port, `DaemonLoggingPort`, validates `logging` with the typed daemon vocabulary under an owner-issued descriptor admission, replacing the test fixture on the Step 3 seam. Registry sealing/CAS, withdrawal semantics, offline admission and the remaining first-slice owners are open. 2026-10-06 task-pack owner supplies the full admitted LocalBinding descriptor and one shared descriptor-set identity to both ordinary commits and explicit migration. General descriptor registry/withdrawal and other owners remain open. **2026-10-18 delivery checkpoint:** Scoped middleware/logging descriptors expose separate decision and node-restart modes, private source/factory/profile pins and redacted projections; general registries/P085 owners remain open. 2026-11-22: the scoped file-backed Flow descriptor pilot records stable-slot withdrawal and clearance in the existing journal. Reviewed Node `6a9f7078b` qualifies the managed Flow pilot across original, changed and missing-descriptor builds. On 2026-11-23 Node `570773ee6` repeated all three build cases with the frozen slot key and typed admission verdict. |
| `P091-005` | Build scoped read/explain adapters and deliver the offline helper | `P091-003`, `P091-004` | `partial` | Rust, P080 and retained HTTP share resolution-bound DTOs; thin non-UI Python facade validates responses, has no fallback. Deliver/install/pin the one-shot Rust helper with bounded structured I/O and missing-binary/version refusals; support injected/exported snapshots. Bounded carrier/projection/aggregate fixtures pass. New routes remain disabled pending P091-005a. 2026-10-06 scoped task-pack source GET and explicit maintenance POST plus thin CLI file requests are exposed after their security gate. General P091 operation transports, P080/offline helper and other scopes remain open. **2026-10-18 delivery checkpoint:** Two closed local operator setting adapters and a bounded Unix CLI use the common owner contracts. This is not the general P080/offline helper. |
| `P091-005a` | Pass the named security boundary fixtures before exposure | `P091-005`, `P091-006` | `partial` | All eight `config-security-*` fixtures cover relevant transports/offline/export paths; instrumented denial precedes source acquisition. Route flags do not grant scope or operator authority. No UI/compatibility adoption or enabled new API without this proof. Later adapters require equivalent coverage. 2026-10-06 all eight named fixtures pass for the exposed task-pack adapter: path escape, cross-module, losing secret, diff secret, digest oracle, scope enumeration, deny-before-acquire and control dispatch. The inventory gate checks each identity and executes nonzero proofs. This does not qualify later generic/P080/non-Unix adapters. **2026-10-18 delivery checkpoint:** Named scoped security cases, real operator/CSRF denial, scoped diffs, stale approval and recovery pass for this delivery. New generic/non-Unix adapters retain their exposure gates. |
| `P091-005p` | Supply confined source acquisition on non-Unix hosts | `P091-005` | `todo` | Exposure gate: implement the Windows reader using pinned handles and reparse-point protection, with tests for directory replacement, regular-file enforcement, enumeration and byte budgets, missing/unreadable sources and fail-closed errors. Other supported non-Unix platforms require equivalent evidence before enabling acquisition; the current Step 3 Unix-only reader is not platform-complete. |
| `P091-006` | Implement shared targets, predicted-value plans and durable commit | `P091-003`, `P091-004` | `partial` | Reuse owner/stem and explicit domain targets; preserve 80/90 lexical order and legacy 90 common-file case. Sparse patch/reset retains unrelated values and empty `{}`. Plans predict every affected effective value and derive shadowing. Affected/unrelated/unclassified conflict diagnostics and bounded replan without stale authorization are tested. Source membership, bootstrap writers and separate descriptor/constraint changes conflict. Intent/rename/outcome ordering, old/new/third/no-op recovery, durable failure and no pre-outcome apply are tested behind the exposure gate. 2026-10-06 shared Unix CommitHost now supplies exact target/source/descriptor/raw-byte plans, temporal intent/rename+sync/outcome, nonblocking ownership, protected outcome capacity and old/new/third/no-op recovery for P094 bindings. Subprocess interruption, quota and projection substitution pass. General sparse/reset, other targets, full historical input retention and 90-day archival remain open. **2026-10-18 delivery checkpoint:** Sparse middleware decisions, ordinary logging and create-only bootstrap share durable CommitHost/CAS/recovery; actual intent/rename interruptions, exact receipt replay and operator edits are covered. **2026-11-23 archival readback:** Exact History GET and compound middleware readback are implemented. Candidate Node `783fc244e` passed the scoped restart and client campaign in the archival readback checkpoint. The scoped History and Messaging readback review is recorded under “Exact readback of an archival decision” below. |
| `P091-007` | Bind application identity, consumption and lifecycle recovery | `P091-006` | `partial` | Reuse supervisor/daemon control and S028 facts/projections. Per-instance `activation/generation` binds a durably admitted resolution (commit or observed-source admission); provisioned, acknowledged, pending, rejected and invalidated remain distinct. `config-time-expiry-between-phases` and controlled-clock edge cases prove fresh current-use checks before apply/retry/recovery; expiry yields `constraint-conflict` / `constraint-expired` and `application-rejected` without effects, preserving replay and save facts. Pre-channel scoped provisioning, restart fencing and idempotent retry pass without repeating effects or reviving authority. 2026-10-06 task-pack consumption requires a verified durable outcome and exact current target bytes; explicit recovery never renews operator consent, package activation or run authority. Current operator/revision fences and daemon restart pass. General component activation receipts/ACK/clock-expiry scenarios remain open. **2026-10-18 delivery checkpoint:** UI/S020 application reservations prevent duplicate dispatch; unchanged polls cannot start omitted defaults. OperatorStopped and process/readiness remain independent; logging uses honest restart-required and controlled restart evidence.  **2026-11-02 bounded lifecycle checkpoint:** shared completion reservations, strict v1/v2 recovery, exact no-replay reconciliation and journal-bound carrier disposal are implemented for Flow/Inquirium/Arca; scoped owner/CLI/browser/no-JS/actual WebView evidence is retained in the Node consumption lifecycle audit. This row remains partial outside those pilots. |
| `P091-007a` | Wrap retained middleware on/off and repoint existing callers | `P091-005a`, `P091-007` | `partial` | Preserve the existing toggle/supervisor implementation and domain guards. Repoint handlers/UI/CLI to the shared contract with minimal helper extraction, no bypass writer, dual-file mirror or duplicate apply. Test eligibility, dependencies, operator-stopped, shadowing, saved-not-applied and restart; reads never materialize. 2026-10-07 scoped eligibility adapter implemented: exact private source pins, bounded opaque approval, shared commit/recovery journal and existing supervisor lifecycle guards; pending/third-party source changes withhold eligibility, explicit recovery does not start components, and committed replay does not repeat apply. The executable middleware security/owner checkpoint below gates exposure. Complete per-child configuration-consumption ACK remains open; physical source migration remains P091-010. **2026-10-18 delivery checkpoint:** Retained callers now use shared resolution, asymmetric observed admission, sparse exact set/remove/adopt and explicit recovery without implicit start; real browser/CLI/runtime regressions pass. |
| `P091-007b` | Reconcile external sources and asymmetric decision admission | `P091-006`, `P091-007`, `P091-007a` | `partial` | Adopted 2026-10-18: reuse S020 for bounded file-configured one-second source observation; external false disables, true/enabling deletion requires exact-revision approval, unchanged keys remain eligible and malformed documents withhold their unit. Retain last valid ordinary application, expose stale/unavailable observation and record minimal temporal facts. Runtime tests cover edits, removal, restart, scheduler overload and recovery. **2026-10-18 delivery checkpoint:** S020 default-one-second bounded reconciliation and per-key false/true/enabling-removal rules are implemented. Actual edits, malformed sources, restart and scheduler-disabled staleness pass; wider scheduler-pressure qualification remains open.  **2026-10-19 scoped pressure checkpoint:** Admitted false is attempted before observation persistence; an unpersisted process-local baseline prevents later true from reviving old durable consent. Positive work waits for persistence. Explicit archive/reserve/recent-result flows pass real daemon/no-JS/browser-panel/WKWebView tests at 1,024 injected events. This is not general retention completion; one hardening JS error and historical attribution gaps remain open.  **Private-loader follow-up (2026-10-19):** The scoped undefined-rejection mechanism is now reproduced/fixed with pinned old/current assets and final browser/native regressions; unique attribution of the original missing trace remains unavailable. See the Node PRIVATE-LOADER-JS-20261019 report. Earlier campaign failures and broader partial gates are unchanged. |
| `P091-008` | Project shared contracts into Node UI | `P091-005a`, `P091-007`, `P091-007a` | `partial` | Expose keys, files, projected derivation, source and predicted-value diffs, apply modes and per-instance receipts. No private setting store or implicit pinning; file/GUI changes agree after reload/restart. 2026-10-07 scoped middleware UI now reviews the owner's exact opaque approval and separately displays saved eligibility, actual supervisor launch instances and readiness. A saved acknowledgement renders without a second inventory request; bounded mutation transport does not retry an uncertain operation. Generic derivation/diff/reset and full application identity projections remain open. **2026-10-18 delivery checkpoint:** Full-page no-JS and first-pair panel clients expose owner inspection/preview/result, bindings, shadowing, observation freshness and separate lifecycle/readiness. Actual browser and native owner flows have distinct reports. **2026-11-07 R3 checkpoint:** R3 supplies bounded owner discovery, descriptor/form metadata, full Flow pages/CLI and bounded D2. Arca/Inquirium panels and general descriptor admission remain open. |
| `P091-009a` | Retain the early Arca non-Flow contract fixture | `P091-002`, `P091-004` | `done` | 2026-10-23 contract-only checkpoint: retained scope/owner/handler/source/definition/run pins, real Arca normalization, 30 refusal goldens and native P091/record/JCS/Flow-rejection checks work without a live stack. See the checkpoint below. P091-004 runtime/registry ports and P091-009 consumption remain open. |
| `P091-009` | Bind workflow configuration to live domain owners | `P091-009a`, `P091-005a`, `P091-007` | `partial` | Live JSON-e Flow case plus retained Arca contract proof use existing definitions/validators and exact revisions. Wrong or ambiguous handlers and schemas refuse. No duplicate workflow store or closed thematic repertoire.  **2026-10-23 scoped checkpoint:** the existing executor max_flow_steps facet now composes full native-unit validation, shared setting resolution, source-pinned local operator preview/save/reset and durable instance/generation consumption; direct/deferred/package paths share the adapter. Owner-runtime restart/crash and built offline-helper proofs are distinct from full workflow/UI adoption. See the Flow checkpoint below. |
| `P091-010` | Migrate first-slice sources and readers explicitly | `P091-001a`, `P091-003`, `P091-005a`, `P091-007a` | `partial` | Preview/protected backup/effective-value equivalence cover seeding, toggles, first-slice Python loading, env/CLI and optional legacy 90-to-80 migration. Test restoration against pinned pre-migration effective values and independently current authority; changed descriptors report incompatibility. Preserve factory/domain targets unless separately migrated. No read-time migration/workflow trigger. 2026-10-06 task-pack legacy adoption is explicit read-only preview plus exact five-minute plan approval and synced no-op receipt. It preserves filenames, original bytes and mutation counters, refuses changed/expired plans and rechecks current authority. No source relocation occurs, hence there is no displaced document to restore; other first-slice migrations and protected backups remain open. **2026-10-18 delivery checkpoint:** The selective-source v2 inheritance profile preserves edited seeds and does not synthesize consent. This does not perform general legacy source relocation/backups. |
| `P091-010a` | Consolidate remaining configuration loaders and register legacy profiles | `P091-001b`, `P091-003`, `P091-005` | `todo` | Each configuration deep-merge/acquisition copy migrates to shared primitives/contracts or has a named legacy profile with owner/retirement evidence. Include Agora selection/skip-malformed semantics and listed Python copies. No unregistered local configuration merge outside approved seams; unrelated domain JSON patching is not banned. Remaining ordinary-setting gaps block P091-015 promotion. |
| `P091-010b` | Selectively materialize factory seeds and preserve existing files | `P091-002`, `P091-003`, `P091-004`, `P091-006` | `partial` | Adopted 2026-10-18: preserve seed_config without a list; validate module-relative seed_config_pointers, full arrays, empty/escaped/nested pointers, duplicates/overlaps and finite limits before shared create-only publication. Disabled modules may be seeded without starting; existing declarations/files and operator deletions survive update/restart; seeded enabled is not a protected decision. P091-005a gates exposed operations and all seed acceptance cases are mandatory. **2026-10-18 delivery checkpoint:** Pure selection/limits and shared create-only publication are implemented, including omitted-enabled inheritance and metadata stripping. Existing edits, disabled seeding and actual intent/rename recovery pass; consult the explicit delivery-scope evidence rather than promote unrelated migrations. |
| `P091-011` | Prove cross-process and standalone consumption | `P091-004`, `P091-005a`, `P091-007`, `P091-009`, `P091-010` | `partial` | Actual supervised Python and separate-process Rust consumers, plus daemon/Node UI, consume explained resolutions. Cover pre-channel inline/ref snapshots, acknowledgement, host denial/outage without fallback, pinned Rust helper and Python exports/injection. Histories retain descriptor/context evidence and no current-use grant is inferred. **2026-10-23 partial proof:** a real built Rust one-shot helper and privately verified pinned Python transport consume the same named setting projection. The subsequent bounded Arca catalog pilot adds actual supervised Python pre-channel provisioning, P080 read and durable exact consumption ACK, with new-instance/high-water and no-fallback refusals; see its checkpoint below. Installed packaging, larger carriers, other Python owners and full multi-owner/client qualification remain open. |
| `P091-012` | Publish shared manual, component references and HOWTOs | `P091-002`, `P091-005`, `P091-008`, `P091-009`, `P091-010`, `P091-011` | `partial` | Exact keys/sources, four identity names, views, shadowed commits, restore/invalidation and apply modes agree across manual/navigation/CLI/UI. Separate proposed, legacy and supported behavior.  **2026-10-23 partial documentation:** node:configuration-flow/README.md documents the exact address, sources, operator projections, shared reads, restart/consumption distinction and offline helper. The complete shared manual and remaining owners stay open. **2026-11-07 R3 checkpoint:** R3 separates the daemon contract, Node operator procedure and dated review/evidence, with shared Flow CLI instructions; the complete multi-owner manual and wider migration remain open. |
| `P091-013` | Complete refusal, concurrency and recovery evidence | `P091-005a`, `P091-007`, `P091-007a`, `P091-008`, `P091-009`, `P091-010`, `P091-011` | `partial` | Every failure row has retained executable evidence, including journal/file crash points, host-seed races, descriptor withdrawal/expiry, clock failures, shared-file conflict classification and replan, no-op/third-version recovery, secret redaction and evicted replay inputs. 2026-10-06 scoped task-pack proofs cover all eight security fixtures, real subprocess crash points (intent, partial staging, rename, outcome), old/new/third/no-op, event quota reservation, substituted heads and current-operator daemon restart. This does not close every general P091 refusal/concurrency/platform row. **2026-10-18 delivery checkpoint:** The bounded D1/D2 instruction and real CLI examples explain lexical order, seed inheritance, sparse decisions, receipts and recovery without requiring new JSONL history.  **2026-11-02 bounded lifecycle checkpoint:** shared completion reservations, strict v1/v2 recovery, exact no-replay reconciliation and journal-bound carrier disposal are implemented for Flow/Inquirium/Arca; scoped owner/CLI/browser/no-JS/actual WebView evidence is retained in the Node consumption lifecycle audit. This row remains partial outside those pilots. 2026-11-22: the scoped Flow pilot has an actual restart/dispatch and browser/WebView witness. See the descriptor admission checkpoint. Reviewed Node `6a9f7078b` retains the crash, restart, build-change and separate P091-016/F12 client evidence in the Node audit. On 2026-11-23 Node `570773ee6` qualified the revised admission owner across restarts and exact result readback, with separate P091-016 and F12 client verdicts. **Open Inquirium regression (R-12).** Node Inquirium configuration maintainer owns the unexplained shared single-leaf editor-law failure (265 passes, one failure). At the next broad qualifying suite or recurrence retain the complete assertion, candidate, concurrency, and fixture state. Close only on a demonstrated cause and regression. **2026-11-23 archival readback:** Candidate Node `783fc244e` passed the exact archive/file readback campaign and F12 at journal capacity. Restart, loss of reply, checkpoint rollover, crash between compound effects and real client evidence are scoped to this delivery. Review candidate 383986d48 adds quarantine and partial-effect controls and qualifies History WKWebView after restart. |
| `P091-014` | Retain the four-case operator slice and synchronize evidence | `P091-011`, `P091-012`, `P091-013` | `partial` | All cases complete locate/explain/edit/apply/restart/reset through files and interfaces. Update `node:docs/implementation-ledger.toml`, regenerate via `node:tools/generate-implementation-ledger.py`, reconcile `node:docs/MVP.md` for affected scope. Record usability obstacles, not universal cognitive-load reduction. **2026-10-18 delivery checkpoint:** Node contract/inventory/ledger/MVP and separate D1/D2 evidence are reconciled for this worktree. Historical baseline is unavailable-closed, current scripted baseline/v1 is frozen, and broader platform/release proofs remain gaps. **2026-11-07 R3 checkpoint:** R3 existing-setting common-source campaign passed on Node `341e4eb90`; the critical-review candidate `0b6d25d62` has a separate eight-producer campaign including six actual WebView sessions and verified retained retrieval. The review/candidate evidence is owned by `node:docs/audits/P091-OPERATOR-R3-2026-11-07.md`. Whole-task scope remains partial. |
| `P091-015` | Close broad coverage and enforce drift/promotion gates | `P091-001`, `P091-010a`, `P091-014` | `todo` | `check-configuration-inventory.py --verify-current` and `check-config-source-boundaries.py` run in Node `.github/workflows/docs.yml`; `--promote` rejects unfinished required settings. Every ordinary durable setting has file-backed shared control; bootstrap/non-setting exceptions stay narrow. Reconcile ledger, generated view, affected MVP/manual coverage and schema indexes; hidden ordinary stores or partial same-surface ledger rows prevent done. |

Closeout qualifier for P091-007b/008/013/014 — 2026-10-18: the bounded
one-slot S020 pressure test uses the real consumer and Messaging process.
The later causal follow-up reproduces a lost disable across equal false ticks
when remove/start/external-false occur between them. Request selection now also
compares the application fence, without repeating uncertain effects or treating
unchanged true as start permission. The original snapshot-less D1 attempt is
not retrospectively attributed. See
[`node:docs/evidence/configuration-service-control/S020-TIMEOUT-20261018.md`](https://github.com/diapod/node/blob/master/docs/evidence/configuration-service-control/S020-TIMEOUT-20261018.md).
The configuration UI composes existing P097 readiness only for the current
authorized participant context, through full pages and the panel. Completed
logging receipt replay no longer acquires writer ownership; an exact pre-fix
writer-lock counterexample is retained separately from the original CLI failure,
whose coarse diagnostic does not establish its cause. The historical ergonomic
baseline was not measured. The later P095 amendment preserves operational no-JS
configuration but gives sensitive views data-free shells and guarded content
reads; operational synthetic-marker retention is not a sensitivity classification.
The bootstrap follow-up retains a controlled rendering-stall counterexample and
load-gated fix, without assigning an unrecorded OS trigger to the older timeout.
Final unchanged UI/Desktop/owner binaries passed the serial awake-display
sensitive-restoration, managed-policy/unlock, bootstrap and D2 owner-flow series;
earlier failures and pin-specific capsules remain distinct.
See `node:docs/evidence/configuration-service-control/RESTORATION-BOOTSTRAP-20261018.md` for
separate failure, counterexample and final candidate capsules. General task
statuses remain partial/todo beyond these exact claims.

Final review closeout — 2026-10-18: the configuration owner inspection DTO stays
unchanged across CLI/UI clients. Participant readiness is composed only by a
separate current-session JS fragment; its no-JS placeholder contains no private
payload and cannot delay the operational configuration document. Receipt reads
retain head/target-bytes/head validation without writer ownership, including a
deterministic same-target concurrent commit and equal-byte new-head test.
The historical CLI refusal is `unattributable` (closed, not retrospectively
explained); new CLI failures always emit a closed machine code and the harness
retains it. The unmeasured historical ergonomics baseline is `unavailable-closed`,
while frozen current `baseline/v1` supports future comparisons only. See
`node:docs/evidence/configuration-service-control/REVIEW-CLOSEOUT-20261018.md`.
Broader P091 rows remain partial/todo.

#### Scoped middleware eligibility checkpoint — 2026-10-07

The compatibility adapter retains the existing operator toggle and supervisor
owners. It does not make middleware credentials configuration authority, create a
second settings store, relocate sources or claim that children acknowledge full
P091 configurations. `GET /v1/middleware/settings` is read-only. The existing
toggle POST accepts an explicit preview and exact approval; old direct callers
use the same owner commit path, not a bypass writer.

Full source membership, raw-byte and descriptor commitments stay private. A
public approval contains only the selected key, previous/proposed eligibility
and a random `review/ref`. The owner retains at most 128 uncommitted reviews for
300 seconds without disk writes. Expiry, substitution and daemon restart require
a fresh preview; this cache is not durable consent. Once committed, the journal
binds that random reference to the exact private plan. Its public acknowledgement
does not expose a hash or size of secret-bearing source bytes. A committed replay
rechecks current owner policy and exact saved bytes without repeating lifecycle
work. All unrelated fields, including siblings of `enabled`, remain unchanged.

The inventory's `middleware-eligibility-owner` verification set executes the
eight named `config-security-*` fixtures, private-review refusal/restart cases,
commit recovery and supervisor eligibility observations. This is a separate
adapter qualification, not inherited task-pack evidence. The combined executable
checkpoint must pass before this work is claimed as exposed runtime evidence.
The fixture names are mechanically checked in addition to nonzero test counts.

Review clarification (2026-10-08): an eligibility mutation requires either the
exact reviewed plan or explicit `approve: direct`. An unadorned `enabled` request
refuses before preparation/writes; direct consent cannot be combined with a
review or recovery. Direct consent waives preview, not owner/source admission.
The shared 1,024-event limit can deadlock corrective writes after a conflicted
or unreviewed eligibility source withholds all middleware. The existing 80%
warning is preventive only. Readiness records this limitation; no journal deletion,
implicit reactivation or emergency bypass is admitted until archival/reconciliation
has its own implemented owner and evidence.
Remaining work includes generic transports/offline use, complete child
consumption/application ACK, broad source migration and the four-case acceptance;
neither P091-005a nor the whole proposal is `done`.

#### P091-002 implementation evidence — 2026-09-21

The **contract-only freeze is complete** after the 2026-09-21 follow-up. Review 283
correctly rejected the earlier inventory-only/projection-only evidence. Its gaps
are now closed by the
[Node gate-to-evidence map](https://github.com/diapod/node/blob/master/docs/audits/P091-002-FREEZE-EVIDENCE.md),
with executable relation tests, native semantic-owner checks and retained corpus
measurements. At P091-002 closure the logging replay/derivation model was explicitly
a bounded freeze specification rather than a production resolver. The later
P091-003 checkpoint below replaces that test-local algorithm; no runtime adoption
is claimed.
`node:configuration-core` owns validated addresses, closed enums, four distinct
identity types and domain-tagged canonical preimages, safe counters, bounded JSON
admission, deterministic target selection, current-use/withdrawal checks,
application and commit-phase relations, conflict classification and typed DTOs.
Pure generation-fenced allocation/receipt and byte-observation recovery relations
now have executable vectors; host durability and concurrent CAS remain later work.
Its dependency guard excludes host, daemon, filesystem, network, database, UI and
clock authority in production dependencies; test-only Schema Gate is intentionally
allowed, along with the existing mechanical `json-utils` test oracle. Finite
structural ceilings are qualified against the five-owner/four-scenario corpus,
64-source sizing model and exact boundary tests. Native P085 composition preserves
its own digest and refusal semantics. Inline/reference carriers bind typed detail,
canonical size and digest; missing retained detail is explicitly unavailable.

The Node protocol tree carries the common schema plus twenty exact artifact and
request/response schemas. Schema Gate embeds them with positive fixtures and six
conditional negative controls. Rust decodes, re-encodes and Schema-Gate-validates the same twenty vectors; the thin
Python decoder consumes the shared launch/offline DTO, requires exact scope and
resolution bindings, propagates typed refusal and has only an injected reader.
`configuration-first-slice.v1.golden.json` records the full address, owner,
sources, writers, precedence, validator, resolver, application mode, legacy
profile, retirement owner, evidence and verification command for logging,
middleware enablement, separate Flow and Arca owner entries, and the P085
Inquirium limit case. These five owner records cover four scenarios and remain
inventory evidence, not domain resolution or application acceptance.

The [Node review record](https://github.com/diapod/node/blob/master/docs/audits/REVIEW-283-CONFIGURATION.md)
records all CR-283 dispositions and independent fixes. Source-set identity now
excludes raw-byte CAS digests and retained-storage locators; DTOs preserve
missing versus explicit null, invalidation is sticky, generations cannot regress,
post-replace bookkeeping is independent of plan expiry, and Python snapshots are
recursively immutable. URN resolution and bounded verification capture have
regression coverage.

Capability Registry records all five operation identities with the exact
dispatch/host-route/human-registry flags decided above. Registration is not
availability: no daemon route or writer was added. The Node implementation ledger
therefore remains `partial` and `out-of-scope` for hard MVP, and P091-005a remains
the non-bypassable prerequisite for route exposure.

#### P091-003 logging resolver checkpoint — 2026-09-21

The first bounded P091-003 checkpoint is implemented. `configuration-core` now
owns serializable immutable retained inputs and one production ordered-JSON
resolver. It verifies exact source, descriptor, context, normalization, resolver
and domain-port bindings, then folds sources through the existing `json-utils`
mechanism into a private accumulator. `json-utils` gained a fallible,
domain-neutral structural observer; its existing public merge functions reuse
the same walk with instrumentation disabled and preserve their value, stable
map-order behavior and direct subtree moves.
The dependency guard continues to exclude host and domain runtimes.

The shared path resolves the four logging sources — compiled default, base file,
operator file and explicit invocation override — and gives identical values,
identities and semantic refusals in `values-only` and `with-derivation` modes.
The optional observer materializes bounded contributor evidence for
`/logging/level` and `/logging`. Its exhaustion reports unavailable detail while
preserving the validated value. Retained snapshots replay after separate current
source/descriptor changes; missing, substituted or revision-incompatible inputs
refuse. Source, retained-byte, structural, work, pointer, contributor, dependency,
response and inline-detail limits are enforced by the actual resolver path.

Review 284 corrected input preflight ordering and structural explanation: a
selected subtree now includes all child dependencies, preserves multiple decisive
sources and accounts for ancestor replacement. Descriptor scopes/references and
owner evidence bindings are checked; unimplemented domain dependencies yield
unavailable detail. These corrections and per-finding dispositions are recorded
in [Node Review 284](https://github.com/diapod/node/blob/master/docs/audits/REVIEW-284-CONFIGURATION.md).

The complete command/evidence map is the
[Node P091-003 logging resolver slice](https://github.com/diapod/node/blob/master/docs/audits/P091-003-LOGGING-RESOLVER-SLICE.md).
This is intentionally not P091-003 completion. The logging owner in current tests
is a pure fixture port mirroring the daemon vocabulary; P091-004 still owns the
production owner binding and remaining domain ports. General domain dependency
evaluation, acquisition, bootstrap/materialization, routes, writers, application
and runtime consumption also remain open. P091-005a still blocks exposure.

#### P091 Step 3 read-only logging seam — 2026-09-25

Step 3 now runs on production parts rather than test fixtures, still without any
route, CLI, HTTP or P080 operation. The daemon's `configuration_host` module:

- admits the requested scope first; any scope other than the local node refuses
  as `denied` before a single enumeration or read;
- acquires the compiled default, the legacy node configuration files under a
  named `daemon-node-config-dir:legacy-v1` selection profile, and the explicit
  invocation override, through a confined reader that refuses symbolic links and
  other non-regular entries and bounds every file by the resolution budget;
- reads every source twice per attempt and accepts only agreeing passes, retrying
  a finite number of times before refusing with `source-conflict`; this detects
  cooperative and most accidental changes but is not an atomic snapshot against
  arbitrary editors;
- builds one immutable source selection in `configuration-core` and resolves it
  with the production `DaemonLoggingPort` and the retired-middleware
  source-admission policy, so the retirement guard is bound on this path; and
- answers `describe`, `read` and `explain` from one `ResolvedSnapshot`, whose
  identity never changes; changed bytes require a new acquisition.

`explain` supports the `resolved` view, derivation detail limited to the address
subtree, and disclosure narrowed by the host grant; its responses pass Schema
Gate. The `declared` and `active` views refuse as unsupported until per-source
declaration projection and application receipts exist. An admitted address
without a value refuses as `missing-key`, because the contract's value states are
`present`, `redacted` and `unavailable`.

The new path is deliberately stricter than the legacy loader: duplicate JSON keys,
symbolic links and non-regular entries refuse. Tests use the legacy loader only as
the value oracle over prepared fixtures and prove the Step 3 checkpoint: fixture
precedence, contributor roles for `/logging/level` and `/logging`, a same-valued
operator declaration kept explicit, an old explanation surviving a later source
change, exact refusals, zero reads for a denied scope, and an unchanged data
directory after inspection. The evidence map is
`node:docs/audits/P091-STEP-3-LOGGING-READ-SEAM.md`.

The 2026-09-26 audit hardens this checkpoint with aggregate acquisition budgets
before hashing/copying, bounded directory enumeration and directory-handle-relative
no-follow reads on Unix, fully described subtree selection, inherited sensitivity
and explicit unavailable derivation when the
requested pointer was not recorded. These corrections do not close the remaining
P091-003/004 work or expose the seam as an endpoint.

The checkpoint exposed a contract gap: a descriptor document carried its own
`descriptor/digest`, but nothing related it to the digest its revision binds, and
the resolver checked only the latter. The
[descriptor identity amendment](#amendment-descriptor-identity-2026-09-25)
closes it by removing the self-digest from the document.

#### P091-003 retirement-policy checkpoint — 2026-09-25

The retirement policy is now a separate, owner-supplied source-admission port, as
required by the three-entry-seam inventory above. `configuration-core` defines the
refusal-only `SourceAdmissionPolicy` and `resolve_admitted_ordered_json`. Every
policy inspects every selected, present source after resolver preflight has
bounded it and its content digest has been verified, and before the first fold,
so a later overlay cannot hide a retired root or nested executor, and a
substituted input stays unavailable instead of becoming a policy refusal. A refusal names the source and the policy and carries a
bounded machine code; both detail modes refuse identically. The core knows no
retired executor names or daemon error types.

Admission is a current-use gate, not part of resolution identity. Pinning a
policy revision in `resolution-inputs` would expand the accepted contract, whose
schema is closed; the retained inputs and resolution identity are therefore
unchanged, and historical replay may run through `resolve_ordered_json` without
current policies.

The daemon owns `RetiredMiddlewareSourcePolicy`. It walks the same single
predicate as the legacy `reject_in_config` guard, charging one work step per
visited node, and a parity test keeps the two paths in agreement. An empty retired
root still refuses; unrelated product HTTP configuration does not.
`reject_in_package_manifest` stays at its separate package-admission boundary. No
production resolution path calls the policy yet: binding it together with host
acquisition belongs to the remaining P091-003/004 seams.

#### P091-009a Arca non-Flow contract checkpoint — 2026-10-23

Node retains `protocol/contracts/golden/arca-non-flow-configuration.v1.golden.json`
as an early owner-bound control. Its existing P091 descriptor/source DTOs and
native definition/run/handler shapes bind workflow scope, owner, selected source
declaration, definition, normalizer revision and run plan. The private test
relation refuses missing, ambiguous or stale context before calling Arca's
existing `normalize_plan_from_trigger`; it is not a production handler-selection
or configuration adapter. A run view cannot fall back to definition-only context.

The Python checks compare the real configured Arca registration report and
array/map normalization, with 30 retained refusal goldens. Native checks admit
the common contracts at Schema Gate, parse existing workflow records, verify
all four content pins with production JCS and require the actual compiled Flow
schema to reject the valid Arca plan. A payload marker cannot change the owner
or choose Flow. Setup uses private temporary data and bundled factory config;
no live UI/daemon, workflow creation or source writer is involved.

P091-009a is complete only at this contract boundary. The fixture reads one
explicitly selected declaration rather than defining a layered-source merge.
It neither changes Arca's acquisition/storage nor proves current authority,
provisioning, application, historical-store retention or actual separate-process
consumption. At this contract-only checkpoint P091-004 was partial and P091-009
had no live adapter. The later Flow checkpoint below records scoped partial
implementation; migration, P091-011 and broader P091-014/015 remain separate.

Review, source pins, measured regression results and development-fixture
corrections are recorded in
`node:docs/audits/P091-009A-ARCA-NON-FLOW-2026-10-23.md` and
`node:docs/evidence/configuration-contracts/arca-non-flow-20261023.json`.
The implementation guide stays with Arca at
`node:middleware-modules/arca/docs/configuration-contract.md`.

#### Scoped Flow file-to-consumption checkpoint — 2026-10-23

Implementation and focused evidence are retained by Node commit `6cfc843f`
on the isolated operator branch, without a merge to the primary worktree.

The first live Flow setting is the existing executor instance's
`limits.max_flow_steps`, not a new workflow store or an Arca-to-Flow conversion.
Node's `configuration-flow` adapter validates the complete unit with the existing
native Flow owner, then exposes only the public setting's selected declarations
through the shared resolver and sealed builtin descriptor. Exact full-source,
target-byte and unit pins remain private. Public setting identities cannot act
as equality oracles for adjacent secrets. Node directory selection and the
retired-middleware admission policy remain separate from pure composition.

Authenticated operator preview/approval reuses the shared temporal file writer;
the redacted **local operator projection** is not a claim that the entire generic
`config.change.*` wire surface has migrated. Save, separate node restart,
native executor consumption and workflow execution are different facts. The
normal direct, deferred and package Flow constructors use the adapter for
instances admitted by the node-file loader's host-only origin metadata. Other
package/programmatic source profiles retain their owners without a P091 file
claim; an admitted source refusal never selects a legacy fallback.
An owner-local sequence persists allocation and exact instance/resolution/
generation ACK; a process restart neither inherits Active nor reuses allocation.
An interrupted pending attempt stays historical, and explicit history archive
retains the allocation high-water. No read, save or ACK dispatches a workflow,
renews consent/TTL, changes engine limits other than the approved declaration,
or changes the existing stop boundary.

Common describe/explain DTOs are scope-admitted before I/O; active explanation
requires the exact durable consumption tuple. P080's existing module edge and
capability allow-list still own caller admission, with additional owner-bound
scope checks and no generic module control dispatch. A real built one-shot Rust
helper and privately materialized image-pinned Python reader exercise the common
offline/export contract. This is not installed distribution packaging or actual
supervised Python launch/ACK qualification.

The deterministic proof Flow has no host calls or models. Changing its limit
from 32 to 1 changes actual engine execution only after a restart. Focused
security, native consumption, restart, stale ACK, withdrawal and subprocess
crash/recovery proofs are recorded separately from full daemon/UI acceptance in
`node:docs/audits/P091-FLOW-FILE-TO-CONSUMPTION-2026-10-23.md`.
The owner manual is `node:configuration-flow/README.md`. Arca's preceding
contract-only checkpoint remains unchanged. General registry persistence,
generic controls, other Flow keys, source migrations, installed/supervised
cross-process consumers, live Arca, P085 and full four-case operator/release
qualification remain open; P091-009/011/012 are partial, not complete.

#### Scoped Inquirium/P085 labels checkpoint — 2026-10-23

Implemented and qualified by Node commit `236eb9db0dc7ba81ee35c29590797fd440a3e3fd`
on the isolated operator branch, without merging to the primary worktree.

The isolated Node implementation adds the component scope
`inquirium-profile:local:classify:production`, owner `inquirium`, pointer
`/inquirium/resource_profile/limits/classify~1labels-max`, contract
`inquirium-p085-labels:v1`. The existing P085 resource owner determines values:
defaults, unsigned local narrowing, signed widening within distributor safety
ranges, applicable envelope intersection and final task narrowing remain
distinct. A pure shared domain-composition port delegates to that algebra;
constraints do not pass through ordinary last-writer-wins JSON merge.

Shared acquisition and whole native-unit validation precede the public numeric
facet. Adjacent values and full-source equality hashes stay private; exact
private source/descriptor/constraint pins still invalidate stale approvals.
The sparse `config/80-operator.json` writer, exact review, durable outcome,
result/recent reads and explicit recovery reuse the existing host. Creating a
first local profile is explicit; editing an inherited profile does not pin its
metadata. File application is `node-restart`, separate from P085 per-use admission.

Only the actual native permit can confirm launch consumption. The durable
instance/resolution/generation sequence survives restart without inheriting Active
or reusing allocation. Inspection, approval, recovery, restart and consumption
never renew envelope TTL, operator binding or inference authority. Fresh expiry
and revocation checks remain mandatory, including after receipt persistence.
Trusted loader origin selects adoption before acquisition; programmatic profiles
retain their owner without a P091 file claim, not as fallback after refusal.

Common describe/explain use the exact one-address operator adapter, actual token
verification at both boundaries and module-credential denial before parse/I/O.
The generic module dispatcher is not widened. Full-page UI and bounded CLI share
owner results. Eight named security fixtures, native algebra/current-use tests,
and browser/no-JS/actual WebView qualification are recorded with candidate pins
in `node:docs/audits/P091-INQUIRIUM-P085-2026-10-23.md` and
`node:docs/evidence/configuration-contracts/inquirium-labels-20261023.json`.
The manual is `node:daemon/docs/INQUIRIUM-CONFIGURATION.md`.

Tracker reconciliation: this scoped delivery extends P091-003/004, 005/005a,
006/007/008 and 013/014; their whole-task statuses remain `partial`. It does not
close general dependency evaluation/descriptor administration, generic control
DTO adoption, installed/supervised P091-011 consumers, other resource axes,
non-Unix acquisition, live Arca or the complete four-case/operator/release gates.
P091-012 remains partial with this additional owner manual. The prior Arca and
Flow evidence is unchanged; no merge to the primary branches is performed.

#### Supervised Arca catalog startup checkpoint — 2026-10-23

Implemented and qualified by Node commit `05738ffc45701649f0ba5a09e6328d7c3eaf6e54`
on the isolated operator branch, without merging to the primary worktree.

The isolated Node branch extends P091-011 with one actual supervised Python
consumer, not just an offline DTO facade. Address `component:arca`, owner `arca`,
pointer `/arca/catalog_peer_max`, contract `arca-catalog:v1` selects the compiled
default 5, lexical module-home files and lexical node files. Shared confined
acquisition and pure ordered resolution retain Arca-owned strict integer
validation. Full JSON/retirement admission precedes the public facet; private
startup neighbours and their equality hashes are not public explanation data.

A host-installed port selects managed mode before acquisition and supplies one
bounded private pre-channel snapshot. The supervisor owns its environment
bindings, not the module or editable launch configuration. Python verifies the
carrier before configuration-dependent construction and never falls back after
managed refusal. A thin client uses the existing authenticated P080 edge for
only the two exact read DTOs and this address; plan/commit/apply remain denied.
The channel-only consumption resource compares the actual runtime constant with
the named public resolution before returning the exact private launch receipt.
Durable host generation allocation/ACK, connected instance observation and
readiness remain separate. Stop/restart cannot inherit current Active or reuse a
generation. No read or receipt grants authority or renews TTL.

Sparse reviewed save/reset targets only `config/80-operator.json`, through the
existing temporal writer. Explicit restart uses existing component controls;
neither a save nor a historical outcome read restarts or runs a workflow. The
managed carrier is limited to 16 KiB. Larger/reference carriers and installed
offline helper distribution remain open. Explicit `legacy-v1` is selected before
acquisition for non-migrated/standalone paths, never after managed failure.
The preceding `/arca/workflow` non-Flow contract control is unchanged: this
startup facet does not implement live definition/run migration.

The staged review, eight named exposure fixtures and candidate-specific final
client proofs are recorded in
`node:docs/audits/P091-ARCA-MANAGED-CATALOG-2026-10-23.md` and
`node:docs/evidence/configuration-contracts/arca-catalog-20261023.json`.
The final candidate passes Chromium JS/no-JS and actual application WKWebView
save, separate component restart, new-instance generation 1/2 consumption and
reset without application. The shared Inquirium driver regression passes those
three clients on the same images. Intermediate 406, lifecycle observation,
restart-link and result-query failures retain separate causes and evidence;
later green results are not their explanation. Private retention has a manifest
and fresh retrieval check, not an independent-backup claim.
The owner manual is `node:middleware-modules/arca/docs/managed-configuration.md`.
P091-005/005a/007/009/010/011/012/013/014 remain partial as whole tasks;
P091-010a/015, other Python owners, general registry/history, non-Unix and broad
operator/release gates are not closed by this bounded pilot. The work remains
on isolated branches without merge.

#### Consumption availability review checkpoint — 2026-10-23

The follow-up to the three consumption pilots confirms and repairs known
Inquirium refusal-after-pending leakage, overbroad envelope acquisition, repeated
warm composition, runtime contention on the nonblocking operator writer, the
network-allow carrier request and conflated launch/consumption/restart projections.
Known pre-consumption refusal closes exactly that attempt while preserving its
allocation high-water; crash/unknown outcome is not automatically retried.
The scoped envelope acquisition selects live `classify/production` facts before
its bounded adapter limit. A private one-entry composition memo is invalidated
by local/external registry writes and expiry; fresh P085 checks still own use.
Runtime writer acquisition alone may wait for one second before any journal
effect. Existing authority/TTL, stop and sandbox contracts are unchanged.

`restart/required` compares current and launch resolution identities; separate
launch value/identity and `consumption/state` distinguish missing ACK from changed
configuration. Inquirium composes immutable launch file selection and current
files under the same current P085 constraints. Arca still requires the connected
exact instance for current Active, independently of historical consumption.
Private context rotation with unchanged public resolution requires revalidation,
not a new authority-bearing consumption record. ACK failure still fails attach
closed; finite relaunch history is not an unbounded lifecycle guarantee.

The bounded review and candidate-specific results are recorded in
`node:docs/audits/P091-CONSUMPTION-AVAILABILITY-REVIEW-2026-10-23.md` and
`node:docs/evidence/configuration-contracts/availability-review-20261023.json`.
Earlier frozen qualification remains attached to its earlier candidate.
The final focused checks pass 615 tests across owner, P085, channel, UI, Python
client and tool suites, plus strict Clippy. The same daemon/UI/desktop images pass
Arca and Inquirium in Chromium JS/no-JS and actual application WKWebView (six
profiles). Source was frozen before documentation-only closeout; the private
manifest and fresh retained-member readback do not claim independent backup.
P091-009/011/012/014 remain partial. Explicit follow-ups are pending-application
completion capacity/reconciliation, crash-safe private-carrier reclamation,
Arca alias/multiplicity policy, cold I/O outside model-supervisor ownership,
descriptor/range-derived choices and shared single-leaf/read/route adapters.
The accepted closed v1 descriptor still justifies strict Python field admission.
A dedicated P091 integration branch with fresh P072 dispatch comparison remains
separate work; no primary-branch merge or rewrite is performed by this checkpoint.

#### Primary-branch integration checkpoint — 2026-10-23

The separately authorized integration joins the four scoped pilots and their
consumption-availability review with current Node `master` and Orbidocs `main`.
The retained source branch is integrated without rewriting history or deleting
its isolated worktrees. This supersedes the earlier recommendation to prepare
a dedicated integration branch; it does not close the remaining P091 tasks.

The P072 comparison preserves local-control catalog dispatch as an absent module
caller, not configuration-read authority. A merged-tree regression checks that
the exact Flow owner/address cannot make that caller, a foreign module or the
reserved `local-control` module identity pass the configuration boundary, while
the authenticated owning module still succeeds. The bounded catalog continuation
keeps its two-operation allowlist. Current channel cancellation semantics remain
unchanged. Ledger and coverage projections are regenerated from merged sources.

The integration record is
`node:docs/audits/P091-BRANCH-INTEGRATION-2026-10-23.md`. Its focused checks do not
renew the earlier pinned browser/WebView receipts or qualify a release. Unrelated
local documentation edits in the primary worktree are outside this integration.

### Dependency-ordered slices

Start P091-001a and P091-001b concurrently as audit work; only the bounded foundation
audit blocks P091-002. Contract freeze opens P091-003/004. Read and change adapters
follow; their named security gate opens exposure and the retained on/off wrapper.
P091-009a's Arca contract fixture can run before the live control/UI stack.
P091-007/007a, P091-008 and P091-009 then converge with first-slice migration on
P091-011's actual process evidence. Design Python/launch DTO fixtures during the
foundation, not for the first time at cross-process acceptance.

Use the [P091-001 guidance](#p091-001-inventory-sources-writers-and-semantic-ownership)
for the entry contract, seam/writer audit and first-slice evidence. Then use the
[four implementation steps](#four-implementation-steps-after-the-foundation-inventory)
for candidate algorithms, data structures and verification checkpoints. The
read-only logging checkpoint does not replace any task's full completion gate.

P091-010a consolidates remaining loaders independently of first-slice acceptance.
P091-014 closes that coherent operator stage; P091-015 additionally requires the
complete inventory and broader adoption. No task requires finishing all of P085,
P090, Sensorium, Room or Corpus; reuse the exact existing contracts needed by the
selected cases and preserve their separate implementation claims.

## Resolved 2026-09-06

The operator selected A/A/B, refined the common filename to preserve ordinary
lexical ordering, and chose to wrap the existing middleware on/off implementation.
These are adopted decisions; alternatives are retained below as history, not
active implementation branches.

### OQ-01: One reference resolver and a thin Python client — A

Managed Python uses Rust-host operations/snapshots. Standalone resolution uses
the same Rust core through an installed one-shot helper; Python without Rust can
consume an exported or injected snapshot. Fresh composition requires that helper
or a new export. Local getters and unit tests need neither daemon nor RPC.

Alternative B, a native Python resolver, was not selected: it would support
independent Python-only composition at the cost of another semantic implementation
and permanent parity tests. No implicit fallback to it is allowed.
Affected tasks: P091-002/003/005/010/011.

### OQ-02: Reuse existing owner-specific workflow declarations — A

Use existing declaration mechanisms, identities, revisions and validators.
JSON-e Flow remains the initial concrete example, not the meaning of workflow:
the additional audit established the broader definition/handler boundary and
Arca's declarative orchestration path (Decision 13).

Alternative B, a new `config/workflows/` values wrapper in V1, was not selected.
The choice does not exempt record-backed behavioral controls from file-backed
configuration; their migration is explicit rather than a duplicate workflow store.
Affected tasks: P091-002/003/006/009/010/012.

### OQ-03: Per-component operator fragments, with common fallback — B

Use `90-operator-<component-name>.json`, for example `90-operator-arca.json` and
`90-operator-sensorium-workbench.json`. Reuse existing module identity/owner
bindings and domain-specific write targets as detailed in Decision 3.
The common fallback is **`80-operator.json`**, as subsequently requested by the
operator: existing lexical ordering then places it before detailed files.

The original common-only option A and initial `90-operator.json` fallback are
superseded. The intermediate special-ordering idea is also superseded; no custom
comparator is needed. Existing legacy files migrate explicitly with source/value
comparison. Fallback is a target-selection result, not a way around invalid
ownership or failed writes. Affected tasks: P091-002/006/008/010/012.

### Middleware on/off: retain implementation behind the P091 wrapper

The operator chose implementation reuse with minimal helper extraction and
call-site refactoring: the shared contract controls durable `enabled`, while the
existing middleware mechanism and supervisor retain execution ownership
(Decision 8). Neither a permanently independent on/off writer nor a replacement
lifecycle engine was selected. The existing file may remain a declared legacy
source until explicit migration; this choice does not reopen OQ-03 or require
an immediate file move. Affected tasks: P091-002/007/007a/008/010/013.

### Review integration: explicit identities and reuse boundaries

On 2026-09-06 the operator accepted the follow-up review integration: four distinct
identity axes; retained replay inputs with lazy derivation; all five operations in
the scoped registry with writes non-dispatchable; shared temporal persistence and
explicit intent/replace/outcome recovery; predicted effective values for shadowed
commits; descriptor invalidation and owner-issued offline admission context.
Retain empty shared files on reset and test effective-value restoration, not just
byte restoration. Named security evidence precedes new interface exposure.

The follow-up review on 2026-09-06 made time-dependent current-use admission
explicit at commit/apply/retry/recovery without changing historical replay.
Expiry uses the existing `constraint-conflict` refusal family and
`application-rejected` state. Shared-file conflicts receive host-proven reason
codes; automatic replan does not transfer write approval. The two read operations
join the curated human registry, while operator writes remain machine-registered
and separately documented. These refinements do not promote implementation status.

The dated source/workflow audit moved to Node. This refines, rather than reopens,
A/A/B and the retained on/off wrapper. Earlier suggestions of one counter, a
blanket environment ban, unregistered write operations or new control-directory
stores were not selected. Reuse precedents do not make these P091 mechanisms
implemented. Affected tasks are defined in the updated tracker above.

## Contract acceptance of the P091-002 freeze (2026-09-25)

The operator accepted the contract frozen by `P091-002`, in the bounded P092 sense:
the acceptance unit is the Node ledger row
`node:docs/implementation-ledger.toml#file-backed-configuration-contract-foundation`
and ends at that row's stated exclusions. It covers the identity and revision
vocabulary, finite budgets, canonical JSON admission, detail-mode and disclosure
relations, plan approval and bounded replan, generation-fenced attempt, receipt
and recovery relations, the Rust/Python/launch/offline DTOs, the five registry
identities, and the twenty `config-*` schemas that row lists, as evidenced by
`node:docs/audits/P091-002-FREEZE-EVIDENCE.md`.

The acceptance does not promote this proposal, does not accept any item in the
row's `next_steps`, and claims no runtime adoption: owner ports, domain
dependency evaluation, host acquisition, routes, writers, filesystem effects,
application, and UI remain unaccepted and unimplemented. `P091-005a` remains
mandatory before any route exposure. A material expansion of the frozen contract
returns to `draft` until separately accepted. The ledger records this decision as
`p091-configuration-contract-freeze`.

### Amendment: descriptor identity (2026-09-25)

The operator amended `config-setting-descriptor.v1` in place and accepted the
amendment as a separate decision, recorded in the ledger as
`p091-descriptor-identity-amendment`. Nothing was released and no consumer outside
the Node fixtures and tests used the removed field, so no `v2` is introduced.

The Step 3 checkpoint showed that the frozen descriptor carried two near-identical
identities. The document held its own `descriptor/digest`, the descriptor revision
bound a digest of the whole retained document, and the resolver verified only the
second. Producers and tests had already filled the two differently.

The amendment keeps exactly one identity:

- a descriptor document carries no digest of itself; `descriptor/digest` is removed
  from `config-setting-descriptor.v1`, and a document that still contains it is
  refused by Schema Gate and by the resolver (`descriptor-embeds-digest`);
- the semantic identity is `descriptor_digest(document)`, the SHA-256 of the
  canonical JSON preimage
  `{"domain": "orbiplex/config-descriptor/v1", "payload": document}`, in the
  naming style of the other P091 identity domains;
- a descriptor revision binds that digest from outside, and the resolver
  recomputes it from the retained document and refuses a difference as
  `descriptor-digest-mismatch`; and
- `descriptor-set/id` continues to bind the digest together with the descriptor
  ref, address, admission evidence, and generation, while exact file bytes stay a
  separate concern from this semantic identity.

A `describe` answer therefore no longer carries a digest. A client that pins a
revision recomputes `descriptor_digest`; if that becomes inconvenient, the right
change is an envelope in the `describe` response, not a digest inside the
document. The P091-002 budget measurements were regenerated for the smaller
descriptor model, and the identity golden vectors changed with the descriptor
digest. The rest of the frozen contract and its exclusions are unchanged.

## Open Questions

No unanswered operator choices remain from OQ-01/02/03. Engineering closure and
evidence-driven extensions below remain separate from those resolved decisions.

### Engineering closure items, owned by P091-002

The reuse audit resolves the earlier route-family uncertainty: reuse P080 host
capability dispatch for admitted reads and existing operator control for
changes/application. The five-operation flag matrix and candidate DTO family are
specified and registered with shape fixtures; the 2026-09-21 follow-up freezes
relational evidence and measured first-slice contract budgets. Deployment capacity
and runtime adoption remain separate acceptance work.
Workflow-kind/definition and Flow instance bindings are available; Decision 13
defines their distinct configuration ports under resolved OQ-02 A.

Freeze finite source/file/byte/depth/derivation/output/history budgets, the common
JSON admission profile and descriptor application modes using the inventory and
boundary tests. These require measured engineering defaults, not an unsupported
promise that every setting reloads live. Configuration inspection cannot disable
the host's structural safety guards; do not inherit unbounded helper reads.

### Post-first-slice, evidence-driven

1. Is single-file commit sufficient for common operator workflows, or is an
   activation-group transaction justified by observed multi-component changes?
2. Which explanation details belong in the default CLI view versus an expanded
   derivation view? Retain the full bounded data contract in either case.
3. Do operator trials justify additional editable formats? JSON is sufficient for
   V1; preserving comments or adding a DSL is not a prerequisite for uniformity.

## Next Actions

1. Complete the remaining P091-003 domain dependency work and acquisition for
   other scopes and owners; the Step 3 read seam for `logging.level` is done and
   binds the retirement policy in production. Then bind the remaining P091-004
   owner ports from the completed inventory and contract
   freeze; extend existing primitives, supervisor provisioning and host bridges
   before implementing UI.
2. Complete the four-case slice with real cross-process consumption, then expand
   by inventory rather than
   declaring that every subsystem became configurable through one demonstration.

### P091-002 freeze gate

P091-002 is done only when the P091-001a evidence freezes the preceding contract
as executable data: address/owner/stem rules and 80/90 ordering; separate source,
descriptor, resolution and activation identities with exact CAS/digest preimages
and safe counter ranges; closed views/source classes/application/refusal enums and
transition tables; descriptor withdrawal, time-dependent current-use gates and
explicit offline admission; retained
replay inputs, both detail modes, per-pointer/aggregate derivation and disclosure;
predicted-value plans, classified source conflicts, bounded replan without reused
approval, source-membership/host-writer conflicts and crash-safe
single-file outcomes; typed Rust/Python/launch/offline DTOs; all five registry
operations with read dispatch versus operator-only host routing and explicit
`docs.human-registry` choices; finite
source/file/byte/depth/history/output budgets, canonical JSON admission and the
16 KiB inline ceiling. Positive/negative Schema Gate and pure-core fixtures cover
these relations, including conditional-required fields; local source validation
remains explicitly local. Register the exact request/response/plan/receipt schemas
with P091 basis metadata, synchronize mirrors/index/COVERAGE and the two curated
human registry tables, pass `make check-capability-registry`, and record exact
contract-only coverage in `node:docs/implementation-ledger.toml`, regenerate via
`node:tools/generate-implementation-ledger.py` and reconcile affected
`node:docs/MVP.md` scope. P091-005a remains mandatory before route exposure:
contract freeze does not claim runtime adoption or replace security evidence.

## P076-037 Messaging status-acquisition consumer

P076-037 admits a node-scoped, live-reload descriptor at
`/messaging/issuance/status-acquisition`. Its closed values are `online`
(compiled default), `scheduled-only`, and `no-observed-grant-query`. The
Messaging status-source decorator reads the current P091 resolution and
`resolution/id` before each observed-grant I/O decision. An unavailable
resolution fails closed for those queries; an in-flight query may complete
through the ordinary verifier. This is a consumer-specific application of P091,
not a change to the general resolver or signed lease. See
[P076-037](076-limited-messaging-grants-decision.md#p076-037-status-acquisition-policy-and-contact-renewal).

P076-038 reads the current mode and `resolution/id` through a read-only owner
projection alongside bounded acquisition counters. Physical acceptance changes
the isolated file source atomically and observes the new resolution before each
mode window; a copied configuration label cannot prove that a decision used it.

### P076-038 qualification checkpoint — 2026-10-28

The P076-038 physical gate switched isolated P091 file sources atomically and
bound each measurement window to the owner's mode and `resolution/id`. The
private holder made no observed-grant queries; own LocalDelegate refresh stayed
allowed. This qualifies current file-backed live resolution, not a new product
write API. See P076-038 and
`node:docs/audits/ACCEPTANCE-P076-038-2026-10-28.md` for pins and query witnesses.

## P013 decorrelation vocabulary consumer

**DOK-01 · Design frozen, r1.** [EC01](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#acceptance)
compares the admitted definition and normalized grouping inputs.
Keep the complete local resolution pin for each policy and epoch
in the new family. Bind it to the selected grant. A change
to an unrelated term may change that local pin without changing
the context. A substituted definition under the same ID and
version must fail even with replacement vectors. Do not publish
resolution digests or rekey historical pins.

The [epoch pin contract](013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#a-vocabulary-and-author-approval)
defines application of retained resolutions at the Whisper boundary.
Gate A qualified independent configurations, the durable pin and the epoch
boundary. Gate B verifies the downstream use in same-window authoring.
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md` and
`node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`.

The design recorded on 2026-10-27 for
[P013-DFR-001](013-whisper-social-signal-exchange.md#dormant-fact-resonance-2026-10-27)
admits a node-scoped descriptor for `whisper-decorrelation-vocabulary.v1`. The
Node distribution ships a versioned JSON vocabulary as its factory source;
ordinary layers may add, relabel, re-parent or explicitly retire terms, or
declare an empty base for an entirely local vocabulary. The value is an
identified collection keyed by term id with keyed composition and a declared
retirement status, so `null` retains its schema meaning and deletes nothing.
Changing the topic key bound to an existing term id is a typed refusal. The
consumer applies a new resolution at the next Whisper epoch boundary and stops
pull planning when resolution is unavailable. The resolved version and digest
are local diagnostics and never leave the node. The same document will also
carry grouping rules for correlation descriptors
([P013-ADC-002](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions));
they compose by rule id like terms, and a change to a rule's normalization
requires a new rule version rather than an override of the existing one.

## P036 Memarium retention horizon consumer

Planned (2026-10-27). [P036-004](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27)
admits two node-scoped descriptors, class-keyed by Memarium space and record
kind: a default horizon and a ceiling. The ceiling is a safety limit and
follows the asymmetric operator-decision rule: lowering applies at once,
raising waits for operator confirmation, and modules cannot raise it. Memarium
records the ceiling `resolution/id` in each retention decision it clamps.

The Alpha descriptor pair includes `whisper-authored-reference` as a
distinct class in personal space. Supply finite positive durations
(default 30 days, ceiling 90 days). This class cannot inherit intake
settings or request indefinite retention. The activated ceiling applies
immediately to new decisions. P036 owns the [notice interval and existing
decision bounds](036-memarium.md#removable-authorship-decision).
The configuration layer exposes the resolution identity without learning
the target record or participant. Only P013 persists this class's private
decisions.

The Alpha [P013 memory owner](013-whisper-social-signal-exchange.md#private-authorship-memory)
limits each participant to 256 slots and 4 MiB of encoded checkpoint
state. A reservation, the resulting reference and its later suppression
use the same slot in succession. The encoded lookup key and sealed row
together may occupy at most 14 KiB per reference, including its decision
history. The checkpoint must also fit the protected schedule and notice.
Refuse overflow without evicting earlier decisions. Changing a duration
in P091 leaves these capacity limits intact.

The Alpha P036-004 pair uses the existing node descriptor contract with
`scope/ref = node:local`, `owner/ref = daemon:memarium`,
`contract/revision = memarium-retention:v1` and the following two pointers.

| Pointer | Descriptor | Factory entry for Personal / whisper-authored-reference |
| --- | --- | --- |
| `/memarium/retention/default` | [Default](../../schemas/examples/memarium-default.config-setting-descriptor.json) | 2,592,000 seconds |
| `/memarium/retention/ceiling` | [Ceiling](../../schemas/examples/memarium-ceiling.config-setting-descriptor.json) | 7,776,000 seconds |

Each [class map](../../schemas/memarium-retention-setting.v1.schema.json)
is a complete replacement candidate under `replace:v1`. The current node
owner validates it before application. Require entries in ascending
(space, kind) byte order with no duplicate pair and identical class sets
across the two maps. No wildcard, fallback to another space, deletion of
a required class or implicit unlimited value. Resolve the default and
ceiling together. Disallow an indefinite default with a finite ceiling.
Finite defaults above the ceiling remain visible to the clamp rule.
Any ordinary class needs its own explicit policy before capture.

Treat a new class as an increase. Require its own entry in both maps
and approval of the replacement against the current applied generation.
Reject removals, substitutions and additions outside the consumer's
admitted set. Before recording a pending change, check that an installed
owner can service every class whose ceiling falls. Otherwise refuse
the change and withhold new decisions under the divergent declaration.
The factory pair stays unchanged. Policy approval grants no capture
or read authority.

Use the current applied values as the comparison basis. A changed default
affects new captures only. A shorter ceiling is active for new decisions
immediately. A move to `unbounded` is an increase. Never apply an increase
without a current explicit operator decision bound to the exact proposed
value and predecessor. Reject module increases. Require separate proposals
for mixed changes so a pending increase cannot postpone a reduction.
Apply reductions first and re-resolve the later candidate. Replaying a
confirmed value cannot raise a newly lowered ceiling. Application mode
does not bypass these admission checks. The host exposes both settings from
one applied snapshot to P036 with a single `resolution/id`. Refuse partial
activation. Each map contains 1 to 256 classes.
These descriptor examples freeze the consumer contract. They do not install
the settings at runtime.

The Alpha retention selection profile `daemon-memarium-retention:v1`
first admits the complete node sources and validates the composed pair.
Then select only the `/memarium/retention` subtree of each contributing
layer in precedence order, including the factory. Preserve source
references, classes and owner bindings. Recompute the ordered value
identities without neighbouring declarations or raw file digests.
Retain the exact selected inputs with the descriptor set, constraints,
normalization inputs, resolver and domain revisions in protected storage.

For historical use, verify these inputs under the recorded profile
against the independently pinned `resolution/id`. Replay without reading
current configuration. Refuse missing inputs, unknown profiles and
substituted values. Do not silently convert a legacy full-source identity.
Replay grants no activation authority. Node 9ece4b69c exercises the
selection and replay with supervisor-supplied persistence.

P091 owns a private, installation-local set of immutable inputs. Persist
the admitted projection before provisioning. Serialize quota admission
and publish complete files only. Repeating the operation verifies the
existing input without replacing it. Read by independent pin without
enumerating history, creating storage or acquiring the writer. Reject
aliases, substituted inputs and files accessible to other users. Keep
the directory separate from live configuration and the redacted event
journal. Profile recovery must attribute it separately.

Node `cd5e471b5` tests the installation store with the supervisor
supplying activation and the independent pin. At Node `635f53878` the
selected authenticated decision history supplies those pins on both
review and confirmation. Refuse missing historical inputs before
changing the link. The history bounds are 256 files,
64 MiB total and 8 MiB per resolution. Charge interrupted stages.
At capacity refuse new inputs and keep prior reads available. Never
evict on age alone. A failure to retain a required reduction must
withhold the affected work. Safe reclamation remains open.

The timer installation is the durable consumer. Bind the initial
generation to the compiled factory pair on fresh enrollment only.
Preserve the application sequence and time in the manager directory
outside profile recovery. Fail closed on missing prior state. Never
retire a generation just because the daemon restarted. Bind increases
to the exact installation, acknowledged generation and proposed
resolution under independently verified operator authority. Record
the selected inputs before publishing a pending generation. First
preflight the timer transition for all enrolled partitions, including
retired enrollments. On contention or a damaged partition keep the old
generation and report blocked zero-based directory positions only to
the installation manager. Never skip a failed partition. Recheck the
selection and authority before publishing pending. This preflight
cannot exclude a later failure. Complete a pending pass at its original
time before evaluating newer declarations.
Only acknowledge after every enrolled partition has applied it. Resume
after interruption without restarting the notice interval. A changed
declaration withholds new decisions until it matches the applied pair.

Node `edf10952e` exercises controlled clock recovery across two
partitions with a busy writer. Node `73a9d0d75` checks the supervised
P024 command boundary with a local SQLite relay. At `fd9eb5c5b` the
additional class is Personal / `artifact-dispatched`. An installation
test checks exact approval and restart. A reduction for that class
is refused until its notice and timer owner is installed. Management UI,
prior-installation migration, notice transport and formal qualification
remain open.

For [P013 participant intake](013-whisper-social-signal-exchange.md#participant-intake-v1),
admit Personal / `whisper-intake-draft` as an explicit addition to both
maps. Keep the factory pair unchanged. Require confirmation even for
a short test term. Refuse an indefinite default or a default above
the ceiling before recording a pending activation. The stage journal
cannot commit a clamp notice. A lower draft ceiling requires a separate
pass over existing decisions and remains unavailable. Default changes
leave existing decisions intact. Policy activation and permission to
operate on a participant's drafts are independent.

## P013 cooperative interest masking consumer

Planned (2026-10-27). [P013-CIM-004 and P013-CIM-005](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking)
admit node-scoped settings for cooperative cover: initiation and acceptance as
separate switches, both off by default; the accepted sender class (`contacts`,
`allowlist` or `advertised`); and limits for active cover terms, bytes per
epoch, request duration and requests per sender per epoch. Limits are safety
values composed with the domain-owned `min` relation, so a later layer can
tighten but not silently widen a stricter one. Changes apply to new requests and
the next plan; already accepted requests keep their bounds until they expire.

## Shared operator control revision 3 (2026-11-06)

Accepted bounded design: one operator process for existing Logging, Messaging,
Flow `max_flow_steps`, Inquirium `classify/labels-max` and Arca `catalog_peer_max`.
Node owns the executable contract in `node:daemon/docs/CONFIGURATION-OPERATOR.md`,
procedures in `node:docs/operations/CONFIGURATION-OPERATOR.md`, and dated evidence
in its audit/evidence areas. The task tracker in this proposal remains the task-status authority.

| Decision | Contract |
| --- | --- |
| D1 | Add ReadOnly GET Flow inspection at `/v1/operator/configuration/json-e-flow/{id}`, plus `/result?approval_ref=...` and `/results`. Existing tagged POST remains compatible. |
| D2 | Panel D2 covers Flow, Logging and Messaging; Arca and Inquirium retain full-page controls. Broader panel coverage stays open. |
| D3 | Logging, middleware and guidance editors/buffers remain separate. Revisit convergence at their next material change. |
| D4 | Flow retains one 128-entry family review pool; exact id binding provides unit isolation. |
| D5 | Zero requires truthful owner effect metadata in the new operator path. Flow zero is invalid. Arca zero is a selection default/limit, not a global network ban; Inquirium effective zero refuses classification admission before model dispatch. |
| D6 | Intentional fail-closed changes: full Flow review-reference character validation, descriptor pinning in Arca prepared plans, and approved Arca value as the sole effect source. |
| D7 | Flow historical result v2 adds `setting/address`; existing scalar result v1 meaning remains unchanged. |
| D8 | Catalogue lists only current managed launch Flow ids, at most 64. Removed ids remain available for explicit historical lookup, not editing. No abandoned-unit counter is added here. |

Zero semantics preserve existing domain behavior. Arca zero prevents configured
peer selection/fetch using that limit and yields no peers for a remote query that
uses the configured default; an explicit positive request limit may override the
default for registered peers. It neither stops the module nor disables Agora
replay or all network activity. Inquirium effective zero permits no valid
nonempty labels request for the affected classification profile; local narrowing
survives a widening envelope. Neither zero cancels running work. A saved zero may
be shadowed by a later declaration, and save/restart/consumption remain separate.
The owner must describe the predicted effective result. Missing effect metadata
refuses new operator zero previews and commits; it introduces no global loader
ban and is an implementation gate, not a baseline property.

Reset removes only the local declaration. Ordinary file recovery, history archival
and acceptance of unknowability remain separate operations. Five review pools
share storage/TTL/nonce mechanics but preserve two typed disciplines:
`ConsumeFirst` (history, Arca reconciliation; mismatches consume their reference)
and `JournalReplay` (three leaf editors; durable replay precedes review lookup,
then fresh preparation and exact approval under the writer). Limits remain
300 seconds and 32/128 entries. Reading history neither repeats effects nor renews
authority. The catalogue does not create grants; client route admission remains
closed and disagreement must be visible. All exposed operations pass P091-005a.

Delivery gates are 1 contract/characterization, 2a review store, 2b leaf editor,
3 Flow read resources/CLI, 4 owner catalogue/inputs, 5 full pages/panel,
6 candidate-pinned cross-case qualification. Each requires review and scoped
regressions. The initial gate has no new runtime operation. Existing journal,
completion reservations and carrier lifecycle are reused; no new crate, setting,
platform or general descriptor registry is introduced. F12 abandoned-unit
retirement remains separate and cannot infer death from configuration absence.
P091-005/007/008/012/013/014 remain partial until their respective wider gates.


R3 delivery checkpoint (2026-11-07): the existing-setting operator sub-slice
passed the common-source campaign on Node `341e4eb90`, including CLI, browser
JS/no-JS, the Flow/Logging/Messaging panel and actual WebView. Exact source,
images, resource pins, failed intermediate candidates and retained qualification
remain in `node:docs/evidence/configuration-contracts/operator-r3-20261107.summary.json`.
The follow-up critical review preserves owner refusal statuses through optional
diagnostics, isolates catalogue faults and keeps durable saved outcomes independent
of volatile review cleanup. The reviewed candidate `0b6d25d62` separately passes
all eight client producers, including six actual WebView sessions, with equivalent
loose/extracted/fresh-store qualification recorded in
`node:docs/evidence/configuration-contracts/operator-r3-review-20261107.summary.json`.
Review/evidence status and implementation chronology
are owned by `node:docs/audits/P091-OPERATOR-R3-2026-11-07.md`; the current API
contract is `node:daemon/docs/CONFIGURATION-OPERATOR.md` and operator procedure is
`node:docs/operations/CONFIGURATION-OPERATOR.md`.

This completes the bounded R3 sub-slice, not whole P091-008/012/014 or release
qualification. Arca/Inquirium panel, F12 transactional incarnation retirement,
D3 buffer convergence, installed helper distribution, Windows and broad adoption
remain open. The Flow capability-host transport bridge remains owned debt for
the next material endpoint-composition change. The independent replica follow-up
is owned by Node evidence custody, not silently marked complete by local retrieval.

## Consumption completion and carrier lifecycle (2026-11-02)

Status: accepted implementation contract; runtime qualification is separate.
This checkpoint closes the two bounded follow-ups of the consumption availability
review: completion capacity and crash-orphan carrier disposal. It adds no setting,
owner, alias/multi-instance policy, platform or release qualification.

An attempt is keyed by `(application unit, generation)`. Instance and resolution
are binding attributes; allocation high-water survives every incarnation. The
frozen ActivationBinding is unchanged. Flow and Inquirium declare
`transactional-withheld`: executor/profile admission is withheld until durable
ACK. Inquirium ACK means configuration acceptance, not subsequent authorized use.
Arca declares an external observation boundary: a child may read its snapshot
before ACK, so missing ACK cannot establish non-consumption.

| Input | Transition | Permitted effect |
|---|---|---|
| New unit/incarnation | Allocate above durable high-water | Provision only after durable allocation |
| Exact current receipt | ACK; exact duplicate is idempotent | No repeated consumption |
| Proven refusal before admission | Close exact pending attempt | No consumption |
| Ended Flow/Inquirium incarnation | Withheld, `incarnation-ended-before-ack` | No inherited Active |
| Ended Arca incarnation | Retain unresolved binding and reservation | New incarnation subject to capacity |
| Operator accepts unknowability | Close with operator/time and unresolved outcome | No fabricated ACK or non-consumption |
| Stale plan/foreign binding | Refuse | None |

At most four open obligations per unit are admitted, including the slot needed to
retain a current pending after crash. Size admission additionally proves that
pending and all allowed completion facts fit VALUE_MAX (16 KiB), including JSON
escaping. Facts are versioned: strict original v1 reader and strict v2 reader;
reads never migrate. Known v1 Flow/Inquirium ordering withholds the effect until
ACK (revisions 6cfc843f, 236eb9db, 78db8439); their ended pending is classified as
withheld on read. Legacy Arca pending is unresolved. The next authorized write
folds that classification without rewriting old facts.

Open attempts themselves reserve one event and VALUE_MAX value_json bytes.
Reservations are derived from latest facts, never a second authority store or
config_heads entry. New attempts use ordinary capacity; exact completion follows
the same hard-limit rule as commit outcomes. The ordinary safety reserve remains
for disabling admission. Logical reservations do not guarantee physical storage.
The database physical cap, logical value bytes and SQLite free pages are distinct.

Legacy overcommit is a read-only reconciliation-required diagnosis. No write may
cross the hard limit. Initial daemon startup must retain its operator recovery
plane when a closed pre-effect history-capacity, unresolved-attempt-limit or
carrier-backlog refusal withholds Arca. Required dependents are withheld with it;
explicit start still refuses before effect. This is not permission to ignore
other admission/security/storage failures or retry consumption. Recovery remains
operator-approved and does not create a new scheduler.
Recovery is explicit approved existing export/checkpoint/prune, then a freshly
prepared reconciliation plan. Archive keeps latest complete
unit facts, unresolved bindings, high-water and outstanding disposer metadata;
its sentinel limits refuse incomplete snapshots. No startup/background eviction.

Reconciliation uses prepare/approve-exact-plan/stale-refusal. It never invokes the
consumer, renews authority/TTL, restarts a component or promotes a historical ACK
into current activity. Public state uses ConfigApplicationState with typed reasons;
owner-derived actions are hypermedia and pass P091-005a before exposure.

Carriers declare `ephemeral-revertible`: deterministic launch/generation names,
allocation-bound byte count and digest, private 0700 directory and exactly one
0400 regular snapshot.json of at most 16 KiB. Disposal uses pinned directory
handles and exact unlink operations, never recursive deletion. Current launch
ownership excludes live admitted carriers. Ended-incarnation carriers can be
removed without proving child death: already-read bytes remain in memory, and
an unread obsolete managed input refuses without fallback. Identity uncertainty,
substitution and extra entries refuse disposal. Legacy random carriers without
journal identity are not deletion candidates. Cleanup occurs at owned startup
and after ACK/closure, not during inspection or in a private polling loop.

Implementation order: (1) contract and base; (2) behavior-preserving shared attempt
host; (3) shared history budget/reservations; (4) versioned recovery; (5) carrier;
(6) operator surface then qualification. Review and scoped regressions gate each
milestone. Final qualification covers quotas, old facts, crash boundaries,
identity/authority, archive, carrier and CLI/browser/no-JS/native operator clients.
Whole P091-011/014 and release qualification remain partial.

Implementation checkpoint (2026-11-02): Node's shared owner/budget and carrier
mechanisms are delivered for these three pilots. The bounded operator surface
has distinct CLI, JS/no-JS and actual application WebView qualification on
c7dc09f7, with intermediate outcomes preserved rather than retagged. The local
report and immutable external-reference receipts live in
`node:docs/audits/P091-CONSUMPTION-LIFECYCLE-2026-11-02.md` and
`node:docs/evidence/configuration-contracts/consumption-lifecycle-20261102-completion.qualification-loose.json`.
Old unidentified carriers, physical I/O failures, other owners/platforms and
whole-proposal/release qualification retain their explicit boundaries.

### Consumption critical review (2026-11-02)

The scoped lifecycle delivery is corrected without expanding owners, settings,
TTL, or safety quotas. Node owns implementation and test results in
`node:docs/audits/P091-CONSUMPTION-REVIEW-2026-11-02.md`.

- Unreadable, future-version or unknown-unit application heads preserve four
  completion obligations each. Their diagnostics name the unit. Ordinary writes
  refuse; disabling writes and approved archival remain admitted within hard
  capacity. Archival preserves the exact uninterpreted head, never repairs it.
- The supervisor receives a typed recovery refusal from the owner. Textual
  diagnostics do not determine whether the recovery plane remains available.
- Transactional pending is withheld/provisioned with a reason, not external
  uncertainty. Retrying an identical withheld attempt retries only its durable
  ACK after current admission, without a new generation or renewed authority.
- Successful Arca ACK may atomically carry disposal intent after the supervisor
  validates the exact input. Verified removal is folded into the next allocation;
  a crash retains the metadata for exact idempotent re-verification. Partial
  construction is separately disposed by its creator through pinned identities.
- Reconciliation binds exact unit revision and archive checkpoint, not unrelated
  writes. New actor attribution identifies the authenticated local-control role,
  never a hash of its shared control token. Time is validated RFC3339; nonce, TTL,
  fresh authorization and exact review remain required.

Remaining work: releasing reservations for ended transactional units that are
never allocated again requires an explicit incarnation-retirement proof, including
removed Flow units. Configuration absence is not that proof. The five local
approval buffers remain a tracked convergence candidate; they must not share
owner authority. Physical page forecasts do not upgrade logical reservation into
an I/O guarantee. P091-007/013 and release qualification remain scoped/partial.

Scoped review qualification at Node `f59d8d33` covers 335 code/CLI regressions and
nine browser JS/no-JS/actual WebView paths. Node retains source/image pins, normal
and optimized qualifier agreement, archive extraction and fresh private-store
retrieval in `node:docs/evidence/configuration-contracts/consumption-review-20261102.summary.json`.
This is client/owner evidence for the named slice, not whole-proposal or release
qualification; the remaining work above is unchanged.

### UI consumption handoff tracker — 2026-11-06

Alpha configuration integration (P098-002b) consumes the existing P091 resolver
and Node UI-owned descriptor port. A declared or resolved value is not the value consumed by
a running UI, process readiness or participant permission. Public layout DTOs may
contain only explicitly public fields; source/provenance and private provider labels
remain on their authorized inspection surfaces. This is an owner contract task, not
a second resolver, activation system or editor.

| ID | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|
| P091-016 | done (scoped) | P091-002; existing scoped Node UI resolution/consumption contracts | Freeze the bounded handoff for Node UI descriptors: requested/resolved and actually consumed values, source/descriptor/resolver identities, exact application or launch acknowledgement, restart-required/refused/unknown states and per-field disclosure. Supply positive and negative vectors for a saved-but-unapplied change, invalid source, sparse overrides and stale consumption. Preserve existing owner-specific refusal/recovery and raw-byte CAS; do not expose private source digests in public layout. Reuse configuration-core and the existing Node UI presentation port; missing mechanisms stay named P091 owner work. No generic application-state rewrite or whole P091 runtime qualification is required. | P098-002b |


### P091-016: behavior and exact revision confirmation

An owner compares the candidate with the input the next ordinary use can consume.
For a restart-bound consumer this is its installed input. Inquirium evaluates
launch files with the current admitted context. Its last durable acceptance
continues to identify exactly what the running instance has acknowledged. Declaration, resolved value, installed input and acknowledged
consumption are separate facts. Owner evidence supplies two independent answers.

| Axis | Decision |
| --- | --- |
| Behavior | Equivalent requires two admitted resolutions, equal semantic inputs and equal complete normalized behavioral input. Different requires comparable semantics and a demonstrated input change. Missing evidence, refused sources, fallback launch or a semantic change yield unknown with a typed reason. |
| Confirmation | Match the owner, setting, install identity, applicable generation and exact resolution, including the owner's private-to-public binding where present. A missing match is unconfirmed, unavailable evidence is unknown, and an unadmitted launch or missing admitted target is not applicable. Historical evidence keeps its original binding. |
| Next step | Source repair takes precedence over restart. An installed current input without an ACK can await its ordinary first consumption. A rotated Inquirium context can await the next ordinary consumption. A stopped Arca can await component start. An unavailable or racing observation requests inspection. A repairable source limit requests repair. An equivalent input with a changed revision can optionally be restarted to confirm that revision. Different or unproven behavior calls for restart when an admitted restart is possible. The owner supplies any authorized action link. |

Use every existing resolution input except source-set revision to compare
semantics. This includes descriptor identity, resolver and domain-port
revisions, constraints, normalization inputs and the historical admission epoch.
This epoch is stable across observations of the same admission.
Private consumption constraints, including validity and binding, remain
owner evidence. Source revisions and raw-byte CAS retain their existing roles.
A consumer-visible identity belongs to behavior if it can change admission or
effects. Confirmation-only fields and launch-specific identities serve their
original checks outside the behavioral comparison.

The Node UI owner forecasts the outcome under the same invocation and presently
observed sources. The possible outcomes are an admitted launch, diagnostic
full-page fallback, startup refusal and unavailable observation. An admitted launch can report a current
source refusal while retaining its earlier installed input. A repaired source
needs an actual admitted launch to leave fallback, even if its appearance stays
full-page. The owner publishes startup and current refusals separately.

The handoff to P098-002b uses a typed, explicitly public projection of admitted
fields. A descriptor's non-sensitive flag is necessary for a public value and
the owner still has to admit the field to the public surface. Private sources,
identity pins, provider details and diagnostics stay on authorized surfaces.
The handoff reuses P091 sparse composition and the existing activation boundary.

The normal inspection routes publish their new versions together with the
owning clients. Node UI uses presentation inspection v3, Flow application v4,
and Inquirium and Arca inspection v5. The shared public verdict uses the closed
strings equivalent, different and unknown, and a nullable restart requirement.
Confirmation checks the live instance and allocated generation independently
of the presented ACK. Clients check the exact setting address
and version. Confirmation and restart guidance are read-only. Existing save
approvals, storage formats, current-use authority and recovery remain under
their respective owners.

The transition model checks exact acknowledgements across observation,
inspection and ended launches. Independent vectors also specify the behavior,
confirmation and next-step relations. See the Node contract vectors at
`protocol/contracts/golden/configuration-consumed-revision.v1.json`.
Implementation, the P098-002b handoff and actual client qualification have
separate checkpoints. The F12 qualification uses the same Node candidate
with its own verdict.


**Handoff checkpoint (2026-11-22).** Node UI publishes presentation inspection
v2 with exact launch confirmation and a conditional restart forecast. The
shared comparison and confirmation relations have independent event vectors
checked through Lean and production Rust. The typed public layout projection
has an executable P098 fixture covering admitted values, sparse overrides,
stale receipts and suppression of private fields. P098-002b can consume the
handoff now. Node owns the implementation and test scope in
`daemon/docs/P091-CONSUMED-CONFIGURATION.md`.

**Qualified checkpoint (2026-11-22).** Clean Node `22e8927b3` qualifies the
bounded four-owner inspection contract, the actual Flow executor, P085 permit
and supervised Python Arca. Current browser JS/no-JS and actual WebView
observations agree with the owner projections. The typed public handoff also
passes its independent consumer fixture. See
`node:docs/evidence/configuration-contracts/consumed-revision-20261122.summary.json`.
Other P091 owners, installed distribution and release qualification retain
their own gates.

**Reviewed checkpoint (2026-11-22).** Node `ae14ce82a` requalifies this contract
on 13 client profiles after the prospective-input and independent live-target
changes. Inquirium can acknowledge a rotated context on its next ordinary use.
Node UI consumes the public projection from its installed presentation.
The P098 appearance catalogue and theme delivery keep their own gates.
See `node:docs/evidence/configuration-contracts/consumed-revision-review-20261122.summary.json`.

## F12: explicit retirement of ended transactional incarnations

Accepted design (2026-11-12); implementation and qualification are separate gates.
This closes the abandoned-unit gap owned by P091-007/013, including removed Flow
units, without adding settings or changing P091-016.

| Boundary | Adopted contract |
| --- | --- |
| Revocation | Durable closure of exact transactional pending revokes its ACK right. A delayed write with the former expected sequence loses CAS and cannot release the executor/profile. An earlier successful ACK is never relabelled withheld. |
| Lifecycle proof | One exclusive configuration-runtime lock spans a Daemon cycle and all retained consumer hosts. Only its owner issues current instance nonces. Current-instance membership is exact, including a valid removed Flow id. Configuration absence, PID, age and a new nonce alone are not proof. |
| Contention | Managed Flow/Inquirium/Arca consumption is withheld with typed configuration-runtime-owned-elsewhere refusal; operator reads and recovery remain available. There is no forced takeover or fallback to unmanaged consumption. |
| Retirement | One bounded pass on ownership acquisition, before new allocations, closes eligible v2 transactional pending by exact CAS. No consumer dispatch or new generation is needed. A later operator review addresses one attempt, uses ConsumeFirst and binds its exact record revision rather than unrelated journal writes. |
| History | Keep v1/v2 readers, v2 writes, existing closure reason and generation high-water. Malformed/future facts retain conservative reservations. Legacy v1 transactional pending keeps its existing zero-reservation read classification without a migration-only write. |
| Capacity | Closure consumes the reserved event and replaces reserved bytes by actual fact bytes; it does not shrink SQLite. 1023 retained events plus one reservation can complete; 1024 retained events plus an outstanding promise require the existing approved archive first. No quota, TTL, timeout or durability change. |
| External observation | Arca remains the control case: startup retirement does not rewrite its pending or unresolved observation as non-consumption. |
| Compatibility | Stop the preceding daemon before upgrade or rollback. Concurrent older/newer runtime on the same root is unsupported when the older version does not own this lock. CAS is not evidence that such an older process ended. |

The Node owner implements lifecycle proof, bounded latest-fact readback and
per-attempt retirement. The CLI exposes a live page of node-wide consumption, exact
retirement preview and approval, and a retained result keyed by unit, generation
and instance, including for a removed Flow. An absent matching fact yields
`unknown`; current activity remains a separate claim.

The 2026-11-18 CLI checkpoint exercised removed-Flow readback after a controlled
pre-ACK crash and daemon restart. An optional Lean model and shared Rust vectors
checked the bounded pure transition. See
`node:docs/audits/P091-F12-RETIREMENT-2026-11-12.md` for the measured scope.
The CLI retirement checkpoint followed a full-journal refusal with approved
archival, a fresh exact review and a retained read after the commit response
was lost. This exercises the existing ConsumeFirst boundary without another
consumption. The node-wide full page projects the same owner actions and
exposes an exact GET readback before approval. When history capacity requires
recovery, the owner refuses with HTTP 409 and can offer a separate node-wide
archive review. The 2026-11-22 review used rebuilt daemon and Node UI binaries
for development regressions in Chrome with JavaScript disabled and enabled.
A separate F12 verdict on clean Node `22e8927b3` qualifies this full-page
path in Chromium with and without JavaScript and actual WKWebView. A fresh
trial used a pre-ACK crash, removed Flow, 1,024 constructed events, HTTP 409,
approved archival, fresh review and one approved POST whose response was lost.
Exact GET recovered the recorded closure. P091-007/013 retain their broader
scope. See the F12 verdict in the same Node evidence summary. A fresh F12
verdict on `ae14ce82a` repeats the three client profiles on the same pinned
images as the reviewed P091-016 verdict. Both scopes are recorded separately
in the reviewed checkpoint above.

## Scoped Flow descriptor withdrawal and veto clearance

The P091-004/013 pilot covers `max_flow_steps` for a managed file-backed JSON-e
Flow. The distribution supplies the descriptor document. The local authenticated
operator initiates `withdraw` or `clear-withdrawal` by exact review. The Flow host
checks authority and records the decision. The admission surface accepts a
`DistributionDefault` document from the running build. Package and loose-import
activation retain their P085 authority boundary. A fresh per-operator binding
is a future policy decision. Revisit the proposed refusal code
`operator-binding-required` when a host supplies that policy and its evidence.

| State or operation | Contract |
| --- | --- |
| Slot | Scope kind and reference, owner reference and setting pointer identify the slot. A changed contract revision or descriptor reference identifies a different document at the same slot. Reusing a removed Flow ID retains its prior veto and decision provenance. |
| Build and veto | A supplied built-in descriptor is admitted when its slot has no veto. The absence of a supplied descriptor does not clear a veto or authorize use. A verified legacy journal with no decision for the slot uses distribution admission at generation 1. An unreadable decision or incomplete history refuses current use. |
| Withdraw | A single durable fact establishes a veto for the slot without changing declaration bytes. The whole unit refuses new executions, including paths that could otherwise reach private-unit resolution. In-flight executions retain their existing lifecycle. Stop remains a separate operation on the process. |
| Clear withdrawal | The exact plan binds the current build document, current descriptor-set identity and target generation. After success the operator decision is `absent`. Later builds take distribution admission subject to any subsequent veto. A fresh node launch and ordinary consumption establish a new acknowledgement. |
| Generations and receipts | Descriptor-set generation, resolution identity and activation generation are separate. Decision CAS advances the slot generation. A fresh admitted resolution can provision through the existing application transition. Prior receipts retain their historical meaning and an old acknowledgement cannot confirm the new launch. |
| Review and readback | A distinct ConsumeFirst pool binds the exact plan and local actor. A valid reference is taken before comparisons. A repeat POST is stale. The retained decision can be read by exact reference through GET, including after restart and loss of the POST response. A missing retained result is unknown. |
| History | Each accepted transition writes one bounded owner fact with local control-class attribution, canonical plan digest and public descriptor document. An optional retained public resolution input supports historical explanation. The owner prefers the newest fitting witness, then the prior one. Public decisions disclose its presence and transaction time. The current fact per slot is protected during archive export and pruning, including a cleared or removed slot. A protected slot survives changes in source membership. |

The cold execution path and file commit serialize under the configuration writer.
Cold execution rechecks durable admission before allocating a pending attempt and
holds the writer through acknowledgement. A warm execution checks the published
slot immediately before issuing an executor. Withdrawal takes the writer and the
exclusive slot publication boundary, writes the fact and publishes before releasing
the boundary. A cold request that checked before withdrawal and acquired the
writer afterward refuses before allocation. A warm request sees either the prior
state before the transition or the resulting state after it. An ambiguous write or
failed publication withholds new executions of that Flow for the rest of the
daemon cycle. Exact GET is observational even when the decision is found. A
node restart reconstructs admission from durable evidence before accepting work.
Launch results belong to individual units so a refused A does not prevent B from
starting. Shared source acquisition failures retain their shared scope.

Only a verified admitted-to-withdrawn transition can use the existing disabling
reserve. It respects existing completion obligations, and other unclassified
units do not veto it when its own state and bounded cost can be verified.
Veto clearance uses ordinary capacity. Exhaustion refuses before effect. Stop
remains available, and archive recovery requires a fresh approval after archival.
The Flow owner admits at most 64 historical decision slots, independently of
the 64 current Flow units. A new slot beyond that limit refuses with
`descriptor-admission-capacity`. Existing slots use their normal history budget.
The latest facts can occupy at most 64 of the 960 ordinary history events.
Archive admission continues to include protected bytes, other protected facts,
existing obligations and the five-event allowance.

The transaction correlates decisions by a domain-separated JCS digest of four
explicit wire coordinates. Its on-disk subject retains the frozen pilot encoding
for existing and new slots. Both identities are pinned by golden examples. An
older reader using the pilot index can find a veto first written by the new owner.
The journal projection in this pilot accepts a single matching supplied slot.

Flow inspection carries a typed admission axis separately from consumption.
A verified veto gives `inspect-descriptor-admission` before or after launch.
A prior installed binding becomes descriptor-invalidated. A unit without an
installation has no receipt for that installation. Veto clearance against an
obsolete or missing launch with a valid current input yields
`fresh-launch-required`. A verified withdrawal yields `descriptor-withdrawn`.
Dispatch distinguishes the active veto from a superseded launch. Current CAS conflicts alone
do not establish a veto. Historical explanation uses exact retained inputs,
current disclosure policy and explicit unavailability after evidence retirement.

Two follow-ups remain with their owners. CommitHost and archive own bounded
per-slot compaction of removed-unit application facts and descriptor decisions.
Revisit before raising the Flow limit, adding a second admission owner, or
reaching the ordinary near-capacity threshold with protected facts. HistoryOwner
and CommitHost own archival actor binding, precomputed completion capacity,
versioned checkpoint correlation and exact operator readback, plus consumption
of the precise uncertainty codes in History and F12. Revisit on the next
material history edit, client qualification or documentation promise of exact
archival readback. The existing archive checkpoint and export are private
witnesses. GET history currently reports capacity.

The scoped contract preceded the Lean proof and production implementation.
Node `fad1fdf01` passed the separately pinned three-process
fixture on the same data root. The operator recovered a single withdrawal after a
lost reply. Archive and restart preserved the veto and blocked an actual new
dispatch without changing files, issuing an ACK or executing the target. The
unrelated Flow kept working. Clearance required a fresh launch and ordinary
consumption to produce a new ACK. Chromium with and without JS and actual
WKWebView rendered the verified states. Node owns the dated audit and evidence.

The shared maintenance review suite exercises the five laws against History,
F12 retirement, Arca and Flow descriptor admission. Flow satisfies all five.
The actor equality law is exercised with distinct adapter inputs. The deployed
control endpoint authenticates the shared local-control class for Flow, F12 and
Arca. Its attribution identifies the class only.
History records four owner-specific deviations, Arca two and F12 one. The Node
audit records the measured matrix and the process crash controls around the
durable descriptor fact. The existing non-Flow recovery follow-ups still apply.

Reviewed Node `6a9f7078b` completed the managed Flow pilot, with seven actual
launches across the original build, a changed descriptor document and a build
without that descriptor. The veto survived rebuilds, archival and reuse of the
Flow identifier. Clearance required a fresh launch, and an ordinary use issued
a new confirmation. The untouched unit continued to execute. An inspection
that overlaps publication of a new decision returns a source conflict instead
of combining different generations.

The separate P091-016 and F12 client verdicts share the clean candidate's
image pins. The Node-owned audit and retained receipt record Chromium with
and without JavaScript, actual WKWebView and the corresponding process
observations. The scope remains the managed file-backed Flow pilot and bounded
client regressions. P091-004/013 remain partial for other descriptor owners,
admission policies and release qualification.

The 2026-11-23 review requalified Node `570773ee6`. The five shared Lean
traces now also run against the production Flow owner and journal. The real
daemon rejected the old launch after clearance and dispatched after a fresh
launch. The Node audit `P091-FLOW-DESCRIPTOR-ADMISSION-REVIEW-2026-11-23`
records the candidate, build contrasts, client verdicts and evidence custody.

### Exact readback of an archival decision (P091-006/013)

An authenticated local operator receives an exact result address before
submitting approval. The result binds the owner, review reference and any
owner-defined scope. A matching retained checkpoint establishes `committed`
and supplies the archive reference, transaction time and approved summary.
An export without a matching checkpoint leaves the result `unknown`. An
unavailable or inconsistent journal produces a typed refusal. Result reads
carry no authority to archive, recover a file write or dispatch a component.

The next successful archive ends live readback of the previous checkpoint.
Its approved summary includes `results/pruned` with the previous public
correlation, an explicit uncorrelated legacy marker, or one unreadable marker
with the count of ambiguous or damaged checkpoint rows. Exact GET refuses
ambiguous or damaged checkpoint evidence. Explicit approval of a productive
archive quarantines the original bytes in its private export. The old checkpoint
remains in the next private export, and the old live GET returns `unknown`.
A checkpoint alone cannot justify another archive. If ordinary capacity is
exhausted and replacing this checkpoint would release nothing, report
`configuration-archive-cannot-free-capacity`. The v2 History overview exposes the refusal. Preserve protected facts and reservations.

Standalone archiving and a middleware approval containing archiving each
consume their review before comparing actor and exact plan. A repeated POST
returns a stale refusal with the result address. Ordinary middleware file
reviews retain their established journal replay. The middleware result reads
file and checkpoint evidence from one snapshot. The top-level state describes
the file. A checkpoint alone yields a committed archive and an unknown file
result. An archive is `not-planned` only when the retained approval establishes
that fact. Conflicting retained evidence produces a typed refusal.

The Messaging operator surface exposes the compound result for
`messaging_service`. Other middleware inspection resources retain their
inspection semantics. Once the archive has committed, every subsequent file
failure reports the committed archive and the separately evidenced file
outcome. A terminal refusal and an unknown outcome give different recovery
guidance. Neither permits an implicit repeat.

The v3 checkpoint binds the approved plan using domain-separated JCS.
Strict readers retain the original v1 and v2 meanings. The stored actor
denotes the authenticated local-control class shared by UI and CLI.
Each owner's stable identifier participates in its historical correlation.

For the history owner, the SQLite commit is the irreversible prune boundary.
Authorization and a durable export of every deleted fact precede it. A changed
pinned snapshot between export and the write transaction refuses the prune.
For middleware, the setting retains transactional-withheld file recovery.
Checkpoint evidence permits readback and a fresh preview, and confers no
authority to resume the file write. Each accepted review permits at most one
prune, including after restart and checkpoint replacement. Reads and
unsuccessful successor plans preserve the predecessor's live result.

Node `783fc244e` qualified the History path after an actual daemon restart.
Chromium with and without JavaScript read the exact result. The reviewed
middleware disable qualified both browser profiles and actual WKWebView
after one completed POST lost its response. The F12 regression at 1,024
events passed separately in all three clients, with one recorded closure.
The Node-owned audit `node:docs/audits/P091-ARCHIVE-READBACK-2026-11-23.md`
records the pinned evidence, failure controls and custody. This checkpoint
covers the scoped archive and recovery behaviors.

The subsequent review qualified Node `383986d48` in seven History and
Messaging client paths, including exact History readback in the actual
desktop WKWebView after restart. Separate F12 controls observed one closure
with zero remaining reservations in each of three client profiles. The
Node audit records the scoped checks and the independently re-extracted
bundle. P091-006 and P091-013 remain partial.
