# Temporal Storage Convention

The Temporal Storage Convention is a solution-level pattern for SQLite-backed
Node stores that need auditability, replay, non-blocking work, and current read
models without turning every component into a database framework.

Status: `accepted`

Date: `2026-05-18`

Based on: `doc/project/40-proposals/062-temporal-storage-convention.md`

## Responsibility M1 invalidation metadata (2026-10-20)

The existing Responsibility SQLite owner uses one bounded auxiliary epoch row
and fixed SQL triggers to invalidate its inactive migration cache independently
of ordinary append-only v1 work. The retained history/baseline/checkpoint bytes
remain the recovery authority; counters confer no participant or operator power.
Mutation CAS checks the exact scoped epochs/head and its own transaction deltas.
Private WAL checkpoint work runs after releasing admission, without changing
v1 durability/connection policy. This is internal owner conformance, not a new
general retention service, restore protocol or authority switch. See the
[S040 checkpoint](../040-capability-limited-restrictions/040-safe-maintenance-contracts.md#m1-internal-progress-checkpoint-2026-10-20).

## Responsibility snapshot admission split (2026-10-26)

The storage owner retains its FIFO mutation reservation and unchanged SQLite
transaction through durable COMMIT, but releases the short cached-state mutex
before WAL synchronization. Immutable authoritative v1 restriction snapshots
remain readable; inactive maintenance never updates that cache. The bounded
in-transaction identity/epoch/head CAS and receipt writes are unchanged, and no
success is returned before durability. Subsequent mutators wait before sampling
authority time. See the [S040 ownership boundary](../040-capability-limited-restrictions/040-safe-maintenance-contracts.md#cached-state-admission-and-durable-writer-ownership-2026-10-26).
This separates storage latency from short snapshot admission without changing
S028 fact authority or granting a lifecycle cutover.

## Responsibility M3 archive boundary (2026-10-21)

The [S040 internal capacity owner](../040-capability-limited-restrictions/040-safe-maintenance-contracts.md#m3-internal-capacity-checkpoint-2026-10-21)
retains exact migration member bytes in a verified host-sealed archive before
reclaiming resident copies. Its terminal reserve is outside ordinary steps;
archive publication and verification happen outside admission, with a bounded
CAS/deletion transaction afterward. The explicit first new-protocol write fences
storage to v4. Current v1 source facts, receipts, live appeals and outboxes remain
outside that deletion set. This is a local storage-owner implementation, not a
general retention API, authenticated operator surface, backup or D7 cutover.

## Agora history snapshot adoption (2026-12-26)

P035 revision 2 retains visibility and coverage facts at the history owner.
An evictable plan is a projection over positions with an exclusive deadline.
It cannot pin content past the source horizon. Record the first effective loss
in the deletion transaction and keep conservative coverage when compacting
loss details. Expiry cannot silently restore the claim of an empty window.
[P035-016/017](../../40-proposals/035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26)
qualified this local owner. Real joint expiry records one loss, even with
repeated sweeps. Earlier isolated proof loss is a defensive test with an
injected deadline. The live retention schedule has no such measured case.

## Executive Summary

Use temporal storage when a local store represents durable state transitions,
accepted facts, queue status, or privacy-sensitive workflows. The convention is
small:

```text
append transaction/event facts
  -> derive current projection rows
  -> serve API/UI from projection
  -> verify replay equivalence in tests
```

The event log is the recovery source of truth. The current table is a projection
for query speed and UI ergonomics. JSONL, when present, is a diagnostic/export
mirror unless a specific solution explicitly says otherwise.

This convention does not remove SQLite's single-writer property. It reduces the
amount of semantic work that must happen while code owns a write transaction:
network calls, middleware execution, signature verification, projection replay,
and operator UI transitions should not be hidden inside long critical sections.

## Context and Problem Statement

Several Node-local stores start as one mutable table that mixes three concerns:

1. durable fact recording;
2. current read-model state;
3. operational attempt/status tracking.

That works at small scale but creates ambiguous recovery rules. If a process
crashes between external work and a row update, it can be unclear whether the
operation was accepted, attempted, failed, or merely observed. Temporal storage
makes the state transition explicit before projecting it.

The pattern is especially useful for:

- notification queues;
- messaging outbox attempts;
- artifact delivery admissions and deliveries;
- Seed Directory accepted facts;
- Agora replay-fed projections;
- Whisper intake stages;
- local operator/audit workflows.

Do not apply it mechanically to short-lived caches, idempotency lookup tables,
opaque cursor tables, or stores that are already append-only unless there is a
concrete replay or audit need.

### Classifying a Store: Cache vs. Fact Store With Eviction

Before deciding "this is a cache, skip the convention", apply the diagnostic
test. Misclassification goes both ways: temporalizing a real cache is
over-engineering, but treating a fact store as a cache hides provenance and
loses audit.

> If you might ever want to ask "what did this store contain at time T?"
> or "where did this value come from?" — it is not a cache. It is a
> temporal store with an eviction policy, and it falls under this
> convention.

True caches are memoizations of pure functions: input determines value, no
provenance to record, "what was it yesterday" is not a meaningful question.
They stay outside this convention.

| Shape | Treatment |
| --- | --- |
| Memoization of a pure function (compiled validator, parsed config, derived key) | True cache. No temporal axis. Outside this convention. |
| Idempotency lookup, pagination cursor, short-lived dedup index | True cache. TTL only, no history. Outside this convention. |
| Record of a remote claim or signed observation | Fact store. Inside this convention. |
| Cached passport / capability presentation with issuer, signature, validity | Fact store. Inside this convention. |
| Observed TLS fingerprint, route advertisement, peer evidence | Fact store. Inside this convention. |
| Resolver TTL state carrying remote claim payload | Hybrid. Split: store the fact under this convention; derive "should refetch?" as a query against `valid_until` or last observation. |

Two TTL meanings collide on the hybrid case and are the root of recurring
bugs. On a true cache, TTL means "how long the memoization remains
trustable". On a fact store, retention means "how long we keep history for
audit". They are different axes. A single column named `expires_at` that
sometimes means one and sometimes the other is the signal that the table
needs to be split.

## Proposed Model / Decision

The P091/P095 service-control delivery adopted on 2026-10-18 reuses the existing
configuration journal/receipts for decision provenance, observed source
revisions, commit/recovery and active-configuration explanation. It requires
neither a new journal protocol, mandatory JSONL nor a complete text-edit history.
An external-edit fact records an observation, not the writer or exact edit time.
Configuration remains text files; operation metadata stays in bounded facts.

A temporal store has three conceptual parts.

### Transactions

A transaction row records local transaction time and shared metadata for one
atomic write:

```sql
CREATE TABLE domain_transactions (
  tx_id INTEGER PRIMARY KEY,
  tx_time TEXT NOT NULL,
  actor_kind TEXT NOT NULL,
  actor_id TEXT,
  causation_tx_id INTEGER REFERENCES domain_transactions(tx_id),
  correlation_id TEXT,
  signature_ref TEXT,
  comment TEXT
);
```

Use `tx_id` as the local, monotonic replay cursor. Use `tx_time` for human
inspection and coarse ordering, not as a replacement for the replay cursor.

`causation_tx_id` and `correlation_id` are different:

- `causation_tx_id` is the prior transaction that caused this one;
- `correlation_id` groups many transactions belonging to one saga/workflow.

Cross-store sagas are reconstructed by joining on `correlation_id`. There is no
global transaction registry in this convention.

### Events

An event row records an assertion, retraction, decision, attempt, or projection
fact for one subject:

```sql
CREATE TABLE domain_events (
  event_id TEXT PRIMARY KEY,
  tx_id INTEGER NOT NULL REFERENCES domain_transactions(tx_id),
  subject_id TEXT NOT NULL,
  event_kind TEXT NOT NULL,
  attribute TEXT NOT NULL,
  value_json TEXT NOT NULL,
  target_event_id TEXT REFERENCES domain_events(event_id),
  valid_from TEXT,
  valid_until TEXT,
  idempotency_key TEXT
);

CREATE UNIQUE INDEX domain_events_idempotency_idx
  ON domain_events(idempotency_key)
  WHERE idempotency_key IS NOT NULL;
```

Use `idempotency_key` as the default logical request deduplication mechanism.
Do not invent mandatory content digests unless the domain needs content-level
identity or abuse resistance.

Events may store either small typed deltas or redacted/sealed projection
snapshots. A snapshot is acceptable when it makes replay simpler and does not
expose plaintext that the projection is not allowed to expose.

For privacy-sensitive stores, the event log may carry sealed ciphertext if the
current projection carries the same sealed payload. The invariant is that event
rows must not leak plaintext beyond the store's declared local security boundary.

### Current Projection

A projection table is a read model derived from events:

```sql
CREATE TABLE domain_current (
  subject_id TEXT PRIMARY KEY,
  current_state TEXT NOT NULL,
  as_of_tx_id INTEGER NOT NULL REFERENCES domain_transactions(tx_id),
  version INTEGER NOT NULL
);
```

Projection rows carry `as_of_tx_id`, not `updated_at`. `updated_at` is too easy
to confuse with transaction time, valid time, observed time, or UI refresh time;
it also makes deterministic replay harder. If the domain needs those times, name
them explicitly as domain fields.

`version` remains useful as an optimistic-concurrency token for UI mutations,
but it is projection state derived from event application, not an independent
source of truth.

### Per-Store Performance Profile

Each store declares a performance profile that controls retention,
compaction aggressiveness, power policy for background workers, and
projection-verify cadence. The architectural shape (events + projection
+ as-of) is profile-independent; operational cost is not.

Three named profiles:

| Dimension | `minimal` | `balanced` | `full-audit` |
| --- | --- | --- | --- |
| Retention horizon | 30 days | 180 days | 5 years / unlimited |
| Compaction trigger | age 30d **or** disk pressure ≥ 80% | age 180d **or** disk pressure ≥ 90% | age 5y, opt-in only |
| Compaction strategy | aggressive — drop subsumed | standard — subsumed → `compacted_snapshot` | minimal — retraction merge only |
| `tx_time` granularity beyond horizon | day-level | hour-level | full preserved |
| Workers on battery | skip non-critical | throttle 10× | normal |
| Projection checksum verify | lazy (on suspect) | periodic 1h | per-startup + 1h |
| As-of horizon | retention horizon | retention horizon | unlimited |
| SQLite `busy_timeout` | 200 ms | 1 s | 5 s |
| Default lease duration | 30 s | 60 s | 300 s |

Defaults follow a neutral `DeviceFootprint` axis owned by the temporal
convention:

```text
Ephemeral   → minimal       # laptops, dynamic IP, suspendy
Personal    → balanced      # home node, shared user resource
Hosted      → balanced      # VPS infrastructure
Critical    → full-audit    # seed-directory, bootstrap anchor
```

The daemon's `DaemonDiscoveryDeploymentClass` is mapped into
`DeviceFootprint` at config load (`LaptopDynamic → Ephemeral`,
`HomeNode → Personal`, `VpsStable → Hosted`, `SeedDirectory → Critical`,
`BootstrapAnchor → Critical`). Operators may set `device_footprint`
directly in the performance config when they want storage profile
decoupled from deployment-class defaults.

Per-store override in documentation may be shown as TOML notation, but
Orbiplex Node's real layered configuration is JSON. The canonical Node
shape is:

```json
{
  "performance": {
    "device_footprint": "personal",
    "default_profile": "minimal",
    "per_store": {
      "notifications": {
        "profile": "minimal"
      },
      "agora-relay": {
        "profile": "full-audit",
        "operator_acknowledged_disk_cost": true,
        "operator_acknowledged_disk_cost_at": "2026-05-18T12:00:00Z"
      }
    }
  }
}
```

`operator_acknowledged_disk_cost = true` is **required** when a store
runs `full-audit` on a host whose `DeviceFootprint` default would otherwise
be `minimal` or `balanced` (i.e. `Ephemeral`, `Personal`, or `Hosted`).
Readiness gate refuses to bring the store up otherwise. The flag is recorded with its acknowledgement timestamp and
shown in operator UI; this is how a public service hosted on a personal
device avoids becoming an invisible disk eater.

`Critical` footprints do not require this acknowledgement because
`full-audit` is their expected default. They are still operator-visible:
Node emits a startup warning for any store whose resolved SQLite pragmas use
`synchronous = "FULL"`, because that setting improves durability but can make
writes fsync-bound even on critical infrastructure.

The acknowledgement covers **retention, not availability**. A `full-audit`
store on a personal device preserves history when the process runs; it
does not become reachable when the laptop is asleep, offline, or
suspended. Operators hosting a public service from a personal device must
understand this asymmetry before setting the flag — convention provides
an audit story, not an HA story. Intermittent reachability is the expected
operating mode of personal-device-hosted public services and is reported
in operator UI as informational, not as a fault.

Background workers read their store's profile and adapt power policy
accordingly. There is no separate "power policy" axis.

For `full-compaction-required` stores, compaction runs under two triggers,
both required for every destructive profile:
**planned** (age-based, on a background worker that respects the profile's
power policy — throttled or skipped on battery for low-profile stores)
and **emergency** (disk-pressure-based, runs synchronously when free
space drops below the profile's threshold, bypassing power policy because
the alternative is a failed write). The emergency trigger emits an operator
notification when it actually reclaims temporal history; a no-reclaim pass is
logged as diagnostics so an empty/fresh store does not create attention noise.
`bounded-noop-required` stores must still publish compaction status, but the
operation is diagnostic/no-op until the owning domain defines a destructive
retention action.

Profile change is **immediate by default**: when the profile changes,
the new retention horizon and compaction strategy apply to existing
history at the next compaction pass. This is a destructive operation
that requires `operator_acknowledged_compaction_on_change = true`
alongside the profile change; the config validator refuses to apply the
change otherwise. Convention chooses sharp cut over gradual transition
so that a store's stated profile is also its actual profile across the
whole history. Gradual transition remains available as an opt-in
(`profile_change_mode = "gradual"`) for rare cases where phased rollout
is wanted.

### Compaction Requirement Boundary

Every temporal store must expose the same hard-MVP observability contract:
a replayable event log, a derived current projection, diagnostics, replay-check,
and a storage manifest. Destructive compaction is not universal.

Stores choose one of two explicit classes:

- `full-compaction-required` — the store owns locally growing history whose
  retention must be reduced by the generic temporal profile. The current
  adopter is `notification-store`: it writes a manifest and performs destructive
  temporal compaction for `minimal` and `balanced` profiles while preserving
  replay through boundary snapshots.
- `bounded-noop-required` — the store's temporal history is bounded or retained
  by domain rules, so generic destructive compaction would erase the wrong
  semantics. The store still writes a manifest, exposes status/replay-check, and
  reports `compaction.policy = "bounded-noop"` with a reason.

Current bounded/no-op adopters are:

- `seed-directory` accepted facts: validity and expiry are domain facts, and
  public projections filter expired material on read. Generic destructive
  compaction is not a hard-MVP requirement.
- `messaging` outbox: the temporal log records queue state and attempts. Message
  body retention, Maildir cleanup, and user/operator retention decisions belong
  to messaging, not to the generic temporal profile.

New temporal stores must choose `full-compaction-required` or
`bounded-noop-required` in their design notes and justify the class before they
are considered hard-MVP complete.

### Planned Messaging Recovery Retention {#messaging-recovery-retention}

[S027-009](../027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery)
is a planned domain-specific consumer of the existing outbox, INAC and AD stores,
not a new generic retention service. Its [retention profile](../027-messaging-middleware/027-messaging-middleware.md#retention-and-failure-boundaries)
owns the resume horizon, attempt-result floors, deduplication tombstones and capacity
refusal. S027-009-01 freezes those bounds; S027-009-05 qualifies startup cleanup,
GC, full capacity, restart/replay and unchanged historical bytes. No implementation
or new qualification is claimed by this reference.

Policy limits use existing configuration; attempts, consumed budgets and outcomes
are facts. Generic compaction cannot erase an active/unknown attempt or still-required
deduplication identity and thereby permit resend. Expiry/absence is not proof of
non-delivery; closing uncertainty remains `closed-unresolved`. Coordinate the
Messaging profile's 31-day result floor with existing INAC cleanup without applying
it to every unrelated saga. Recovery reconciles reservations, domain commit and
outcome across stores; it does not assume a global transaction or create a second
authority for admission. Preserve Messaging's `bounded-noop` domain boundary.

### Storage Layout Manifest

Each store writes a manifest at
`<data-dir>/storage/<store>/manifest.json`:

```json
{
  "store/id": "notifications",
  "schema/user-version": 4,
  "profile": "minimal",
  "operator-acknowledgements": { "disk-cost": null },
  "files": [
    "events.sqlite",
    "events.sqlite-wal",
    "events.sqlite-shm",
    "audit/"
  ],
  "size/bytes": 12345678,
  "as-of-tx-id": 42891
}
```

Operator UI reads manifests to render disk usage, profile, and backup
scope per store. A user wanting to back up their notifications copies
exactly the files listed in the manifest; restore is a directory-paste.
This makes "what is this file?" answerable without grep against source
code.

### Adopting the Profile Layer in a Node Store

A new Node store should adopt the operational profile layer in this order:

1. Choose one stable `StoreId` from the reserved vocabulary or add a new
   documented id. Current reserved ids are `notifications`,
   `artifact-delivery`, `inac`, `agora-relay`, `agora-projections`, and
   `messaging`.
2. Accept a `StoreProfileHandle` in the store configuration. Stores must not
   read daemon config or deployment-class values directly.
3. Apply `handle.sqlite_pragmas()` immediately after SQLite connect, before
   migrations or write-path work.
4. Use `should_compact(handle.resolved(), stats)` as the shared decision
   boundary, then run only domain-specific compaction that preserves replay
   invariants.
5. Write `<data-dir>/storage/<store>/manifest.json` after boot and after
   commits that materially change file layout, schema version, projection
   cursor, or storage size.
6. Let daemon/operator endpoints expose profile and manifest snapshots. The
   manifest remains a derived operator view, never recovery authority.

### Component Contract: One Schema, Profile-Aware Indices and Queries

A store using this convention declares its relationship in two layers,
not one. The component need not know about every dimension of the
profile — only what is described below.

**Layer 1 — store-level binary decision: temporal or not.**

A component states once, in its manifest:

```json
{ "store/id": "notifications", "temporal": true, "profile": "minimal", ... }
```

When `temporal: false`, the convention does not apply to the store at
all (pure cache, memoization, idempotency-only lookup). When
`temporal: true`, the store inherits `domain_transactions`,
`domain_events`, the projection table, replay tests, manifest, and the
profile resolver. There is no per-table opt-in inside one store — the
decision is binary at the store level.

**Layer 2 — within a temporal store, schema is one, indices and queries
are profile-aware.**

| Aspect | Strategy |
| --- | --- |
| Table schema (DDL, columns, constraints) | One schema per store-kind. Identical across profiles. |
| Indices | Profile-aware. Declared as data with `min_profile`. |
| Queries | Profile-aware. Three named SQL strings + match dispatcher. |
| Retention, compaction, power policy | Profile-driven (already in this convention). |
| Snapshot vs delta in events | Profile-aware. `minimal` may prefer snapshots; `full-audit` deltas. |

Rationale: schema is the domain contract — what this store *means*.
Profile is the operational dialect — how intensively we use it. Mixing
them produces two stores pretending to be one, makes profile change a
schema migration (blocking adoption), and turns replay-equivalence tests
into N × N combinations.

**Indices as data:**

```rust
pub struct IndexSpec {
    pub name: &'static str,
    pub columns: &'static [&'static str],
    pub min_profile: PerformanceProfile,
}

pub const NOTIFICATION_INDICES: &[IndexSpec] = &[
    IndexSpec { name: "events_subject_tx_idx",  columns: &["subject_id", "tx_id"], min_profile: Minimal },
    IndexSpec { name: "events_correlation_idx", columns: &["correlation_id"],      min_profile: Balanced },
    IndexSpec { name: "events_actor_idx",       columns: &["actor_id"],            min_profile: FullAudit },
];
```

Migration code filters by `min_profile <= current_profile` and runs
`CREATE INDEX IF NOT EXISTS`. Profile upgrade adds indices safely;
profile downgrade leaves them in place (drop is opt-in to avoid
surprising the next upgrade).

**Queries as data, dispatcher as code:**

```rust
mod notification_queries {
    pub const LIST_MINIMAL: &str = "SELECT ... FROM notification_current ORDER BY tx_id DESC LIMIT 50";
    pub const LIST_BALANCED: &str = LIST_MINIMAL;  // explicit equality, not duplication
    pub const LIST_FULL_AUDIT: &str = "
        SELECT c.*, COUNT(e.event_id) AS event_count
        FROM notification_current c
        LEFT JOIN notification_events e ON e.subject_id = c.subject_id
        GROUP BY c.subject_id ORDER BY c.tx_id DESC LIMIT 50";
}

fn list_notifications(profile: PerformanceProfile, ...) -> Result<...> {
    let sql = match profile {
        PerformanceProfile::Minimal   => notification_queries::LIST_MINIMAL,
        PerformanceProfile::Balanced  => notification_queries::LIST_BALANCED,
        PerformanceProfile::FullAudit => notification_queries::LIST_FULL_AUDIT,
    };
    // execute(sql, ...)
}
```

Three strings, one match. No trait machinery, no codegen. Most queries
in a typical store have a single variant — only the ones whose cost
truly differs across profiles (joins against events, aggregations over
`correlation_id`, audit views) carry three.

**Three pitfalls to avoid:**

1. **"Column only for full-audit"** — the column exists in the schema
   regardless of profile; under `minimal` it is simply `NULL`. Schema
   constant, contract clear, no profile-conditional DDL.
2. **Query result differs across profiles** — a query like
   `SELECT FROM events WHERE tx_time > NOW() - 1 year` returns empty under
   `minimal` (30-day retention) and full history under `full-audit`. This
   is correct behavior, not a bug. Operator UI must label such views as
   "history limited by retention profile".
3. **As-of query past compaction horizon** — as-of `T` reconstructs from
   event log. Beyond the compaction horizon, only snapshots remain. The
   API returns `Result<View, AsOfBeyondRetention>` — a typed error, not a
   silent partial result.

## Time Axes

The convention recognizes two semantic time axes:

1. **Transaction time**: when this local store recorded the fact. This is owned
   by the local store and is the default replay/as-of axis.
2. **Valid time**: the interval during which the fact claims to hold in the
   domain. Use `valid_from` and `valid_until` only when the domain needs them.

Other timestamps such as `observed_at`, `accepted_at`, `signed_at`,
`expires_at`, `started_at`, `finished_at`, and `retry_after` are domain or
operational fields. They are useful, but they are not generic temporal axes.

Wall-clock and monotonic clock have separate roles:

- **Wall-clock** (RFC3339 / `SystemTime`) stamps `tx_time` once at commit.
  Audit-shaped, human-readable, may drift on NTP correction. Acceptable
  for a stamp written once.
- **Monotonic clock** (`Instant`, or a runtime clock abstraction with
  equivalent semantics) drives operational time: lease deadlines, retry
  schedules, snooze "is it time yet?" checks, rate-limit windows. It is
  immune to NTP and timezone shifts; suspend/resume behavior is
  platform-dependent, so strict lease systems should detect resume by comparing
  wall-clock and monotonic deltas.

End-user devices suspend; a laptop closed for hours wakes with wall-clock
jumped. Lease and retry timers must not depend on wall-clock alone, or they can
mass-expire on resume.

Exception: comparing `valid_until` (a wall-clock value from a protocol
message) against current time uses wall-clock — the operand itself is
wall-clock-anchored.

## Write Path Contract

Write paths should be short and explicit:

```text
begin transaction
  -> insert domain_transactions row
  -> insert one or more domain_events rows
  -> update current projection rows as a pure consequence
commit
append optional JSONL/export mirror after commit
emit optional SSE/UI ping after commit
```

Network calls, Matrix/WSS sends, Memarium writes, model calls, middleware calls,
and expensive verification should not happen while holding the SQLite write
transaction. If such work is needed, append an intent/attempt event first, do the
work outside the transaction, then append a result/decision event.

## Replay and Test Contract

A store using this convention is not done until it has replay tests:

- fresh schema creates transactions, events, and projection tables;
- migration bootstraps existing current rows into replayable events;
- replay from events equals the live projection row-by-row for representative
  state transitions;
- `as_of` replay before and after a transition returns the expected state;
- delete/retraction removes the subject from the current projection while
  preserving event history;
- future `user_version` fails closed;
- privacy tests prove event rows do not contain forbidden plaintext.

A test-only helper such as `projection_snapshot_from_events()` is enough for the
first pilot. Do not expose new daemon APIs just to prove replay unless an
operator-facing historical query is already part of the product contract.

## Migration Pattern

For an existing mutable table:

1. Add transaction and event tables.
2. Add nullable `as_of_tx_id` to the current projection table.
3. Create synthetic bootstrap transaction/events for existing rows.
4. Set `as_of_tx_id` for every current row.
5. From this point forward, every mutation appends events and updates projection
   in the same SQLite transaction.
6. Keep old JSONL audit as a mirror until at least one more store validates the
   pattern.

Batch bootstrap work in bounded transactions. A batch size around 100 rows is a
reasonable default for local SQLite profiles: it avoids one commit per row while
keeping migration locks and rollback scope small.

## Current Adoption

The first implemented core pilot is Node's notification store:

```text
notification_transactions
notification_events
notification_queue.as_of_tx_id
```

`notification_events` is now the recovery source for notification state, while
`notification_queue` remains the current API/UI projection. For User/PodUser
notifications, event snapshots may include sealed nonce/ciphertext so replay can
rebuild the projection; plaintext title/body/actions and transient `body/input`
must not be present in event rows.

The notification pilot now also adopts the first performance-profile layer:
Node resolves a daemon-owned `performance` config at boot, maps
`DaemonDiscoveryDeploymentClass` to the neutral `DeviceFootprint` axis unless
overridden, injects a read-only `StoreProfileHandle` into notification-store,
applies profile-derived SQLite pragmas, writes
`storage/notifications/manifest.json`, exposes
`GET /v1/operator/storage/profiles`, and accepts explicit per-store profile
changes through `POST /v1/operator/storage/profile-change/{store_id}` by
writing a restart-required operator config fragment.

The adopted slice keeps the shared boundary explicit:
`temporal-profile` owns dimensions, validation, power policy, and compaction
decision calculation; `bounded-work-runtime` can run profiled passes with a
`DevicePowerSource`; `device-power` provides `AlwaysAC` plus best-effort
macOS/Linux battery detectors; and `storage-manifest` owns atomic manifest
writes with an explicit `temporal: true|false` marker.

Notification-store is now the first full adopter of this slice. It keeps one
schema across profiles, applies profile-aware index declarations, dispatches
profile-aware list queries without changing the public notification API,
performs destructive event-log compaction for `minimal` and `balanced` profiles
while preserving current-projection replay through boundary snapshots, and
returns a typed `AsOfBeyondRetention` error for as-of requests before the
retained floor. `full-audit` remains non-destructive. Daemon startup gathers
store/disk stats, runs a notification-store compaction pass, and emits an
operator notification when disk pressure forces emergency compaction that
reclaims temporal history. That notification also publishes a best-effort
`notification-state-changed` SSE signal through the startup event bus when it is
available; clients still use their initial notification list read as the
reconnect/startup source of truth.

Messaging outbox status/attempt storage is now the second pilot. The
`messaging-service` keeps `outbox` as its current projection and records queue
transitions in `outbox_transactions`, `outbox_events`, and `outbox_attempts`.
The migration bootstraps existing outbox rows as redacted projection snapshots,
and replay-equivalence tests compare the event-derived projection with the live
projection. Messaging writes `storage/messaging/manifest.json`, exposes temporal
status/feed/replay-check through the daemon proxy, and declares
`compaction.policy = "bounded-noop"` because outbox cleanup and Maildir body
retention are messaging-domain policies.

Seed Directory accepted facts are now the third adopter. The embedded Seed
Directory keeps its public `/adv`, `/cap`, `/revocations`, `/participant`,
`/routing-subject`, and `/key` semantics stable, but accepted advertisements,
capability registrations, node-operator bindings, routing-subject bindings,
revocations, key delegations, and local operator retractions are written into
`seed_directory_transactions` / `seed_directory_events` first and then projected
into the existing read tables. Expired facts are filtered on read by their
domain validity fields; public reads no longer perform hidden destructive
write-on-read cleanup. The legacy `advertisement_events` feed remains a
compatibility projection, not the recovery source of truth. Seed Directory
writes `storage/seed-directory/manifest.json`, exposes temporal
status/feed/replay-check, and declares `compaction.policy = "bounded-noop"`
because validity/expiry filtering is the hard-MVP retention boundary for
accepted public facts.
The owning solution-level component is
`doc/project/60-solutions/031-seed-directory/031-seed-directory.md`.

After comparing the pilots, Node now extracts only the genuinely common
mechanics into `temporal-event-log`: transaction-row insertion, event-row
insertion, projection `as_of_tx_id` updates, latest-snapshot replay by subject,
mechanical status counters, and redacted event-feed helpers. Domain snapshot
shape, privacy redaction policy beyond shape/digest summaries, attempt logs,
retention, compaction, and as-of horizon errors stay in the owning store. This
keeps the shared crate as a small mechanical primitive rather than a second
storage framework.

Node now also exposes a deliberately narrow operator diagnostics surface for
temporal stores:

- `GET /v1/operator/storage/stores/{store_id}/temporal/status` returns current
  transaction/projection ids, retention horizon, compaction floor, event and
  transaction counts, last compaction metadata, and last replay/checksum status.
- `GET /v1/operator/storage/stores/{store_id}/temporal/events?limit=...&correlation_id=...`
  returns a redacted event feed for debugging. Event `value_json` is summarized
  by shape and `sha256:<base64url-no-pad>` digest only; raw payloads, message
  bodies, notification bodies, and passport bodies are not returned.
- `GET /v1/operator/storage/correlations/{correlation_id}` aggregates
  per-store event fragments into a diagnostic cross-store saga view. Each store
  reports whether local retention may have cut older history; the endpoint does
  not claim distributed transactionality.
- `POST /v1/operator/storage/stores/{store_id}/temporal/replay-check` runs a
  bounded replay-equivalence/checksum check and stores the result as local
  diagnostics.

This is operator audit/diagnostics, not a full time-travel UI. Product-level
historical views remain domain-specific APIs.

## Trade-offs

Benefits:

- deterministic replay;
- clearer crash recovery;
- auditability without relying on mutable current rows;
- shorter semantic critical sections;
- simpler `as_of` tests and historical debugging;
- a common storage vocabulary across Node components.

Costs:

- more tables and migrations;
- projection code must be tested, not assumed;
- event payload privacy must be reviewed explicitly;
- poorly designed events can become opaque snapshots with weak domain meaning;
- SQLite still serializes writers, so this is not a physical concurrency cure.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
| --- | --- |
| Projection drifts from events | Replay-equivalence tests and `as_of_tx_id` on projection rows. |
| Event log leaks private payloads | Store redacted/sealed snapshots only; add string-search privacy tests for forbidden plaintext. |
| Long migration locks local profile | Batch bootstrap rows in bounded transactions. |
| `updated_at` becomes a hidden temporal axis | Do not use `updated_at` on projections; use `as_of_tx_id` and explicit domain timestamps. |
| JSONL and SQLite disagree | Treat SQLite event log as source of truth; JSONL is a post-commit mirror. |
| Cross-store saga is expected to be atomic | Use `correlation_id` for reconstruction; this convention does not provide distributed transactions. |
| Duplicate logical requests create duplicate events | Use `idempotency_key` uniqueness at the event boundary. |
| Fact store mislabelled as cache (no audit, no provenance) | Apply the cache-vs-fact-store diagnostic at design time; if "what did this contain at time T?" is ever a useful question, the table is in scope of this convention. |
| Public service on personal device runs disk to zero | `full-audit` profile on a host whose `DeviceFootprint` would default to `minimal`/`balanced` requires explicit `operator_acknowledged_disk_cost = true`; readiness gate refuses startup otherwise; operator UI reports disk usage per `full-audit` store. |
| Wall-clock skew after suspend mass-expires leases and retries | Use monotonic clock for all operational timers; on resume past a threshold (~5 minutes), run projection checksum verify and lease audit before resuming normal work. |
| Profile change silently destroys history | Profile change is immediate by default; config validator refuses the change unless `operator_acknowledged_compaction_on_change = true` accompanies it. Gradual transition available as explicit opt-in. |
| Cross-store saga fragments after retention expiry | Accepted as expected outcome. Cross-store `correlation_id` queries return partial sagas with explicit gaps; UI labels them "partial — retention expired in: <store list>". No global minimum retention across joined stores. |
| Schema diverges per profile, making migration hard | One schema per store-kind, identical across profiles. Profile drives indices and queries only. Profile upgrade adds indices via `CREATE INDEX IF NOT EXISTS`; profile change is never a schema migration. |
| As-of query past compaction horizon returns silent partial result | As-of queries return `Result<View, AsOfBeyondRetention>`. Beyond the horizon, only snapshots remain; the API surfaces a typed error rather than fabricating a partial view. |

## Operational Guidance

1. Use this solution as the default checklist when designing new SQLite-backed
   operational stores.
2. Use `temporal-event-log` only for mechanical transaction/event/replay
   plumbing; keep domain snapshots, redaction, attempts, and compaction local to
   each store.
3. Keep the operator temporal diagnostics surface narrow: status, redacted event
   feed, correlation fragments, and replay/checksum checks only.
4. Treat Seed Directory accepted facts as the reference adopter for public
   accepted-fact stores: local event log is recovery/audit source, public API
   reads projections, and replay-check is operator diagnostics.


## Owned stream retirement tracker

Current status (2026-10-29): the reviewed v3 local profile is qualified at Node
`0ec8dbac` / Orbidocs `1b870593`; historical run05 keeps its narrower frozen gate. Storage owns
whole-stream sealing, generation fencing, bounded range reading, and physical
retirement; Memarium and audit owners supply classification, current admission,
holds and retention decisions. This adds no global minimum across arbitrary
stores: the P026 owner plans its exact cross-owner inventory through S029.
See [the staged P026 design](../../40-proposals/026-assessment-dependent-context.md).

| ID | Task | Status | Completion gate |
| --- | --- | --- | --- |
| S028-OS-001 | Freeze bounded owned-stream lifecycle | done | Typed generation/head/seal/range/receipt contracts; whole chains, explicit logical versus physical reclamation and no authority in identifiers. |
| S028-OS-002 | Implement JSONL owned-stream mechanics | done | Durable allocator outside retired streams, lazy sharded catalog, streaming verified ranges, exact seal/retire recovery, allocation-mode diagnostics and no retired replay/import resurrection. |
| S028-OS-003 | Qualify storage retention and failure boundaries | done | Reviewed v3 local macOS/APFS profile: successful native recovery/new write, actual block reclamation, reserved catalog and append-cost measurements, migration/old-reader refusal and renewed daemon cutover. Normal/-O loose/extracted agreement and 332 storage/cutover mutation refusals. Platform/power-loss/authority exclusions remain. |

### Accepted v3 recovery and cost correction (2026-10-29)

The approved successor local catalog records the committed byte extent with the
head sequence/hash and the last-record start. Normal append verifies that tail;
full replay, seal, retire and the one-time v2 migration verify the bounded chain.
A durable pending append permits adoption of one exact complete frame or truncation
of only its incomplete unacknowledged suffix after full committed-prefix verification.
Unregistered suffixes and corrupt committed prefixes refuse. Old v2 binaries refuse
v3; missing allocators are never recreated. Existing v2 seals remain unchanged;
no retroactive preallocation reclamation is claimed for them. Atomic no-replace publication prevents
an interrupted unpublished namespace initialization from blocking a fresh start.

Seal persists a reclamation intent before the APFS one-byte zero extension/truncation
sequence. Only that exact optional byte may be recovered. Measure allocated blocks,
not just logical length. The v3 qualifier requires successful post-ENOSPC replay and
another write without restart; injected short-write tests remain a separate class.

The new local profile physically reserves all 32/1024/4096 catalog streams. Its
160 MiB allocated-file ceiling includes 128 MiB of reservations at 4096 streams;
logical/catalog bounds remain 32/16 MiB. Five equal small append timings at 1/27/128/240
MiB each have a two-second ceiling; seal reduces a 16 MiB reservation to at most
64 KiB file blocks. These are frozen local measurements, not portable latency or
media-sanitization guarantees. The [clean v3 qualification](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage-v3/README.md)
now passes: 163 mapped component tests, 42 storage and 41 cutover mutation controls
in both modes/locations, 267.458 seconds total. Small append samples span
1.977–3.257 ms; physical seal allocation falls from 16 MiB to 4096 bytes with
identical content. The whole 4096-stream physical reservation fixture consumes
134,844,416 allocated file bytes and 593,920 catalog bytes; directory metadata is
excluded. Stage01 closes only within this local profile.

### Historical foundation and qualification checkpoints

Node's `storage-jsonl/README.md` records the local format-2 boundary: component
lifecycle, allocator/reopen, exact pending-append recovery, native allocation and
verified range tests exist. Memarium now binds its startup descriptor and protects
the retained source; production owner-authorized retirement is still absent.
Range discovery is bounded to 4096 directory entries; captured version-1 anchors
freeze sequence and byte extents and replay without later directory enumeration.
An allocator descriptor uses exact-byte CAS, with no domain semantics in storage.
At that historical checkpoint, S028-OS-003 remained partial for independent filesystem failure and catalog-cost
qualification; controlled component faults do not establish power-loss durability
or broad platform support. A unit receipt cannot close P026's cross-owner saga or
claim SQLite/media sanitization.


The 2026-10-29 owner-journal review requires the same bounded non-repairing reader
before owned append, seal, replay and retirement verification. The generic JSONL
reader's repair behavior is outside this owner boundary. Discovery must admit an
exact byte ceiling at complete sampled EOF and exclude only the final blank tail
from the anchored record prefix; earlier segment extents remain exact. A later
expected-head append detects concurrent source growth. These are integrity and
boundary corrections, not a broader storage or physical-durability qualification.


The corresponding reviewed Node profile now materializes verified envelopes in
one bounded pass, shared by record/range and owned lifecycle consumers. Tests prove
that append/seal/retirement refuse a torn tail without repair, and that blank tails
and exact byte budgets preserve anchored replay. Ordinary legacy/fresh restart and
prior-binary refusal have a separate v2 qualification; see
`node:docs/evidence/agent-runtime/2026-10-29-p026-012c-01-review/README.md`.
At that historical checkpoint, S028-OS-003 remained partial; these controlled faults do not establish power-loss,
malicious actor, whole-node startup or media sanitization guarantees.

### Local native qualification profile (2026-10-29 freeze)

S028-OS-003 uses `s028.owned-stream-qualification-profile.v1` in
`node:tools/acceptance/owned-streams/profile.json`, with its matrix and interpretation
in `node:tools/acceptance/owned-streams/README.md`. It supplements the component
fault tests with ordinary public-API worker processes, actual filesystem errors
and materialized catalog measurements. Freeze thresholds before collection.

The first profile is macOS: isolated 128 MiB APFS for exhaustion and the recorded
local filesystem for other failures and cost. Catalog cases use 32/1024/4096
materialized streams and five fresh-process reopens with warm filesystem caches.
Open/selected-read ceilings are two seconds; recorded I/O, file handles, logical
and allocated bytes have separate bounds in the profile. These are local acceptance
thresholds, not portable protocol latency laws. Process interruption does not prove
power-loss behavior. A host refusing the isolated filesystem probe leaves that gate
unqualified; component error injection cannot substitute for the native witness.

Completion requires the full mapped matrix, paired source/binary/feature pins,
observed cleanup and qualifier refusals normal/-O before/after extraction.
Production owner authorization, cross-owner S029 retirement, audit-unit retention,
private dispatch and broader platforms remain separate. No status is promoted by
this contract freeze alone.

### Native/cost collection checkpoint (2026-10-29)

The [storage witness](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage/README.md)
at clean Node `6fc81f7d` / Orbidocs `050d8d58` records nine public-API cases,
including real permission failure with persistent exact-plan retirement recovery,
process interruption, stale generation refusal and materialized catalog cost.
At 4096 streams it observes 13,824,311 logical file bytes, 20,324,352 allocated file
bytes, 2,801,664 catalog/index bytes, 4098 files and 12,306 directories. Five
fresh-process opens with warm caches peak below 0.765 ms; selected reads verify
one record in one segment. Directory/allocator metadata, whole-node startup and
portable latency are excluded from those file-byte/timing observations.

The full frozen profile still refuses `native-enospc-unqualified`: the host denied
the exact producer-created APFS image mount, and real ENOSPC/cleanup remains
unobserved. All mapped component/public-API gates before that refusal pass;
27 mutations reject normal/-O loose/extracted (108). Conditional native mutation
controls are explicitly unexecuted. At that historical checkpoint, S028-OS-003 remained partial; this checkpoint
does not close P026-012c-01, production retirement or power-loss qualification.

Correction to the earlier broad implementation claim: the post-success append
reconciliation still called the generic repair reader at Node `5d62641f`.
Node `fa2c56e7` replaces it with the existing bounded non-repairing verifier.
Historical evidence stays unchanged; the renewed ordinary-daemon witness has
the same source pair as the storage collection.

### Qualified native/cost closeout (2026-10-29, run 05)

Clean Node `4f8369ff` / Orbidocs `c85d213f` passes all 11 cases of the unchanged
local profile and the separately qualified paired-daemon Memarium bridge; see
[the complete storage report](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage/README.md).
Native preallocation refuses disk capacity and actual append ENOSPC reports code
28, preserves the acknowledged prefix and reopens without repair. The exact owned
APFS image detaches after all workers exit. Permission recovery and outstanding
process-kill probes remain software witnesses, not identified fsync interruptions
or power-loss tests.

At 4096 streams run 05 records 13,824,328 logical file bytes, 20,381,696 allocated
file bytes, 2,801,664 catalog/index bytes, 4098 files and 12,306 directories. Five
warm-cache fresh-process opens peak below 0.667 ms; selected reads verify one
record in one segment. File-block accounting excludes directory/allocator metadata;
portable latency, throughput, whole-node startup and domain audit-unit capacity do
not follow. All frozen limits pass without adjustment.

The versioned native verifier reuses unchanged v1 semantic gates and binds the
corrected successor producer. Run 04's oversized encoded fixture is retained as a
refusal, and run 03 keeps its original mount blocker. Concrete JSONL I/O errors now
retain numeric native causes at owned append instead of being flattened through
StorageWrite. Normal/-O loose/extracted results agree; 33 storage plus 41 renewed
cutover mutations per variant yield 296 refusals. The mapped 138 component tests,
six Agent adapter tests and scoped all-target Clippy pass.

This closes S028-OS-003 and stage 01 only. Higher owners still supply retention
floors, holds, S029 receipt coordination and exact retirement authority. Physical
SQLite/media sanitization, allocator rollback, malicious actors, Linux and release
readiness remain outside this measured profile. Legacy/history and frozen tools
remain protected; no cross-owner retirement operation is introduced.


## Local assessment audit consumer (2026-10-30)

S028 now supplies an optional exact encoded-record ceiling to the audit consumer.
It prepares and measures the full JSONL line, including predecessor hash/newline,
before pending append; bounded retries meter retained line bytes. Catalog v3 and
ordinary state/idempotency rules remain unchanged. Twenty-five local owned-stream
regressions and the P026 chained-capsule witness pass. This does not renew the
separately pinned native ENOSPC/APFS/power-loss qualification or imply physical erase.
The [P026 stage closeout](../../40-proposals/026-assessment-dependent-context.md#local-stages-0203-closeout-2026-10-30)
pins Node `da1d14a7` / Orbidocs `127843fb`, five ordinary cases and 172 separate
component checks with 70 controls per mode/location. The capability catalog is
unchanged: this composes existing owner ports and scheduling, and adds no generic
grant-bearing operation. Historical evidence, unknown coverage, models and release
scope remain separate.
