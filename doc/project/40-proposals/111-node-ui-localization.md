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
| `node:node-ui/src/security.rs` | The public flow has a CSRF cookie. There is no public session in which to store a language choice. |
| `node:node-ui/src/handlers/gateway.rs` and `ledger.rs` | Both define `parse_orc_amount_to_minor`. Both accept a comma or a point and reject `1 234,50`. They disagree on incomplete input such as `1.`. |
| `node:node-ui/templates/configuration/` | `participant_readiness.html` prints reason values directly. `error.html` displays the supplied `message`. |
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
   selector. List languages by their own names, "English", "Polski" and
   "Čeština", each with its own `lang` attribute and no national flag.

Before sign-in, keep an explicit choice in a separate host-only session
cookie, `orbiplex_node_ui_lang`, with `Path=/`, `HttpOnly`, `SameSite=Strict`
and `Secure` on HTTPS. Store only an admitted canonical tag. Assign no
identifier or authority. Keep CSRF state separate. Ignore malformed,
duplicate or unsupported cookies. Offer to carry the choice into the new
session at sign-in, then expire the cookie even if declined. Clear the
relevant preference on automatic selection. On logout or identity change
clear the old session choice and pre-login cookie. Keep participant and
operator choices separate.

For a missing message, try the chosen tag, its base language and finally
`en`, once each, within the same owner. For example, `pl-PL → pl → en`.
Keep the requested tag, selected UI language and actual source language
distinct. Set the document's `lang` and `Content-Language` from the rendered
language. Mark fallback passages with their own language where supported.
Do not store raw preference headers, attach them to a participant identity
or propagate them into protocol messages.

### 2. Resolve a message by meaning {#messages}

