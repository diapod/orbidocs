# Proposal 111: Node UI Localization

Status: **Proposed (Draft)**. Date: **2026-12-15**.

Based on:

- [Challenge 098: Coherent Participant Experience](../10-challenges/098-coherent-participant-experience.md)
- [Core Values: Diversity Within the Boundaries of Dignity](../../normative/30-core-values/en/CORE-VALUES.en.md#diversity-within-the-boundaries-of-dignity)
  and the [Vision](../../normative/20-vision/en/VISION.en.md)
- [P098: Alpha UI](098-alpha-ui.md),
  [P095: Interaction Layer](095-node-ui-interaction-layer.md) and
  [S001: Node UI](../60-solutions/001-node-ui/001-node-ui.md)
- [P085: Operator-Sovereign Extensibility](085-operator-sovereign-extensibility-and-experiment-packages.md)
  and [S019: Middleware](../60-solutions/019-middleware/019-middleware.md)

## Executive Summary

Let a participant choose English, Polish or Czech and carry that choice
from a full page to its HTMX fragments, validation messages and accessible
controls. Use one Node UI resolver for the host and Agora. Packages and
federations may supply additional text within their own scopes.

The first delivery covers a small working path before new Alpha screens
multiply. Existing screens migrate incrementally. This draft registers
no schema, changes no runtime and claims no completed translation.

## Context and Problem Statement

A participant who switches languages while reviewing a publication must
still see the same author, audience, proposed content and consequences.
A button can say "Publish", "Opublikuj" or "Zveřejnit". The operation,
reviewed bytes and authorization must stay identical.

**Source baseline.** Inspection of Node `0380d211a` found these seams:

| Owner | Existing behavior |
| --- | --- |
| `node:node-ui/src/main.rs` | One MiniJinja environment loads Node UI and Agora templates. The user, wizard, operator and configuration base templates declare English. |
| `node:node-ui/src/handlers/notifications.rs`, `node:agora-ui/src/agora.rs`, `node:node-ui/static/orbiplex-privacy.js` | English page titles, validation errors and client-side recovery instructions also originate outside templates. |
| `node:node-ui/src/handlers/ui_surfaces.rs` | The HTTP and module-channel proxies allow language headers. Forwarding a browser preference supplies no catalog or host selection policy. |
| `node:node-desktop/src/main.rs` | Desktop reuses Node UI and also renders standalone startup and recovery pages. |

P098 already sketches localized navigation. This review found no common
host resolver that implements its fallback. Inquirium response language,
Agora record language, authored content, signed normative texts and the
documentation site each have separate owners. A UI choice changes none
of them. Localized controls may offer a document's published languages
without substituting a translation for a verified original.

## Proposed Model and Decisions

### 1. Select the language once per request {#selection}

Node UI owns a pure selection function over an admitted language set,
an explicit choice for this UI session and a bounded browser preference.
V1 ships `en`, `pl` and `cs`. Accept canonical BCP 47 language tags and
optional regional variants in the supported profile. Reject duplicate
canonical catalog tags. Never construct a file path from a request.

1. Prefer the user's supported explicit choice. Offer an automatic mode
   that clears it. Reuse the current surface's same-origin and CSRF
   checks for the language form. An invalid choice preserves
   the last valid choice. Offer the selector on the public welcome page
   through its own protected form, without requiring an operator session.
2. Otherwise consider supported `Accept-Language` ranges in descending
   positive quality, preserving wire order on ties. Try exact then base
   for each before moving to the next. Honor explicit exclusions. Ignore
   malformed ranges. Discard an oversized header as a whole. Treat a
   wildcard as no specific preference.
3. If negotiation fails, show the English recovery default with a visible
   selector. Keep a pre-login choice in the public session. Offer to carry
   it into the new session on sign-in. Clear session choices on logout or
   identity change. Keep participant and operator choices separate.

For a missing message, try the chosen tag, its base language and finally
`en`, once each, within the same owner. For example, `pl-PL → pl → en`.
Keep the requested tag, selected UI language and actual source language
distinct. Set the document's `lang` and `Content-Language` from the rendered
language. Mark fallback passages with their own language where supported.
Do not store raw preference headers, attach them to a participant identity
or propagate them into protocol messages.

### 2. Resolve a message by meaning {#messages}

The input is an owner binding, a stable `namespace/name` key, typed
arguments and the selected locale. Return plain text, the language used
and a bounded fallback reason. Keep source diagnostics operator-only.
A message key is independent of the wording, URL, menu position and
operation ID. Keep the key stable across wording changes. Give changed
semantics a new key.

Example Polish catalog fragment, illustrative pending P111-001:

```json
{
  "locale": "pl",
  "messages": {
    "navigation/settings": "Ustawienia",
    "session/logout": "Wyloguj się",
    "whisper/rumors": "Pogłoski",
    "messaging/send": "Wyślij",
    "messaging/unread": {
      "count": "n",
      "one": "{n} nieprzeczytana wiadomość",
      "few": "{n} nieprzeczytane wiadomości",
      "many": "{n} nieprzeczytanych wiadomości",
      "other": "Nieprzeczytane wiadomości: {n}"
    }
  }
}
```

- The owner declares the exact argument names, types and bounds per key.
  Translate whole messages. Allow named placeholders in any order and
  bounded cardinal selection over nonnegative integers. Select forms
  with the **source catalog's** pinned plural rules. Require all reachable
  forms plus `other`. Never borrow an individual branch from another language.
- Reject duplicate keys, mismatched placeholders, template expressions,
  markup and executable fields at admission. Insert values once as data.
  Escape the result at the output boundary, including attributes. Catalog
  text cannot select a route, an HTML attribute name, a script or an action.
- Group safety-critical copy for one decision, including scope, amount,
  recipient, consequences and buttons. Resolve the whole group in one
  language or offer a clearly marked complete English group. If even
  that is incomplete, refuse the consequential action and retain a
  built-in safe way back. Never turn an unknown outcome into success,
  a refusal into permission or an absent total into zero.

Use the following integer fixtures for `messaging/unread`. The selection
depends on the whole number. For example, Polish uses `many` for 12 and
`few` for 22. An unavailable count stays unavailable.

| Catalog | 0 | 1 | 2 | 5 | 12 | 21 | 22 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `en` | other | one | other | other | other | other | other |
| `pl` | many | one | few | many | many | many | few |
| `cs` | other | one | few | other | other | other | other |

### 3. Admit contributions without transferring authority {#ownership}

Resolve ownership **before** language. A shared spelling never grants
access to another source's messages. Apply the same fallback algorithm
to each authorized set of labels, with the following boundaries.

| Source | Allowed contribution | Boundary |
| --- | --- | --- |
| Host and built-in Agora | Shared controls and domain-owned keys in the bundled catalog | Reserve host trust, consent, cost, privacy, warnings and recovery text. Only shipped, reviewed translations can supply it. |
| Operator layout | P098's proposed language maps for editable category labels and descriptions | Use the active [P091](091-file-backed-configuration-and-explainable-composition.md) projection. For each candidate language prefer the admitted override, then the bundled value. Keep private labels behind their presentation guard. |
| Middleware | Messages within its own admitted package and surface | Bind the complete P098 identity. Reject cross-owner references even when a host key is missing. |
| Federation | Supplementary vocabulary for its own components or explicitly designated descriptive slots | Require a local opt-in and a verified active federation binding. A slug or a package signature alone grants no right to replace host text. |

**Packages.** Reuse the S019 package manifest, integrity checks and
`UiSurfaceRegistry`. Propose an optional closed resource list in the
next compatible manifest revision. Bind each locale, relative resource
path and digest to the admitted package, surface, content digest,
admission generation, contract revision and selected instance. Include
catalog bytes in package integrity checks. Reject path escapes, unknown
bindings, collisions and excess work before activation. Packages without
catalogs remain eligible under existing admission rules. Disable stale
bindings on removal, rollback or reinstall, even for identical bytes.
[P085](085-operator-sovereign-extensibility-and-experiment-packages.md#ui-catalogs)
covers the experiment-package boundary.

For `host-mediated` surfaces expose a lookup scoped to that contribution.
For `server-html` the module owns its wording. On both proxy paths strip
the raw browser list. Supply only the selected tag to admitted modules
that declare language support. Omit the header otherwise. This changes
the proxy contract for legacy modules. Check both transports with a
module that previously negotiated language from browser preferences.
Use a validated `Content-Language` to identify a module fallback in the
host wrapper. Keep undeclared language support unknown. Preserve passive
admission and isolation. Never rewrite a module's HTML to translate it
or render it as a host template.

**Federations.** Start with a locally admitted catalog package bound to
the verified federation lineage and active revision. A federation-specific
component may use [P076-043](076-federation-identity-and-network-selector.md#federation-component-extensions)
to pin a catalog digest. Reuse local installation and activation. No
automatic download, module enablement or new root field follows. Recheck
the binding on a root change and drop it on a federation switch. A
package-supplied term can fill only an explicitly delegated slot.

Keep the [P102 welcome text](102-community-brand-and-naming-layers.md#101-federation-presentation-from-root-configuration)
under [P076-BRAND-001](076-federation-identity-and-network-selector.md#federation-presentation-metadata-planned).
For each optional field use the exact locale, base, declared federation
default, then omit. Preserve the signed name and wording. Missing branding
never triggers translation by a model or substitution from a UI package.

### 4. Keep language changes presentation-only {#presentation}

Bind a render to its session, current presentation generation, locale
and admitted catalog revision. Cache immutable catalogs separately from
personalized output. Never set a process-global current locale. Use the
[P095](095-node-ui-interaction-layer.md) lifecycle for late HTMX responses,
SSE updates, dialog content and native restoration. Discard stale output
and re-render from authorized state without replaying a command. Keep
private labels and arguments out of public shells, shared caches, URLs
and logs. Preserve drafts where allowed. If navigation would discard an
edit, obtain a decision before switching. Privacy invalidation still wins.

## Trade-offs

- One server-side resolver keeps browser and WebView copy aligned. A
  native page shown before the UI starts needs a small bundled subset.
- Stable keys and checked arguments cost editorial work. They allow a
  wording change without updating behavior, test selectors or signatures.
- Session-only choices avoid a new preference store. Participants may
  have to select their language again on a shared device after logout.
- Fallback keeps a partial catalog usable. Report fallback separately
  from reviewed coverage so it cannot hide untranslated screens.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| Missing ordinary text even in English | Render a bounded neutral host message. Mark the key missing in restricted diagnostics. Never expose a raw key, stack trace or private value as user guidance. |
| Invalid catalog or changed bytes | Reject the affected contribution atomically. Use a still-authorized prior revision or bundled defaults. An invalid built-in bundle fails the build. |
| Stale or revoked contribution | Invalidate lookup and pending views. Restore host-owned labels without reopening a private surface. |
| Unrecognized outcome or broken decision group | Show the safe unavailable state. Keep user drafts under the existing owner and offer no inferred retry. |
| Expanded text obscures the consequence | Reflow the control, retain an accessible name and block release of the affected screen until the full decision is legible. |

## Open Questions

1. Which existing preference owner could persist an explicit choice
   across logins without sharing it with another participant?
2. Which translation review process should qualify additional languages
   for consequential actions? Start with human review of decision text
   in English, Polish and Czech under L06.

## Implementation Recommendations

1. Start with `node:docs/development/reuse-index.v1.json` and the owning
   modules. Compare `node:inquirium-core/src/lib.rs::canonicalize_locale`
   and Agora's `is_bcp47_subset` against the same vectors. Share compatible
   parsing below both consumers. Preserve their separate admission rules.
   Do not import model execution into UI to parse a tag.
2. Use a pure resolver over immutable, validated values. Freeze bounds for
   header bytes and ranges, catalogs, keys, message bytes, arguments and
   expanded output. Reuse a tested offline plural implementation if it
   satisfies the fixed vectors. Avoid a general expression interpreter.
3. Register a request-scoped helper such as `{{ t("session/logout") }}`
   through the existing MiniJinja environment. Rust handlers map typed
   states to keys and arguments. Pass only required translated strings
   to existing JS helpers through admitted host markup. Use text nodes,
   preserve CSP and autoescaping, and keep machine-readable codes stable.
   Reuse the same source catalogs for [P052](052-tauri-hosted-node-ui.md)
   startup and recovery text without requiring the daemon to be reachable.
   Before login, use supported device preferences and the bundled default.
4. Inventory visible literals in templates, validation paths, aria labels,
   JS and native pages. Extend P098-001's inventory when available. Run
   checks in existing Node CI. Baseline legacy literals by surface and
   require explicit review for new exemptions. Do not copy notifications,
   messages, signed text or other authored content into the catalogs.
5. Exercise the ordinary end-to-end path before collecting qualification
   evidence. Reuse owner tests and record the precise screens, languages
   and clients exercised. Keep browser, native and linguistic review
   results separate.

## Next Actions

Freeze the message and locale vectors first. Localize the existing welcome
action, session controls and one Agora view before expanding to P098.
The pure P098-002a engineering slice stays independent. P098-002b consumes
the selection contract and P098-003 consumes the working renderer. Legacy
migration, optional catalogs and standalone desktop pages can follow.

## Implementation Tracker {#tracker}

| ID | Status | Depends on | Deliverable and gate |
| --- | --- | --- | --- |
| P111-001 | todo | — | Freeze the owner, catalog, argument and fallback contracts. Implement bounded pure lookup and shared refusal vectors. Pass L01–03. |
| P111-002 | todo | P111-001 | Deliver session choice, host and Agora lookup, HTMX and script recovery text. Add CI checks for the migrated slice. Pass L04–06 and L09 before P098-003 consumes it. |
| P111-003 | todo | P111-002 | Migrate remaining participant, operator and configuration surfaces incrementally. Track outstanding literals by surface. Apply L04–06 and L09 to every newly claimed surface. |
| P111-004 | todo | P111-002, S019 package contract | Admit optional package catalogs and negotiate module language on both proxy paths. Pass L07 without changing admission rights. |
| P111-005 | deferred | P111-004, P076-043, P076-BRAND-001 | Admit federation supplements and verify welcome fallback independently. Pass L08. Existing host and welcome rendering must work without supplements. |
| P111-006 | deferred | P111-002, P052 native host contract | Reuse the built-in subset for native-only startup and recovery. Pass L10. |

## Acceptance Criteria {#acceptance}

| ID | Observable result |
| --- | --- |
| L01 | An explicit Czech choice wins over Polish browser preferences. In automatic mode test ordered and tied quality values, zero quality, wildcard, malformed and oversized input. Resolve a missing regional key via `pl-PL → pl → en`. An unsupported explicit change leaves the prior choice intact. |
| L02 | Match the [integer fixtures](#messages) in all three languages. When the entire Polish message is absent, 22 selects English `other`. Reject missing required forms and invalid argument types. |
| L03 | Reject duplicate keys, invalid tags, unknown parameters, executable expressions and oversized expansion. Render hostile argument text literally with exactly one escaping pass. Never substitute identifiers, URLs or submitted values. |
| L04 | Switch language from the welcome screen. Verify the localized Continue action, settings, logout, one Agora opinion form and a validation error. Check a full page, HTMX update, keyboard navigation, accessible labels, long strings and a browser plus desktop WebView. Confirm the submitted record language and reviewed bytes stay unchanged. |
| L05 | Run two simultaneous sessions with different languages. Switch one while a fragment is in flight, then log out and change identity. No stale fragment, raw preference list, private label or argument crosses contexts. An ordinary no-JS page remains usable and a protected shell remains data-free. |
| L06 | Remove one decision string. Show the complete marked fallback group or disable the action. Verify recipient, visibility, cost, refusal and pending/unknown meanings with speakers of each language. Changing language sends no domain command and loses no approved draft state. |
| L07 | Admit two packages with the same local key. Verify isolation, digest failure, path confinement, host override refusal and reinstall invalidation. Exercise both HTTP and module-channel `server-html` with a different supported response language. Check the wrapper language and passive admission. A capable module receives just the selected tag. A legacy module receives no preference list. |
| L08 | Use two federations sharing a slug. Switch roots, retire a digest and disable the package. No term carries over. Check a translated component label, untouched consent text and the optional tagline's exact, base, declared-default and absent cases. |
| L09 | Break a required key, placeholder or plural form in a migrated language and introduce an unreviewed literal. CI fails each mutation. A complete reviewed catalog passes without network or model access. Report legacy gaps separately. |
| L10 | With Node UI stopped, the desktop displays localized startup and recovery instructions from the bundled subset. Once connected, the proxied UI follows its own session choice. |