The input is an owner binding, a stable `namespace/name` key, typed
arguments and the selected locale. Return plain text or, for declared
[slots](#slots), ordered text and slot parts. Include the language used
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
    "privacy/read": "Przeczytaj {rules}.",
    "privacy/rules-link": "zasady prywatności",
    "messaging/unread": {
      "plural": "n",
      "forms": {
        "one": "{n} nieprzeczytana wiadomość",
        "few": "{n} nieprzeczytane wiadomości",
        "many": "{n} nieprzeczytanych wiadomości",
        "other": "Nieprzeczytane wiadomości: {n}"
      }
    }
  }
}
```

- The owner declares the exact argument names, types and bounds per key.
  Translate whole messages. Allow named placeholders in any order and
  bounded cardinal selection. Only a declared nonnegative integer count
  can serve as `plural`. Select from `forms` with the **source catalog's**
  pinned plural rules. Require all reachable forms plus `other`. Never
  borrow an individual branch from another language.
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
- In Polish and Czech, put a supplied name in a separate nominative label
  (`Odbiorca: {name}`, `Příjemce: {name}`). Use wording independent of the
  person's gender, such as "Prośba została przyjęta" or "Žádost byla
  přijata". Preserve the supplied spelling. Never infer gender or invent
  a declined form of a name, alias or organization.

Use the following integer fixtures for `messaging/unread`. The selection
depends on the whole number. For example, Polish uses `many` for 12 and
`few` for 22. An unavailable count stays unavailable.

| Catalog | 0 | 1 | 2 | 5 | 12 | 21 | 22 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `en` | other | one | other | other | other | other | other |
| `pl` | many | one | few | many | many | many | few |
| `cs` | other | one | few | other | other | other | other |

#### Host-rendered slots {#slots}

In `privacy/read` the host declares `rules` as a link to its own privacy
page with the plain-text label `privacy/rules-link`. Translate the entire
sentence, including punctuation. A translator can move the placeholder
anywhere in the sentence. Resolve the sentence and labels as one group.
Use a context-specific label when its grammatical case depends on the
sentence. A second slot kind, emphasis, wraps a declared text argument
or plain label in host-provided emphasis.

Validate exactly one occurrence of each required slot in every form.
Reject missing, repeated, nested, unknown or retyped slots. Only the host
chooses the element, destination, attributes and behavior. Render parts
in order through fixed template elements and escaped text nodes. Never
reparse an argument as a slot, join translated sentence fragments, mark a
translation as safe HTML or place rich output in an attribute. Require
separate plain text for attribute contexts.

#### Values and input {#values}

The host formats typed values in the resolved message group's language.
The field owner defines units, allowed signs, scale, precision and range.
Keep the currency code and full decision precision visible. Never convert
through binary floating point, silently round or let a translation supply
a currency, zone, sign or multiplier.

| Argument | Canonical value | Presentation |
| --- | --- | --- |
| `amount` | Integer minor units and currency code with an owner-defined scale | Show the full scale and code together. ORC uses two fractional digits. |
| `number` | Signed integer coefficient and decimal scale | Preserve significant trailing zeros. Decimal values never drive integer counts. |
| `date` | Calendar year, month and day | Keep a date without a time independent of the time zone. |
| `instant` | UTC instant plus an explicit display zone | Show local date, time, numeric offset and zone for decisions. Default to visible UTC if no zone was selected. Never derive a zone from language. |

Bind input to the host's field profile and the language used to render
that field. Show a localized example. Parse once into the owner's exact
type with checked arithmetic before review. Refuse ambiguous, malformed,
out-of-range or over-precision input locally. On a language switch,
reformat an already parsed value or retain the draft and its input
profile. Never reinterpret unconfirmed text under a new locale. Only the
reviewed canonical value may enter a command.

For V1 use ASCII digits. Accept ungrouped input or complete groups of
three after one to three leading digits. For Polish and Czech allow one
consistent space separator (U+0020, U+00A0 or U+202F) and a decimal comma.
For English use a decimal point and allow comma grouping only with the
decimal part present. Preserve the existing ORC shortcut for ungrouped
input with either decimal mark and one or two fractional digits. Require
digits on both sides of any decimal mark. Treat one to three digits
followed by a single comma or point and exactly three more digits as
ambiguous. For `1,234`, ask for `1234` if integral or separate whole and
fractional fields if decimal. Use those fields when editing any value
that would render ambiguously. Never try successive locales until one
parses.

Use explicit calendar fields or ISO `YYYY-MM-DD` on input. Resolve a local
time with a named zone using pinned offline zone rules. Reject gaps and
unknown zones. For repeated times require an explicit choice of a valid
offset before review.

**L02 value vectors.** Spaces between displayed digit groups below denote
U+00A0. The amount field supplies the currency separately.

| Input or fact | Expected result |
| --- | --- |
| `123450` minor ORC | Show `1,234.50 ORC` in English and `1 234,50 ORC` in Polish and Czech. Parse the numeric parts back to exactly `123450`, including all three supported space variants. |
| ORC input in either handler | `1.2` and `1,20` give `120`. Refuse `1.`, `.5`, `1,234`, `12 34,50`, `1,2.3`, `2.3456` and overflow, including whole units times 100. |
| Coefficient `1250`, scale `3` | Display `1.250` or `1,250` as appropriate. Separate whole and fractional inputs `1` and `250` preserve scale. Refuse the ambiguous single-field value and its use as a count. |
| Calendar input | Accept `2028-02-29` unchanged in every zone. Show `February 29, 2028`, `29 lutego 2028` or `29. února 2028`. Reject `2027-02-29` and `03/04/2026`. |
| `Europe/Warsaw` and `Europe/Prague` | Refuse `2026-03-29 02:30`. For `2026-10-25 02:30`, `+02:00` and `+01:00` select `00:30Z` and `01:30Z` respectively. Show distinct offsets on redisplay. |

#### Messages from other components {#component-messages}

Resolve each known daemon or module outcome by owner, contract revision,
code and validated arguments. Preserve the original code and state. Never
match English prose to decide the outcome or use a supplied string as a
host key. For an unknown code or free-form reason, show localized neutral
guidance. Show a permitted original detail separately under its component
name, bounded, privacy-checked and escaped. Mark known English details
with `lang="en"`, other declared languages with their validated tag and
unknown language with `lang=""`. Never promote a detail to a host decision,
action or instruction. Withhold details the current surface cannot show.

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
| Ambiguous amount or local time | Keep the unsent draft and ask for an unambiguous value or offset. Never submit a guessed interpretation. |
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
   expanded output. Compile and check a catalog once on admission. Keep
   the runtime to bounded lookup, selection and substitution.
3. Register `t` once per shared MiniJinja environment in the existing
   reload factory. For `{{ t("session/logout") }}`, use the current
   [render state](https://docs.rs/minijinja/latest/minijinja/struct.State.html)
   to access the host-bound locale and immutable catalog view. Never
   capture a user's preferences at registration or accept a module's
   binding from template arguments. Keep `t` plain. Use a host template
   for structured parts. Rust handlers map typed states to keys and
   arguments. Pass only required translated strings to existing JS helpers
   through admitted host markup. Use text nodes, preserve CSP and
   autoescaping, and keep machine-readable codes stable.
   Reuse the same source catalogs for [P052](052-tauri-hosted-node-ui.md)
   startup and recovery text without requiring the daemon to be reachable.
   Before login, use supported device preferences and the bundled default.
4. Share one checked decimal parser and formatter below the Gateway and
   Ledger handlers. Keep optionality, positivity and transaction limits
   with the field owner. Update both `amount_orc` examples and test both
   forms against L02. Reuse Node UI's `time` support and evaluate the
   workspace's `chrono-tz` for named zones. The scheduling code in
   `node:operator-extension-core/src/policy_artifacts.rs` distinguishes
   gaps and overlaps. Scheduling may advance to the next valid time.
   A participant's decision requires explicit disambiguation.
5. Inventory visible literals in templates, validation paths, aria labels,
   JS and native pages. Extend P098-001's inventory when available. Run
   checks in existing Node CI. Baseline legacy literals by surface and
   require explicit review for new exemptions. Do not copy notifications,
   messages, signed text or other authored content into the catalogs.
6. Exercise the ordinary end-to-end path before collecting qualification
   evidence. Reuse owner tests and record the precise screens, languages
   and clients exercised. Keep browser, native and linguistic review
   results separate.

### Rust reuse candidates {#rust-reuse}

Follow [Amelinium's catalog preparation](https://github.com/randomseed-io/amelinium/blob/main/src/amelinium/i18n.clj)
by separating preparation from selection. Its
[Polish pluralizer](https://github.com/randomseed-io/amelinium/blob/main/src/amelinium/i18n/pluralizers.clj)
can distinguish absent, zero and fractional input. Keep absence explicit
in the host. Its integer-valued test accepts `2.0`, while
[CLDR](https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html)
distinguishes visible fractional digits. Polish uses `few` for `2` and
`other` for `2.0`. Keep that distinction when evaluating future selectors.
Compare ICU4X [plural rules](https://docs.rs/icu_plurals/latest/icu_plurals/),
[decimal formatting](https://docs.rs/icu_decimal/latest/icu_decimal/) and
[date formatting](https://docs.rs/icu_datetime/latest/icu_datetime/) against
L02 with pinned local data. Input validation stays with the host.

If reviewed copy needs several grammatical selectors, compare the
[I18n-Inflector](https://github.com/siefca/i18n-inflector) combination of
gender and number with [MessageFormat 2 matchers](https://messageformat.unicode.org/docs/reference/matchers/)
in [Rust MF2](https://docs.rs/mf2-runtime/latest/mf2_runtime/) and
[Fluent term variants](https://projectfluent.org/fluent/guide/terms.html)
in [Fluent for Rust](https://docs.rs/fluent-bundle/latest/fluent_bundle/).
Both approaches select authored forms. V1 admits only the closed data
above. Require a separate decision to expand it. In particular, keep
exact amounts outside [FluentNumber](https://docs.rs/fluent-bundle/latest/fluent_bundle/types/struct.FluentNumber.html),
which stores an `f64`. These are evaluation candidates only.

## Next Actions

Freeze the message and locale vectors first. Localize the existing welcome
action, session controls and one Agora view before expanding to P098.
The pure P098-002a engineering slice stays independent. P098-002b consumes
the selection contract and P098-003 consumes the working renderer. Legacy
migration, optional catalogs and standalone desktop pages can follow.

## Implementation Tracker {#tracker}

| ID | Status | Depends on | Deliverable and gate |
| --- | --- | --- | --- |
| P111-001 | todo | — | Freeze owner, locale, catalog, typed value, input, slot and fallback contracts. Evaluate offline reuse. Implement pure lookup, parsing and formatting with shared refusal vectors. Pass L01–03. |
| P111-002 | todo | P111-001 | Deliver the pre-login selector, session choice, shared helper, host and Agora lookup, HTMX, script recovery text and a host-rendered slot. Add CI checks for the migrated slice. Pass L04–06 and L09 before P098-003 consumes it. |
| P111-003 | todo | P111-002 | Migrate remaining surfaces incrementally. Use the same L02 vectors in Gateway and Ledger. Cover configuration errors and participant readiness under L11. Track outstanding literals by surface. Apply L04–06 and L09 to every newly claimed surface. |
| P111-004 | todo | P111-002, S019 package contract | Admit optional package catalogs and negotiate module language on both proxy paths. Pass L07 without changing admission rights. |
| P111-005 | deferred | P111-004, P076-043, P076-BRAND-001 | Admit federation supplements and verify welcome fallback independently. Pass L08. Existing host and welcome rendering must work without supplements. |
| P111-006 | deferred | P111-002, P052 native host contract | Reuse the built-in subset for native-only startup and recovery. Pass L10. |

## Acceptance Criteria {#acceptance}

| ID | Observable result |
| --- | --- |
| L01 | An explicit Czech choice wins over Polish browser preferences. In automatic mode test ordered and tied quality values, zero quality, wildcard, malformed and oversized input. Resolve a missing regional key via `pl-PL → pl → en`. An unsupported explicit change leaves the prior choice intact. |
| L02 | Match the [integer fixtures](#messages) and [value vectors](#values) offline in all three languages. With the Polish message absent, 22 selects English `other`. Reject missing forms and invalid types. Preserve minor units, scale and UTC instants across language changes. No ambiguous draft produces a command. |
| L03 | Reject duplicate keys, invalid tags, unknown parameters, executable expressions and oversized expansion. Reorder [link and emphasis slots](#slots) while preserving the host target and translated label. Reject slot removal, duplication, nesting, type substitution and markup. Render hostile text literally with exactly one escaping pass. |
| L04 | On welcome verify English, Polski and Čeština with matching `lang` and no flags. Check the tag-only cookie, CSRF refusal, automatic mode, invalid cookie and sign-in with and without carry-over. Verify Continue, settings, logout, an Agora opinion form and a validation error. Exercise a page, HTMX, keyboard, accessible labels and long strings in browser and desktop WebView. Preserve submitted record language and reviewed bytes. |
| L05 | Render two simultaneous sessions in different languages through the same environment. Switch one while a fragment is in flight, then log out and change identity. No stale fragment, preference, private label or argument crosses contexts. An ordinary no-JS page remains usable and a protected shell remains data-free. |
| L06 | Remove one decision string or a required link label. Show the complete marked fallback group or disable the action. Have speakers of each language review recipient, visibility, cost, refusal and pending/unknown meanings. In Polish and Czech verify nominative labels, unchanged names and gender-neutral wording with a name, an alias and an organization. Switching language sends no command and preserves permitted drafts. |
| L07 | Admit two packages with the same local key. Verify isolation, digest failure, path confinement, host override refusal and reinstall invalidation. Exercise both HTTP and module-channel `server-html` with a different supported response language. Check the wrapper language and passive admission. A capable module receives just the selected tag. A legacy module receives no preference list. |
| L08 | Use two federations sharing a slug. Switch roots, retire a digest and disable the package. No term carries over. Check a translated component label, untouched consent text and the optional tagline's exact, base, declared-default and absent cases. |
| L09 | Break a required key, placeholder or plural form in a migrated language and introduce an unreviewed literal. CI fails each mutation. A complete reviewed catalog passes without network or model access. Report legacy gaps separately. |
| L10 | With Node UI stopped, the desktop displays localized startup and recovery instructions from the bundled subset. Once connected, the proxied UI follows its own session choice. |
| L11 | Exercise [component messages](#component-messages) with a known readiness code, an unknown reason and a free-form error. Translate the known code even if its prose changes. Show a permitted English detail with its source and `lang="en"`. Test unknown language, escaped markup and withheld private detail. No supplied text can grant permission or change an outcome. |
