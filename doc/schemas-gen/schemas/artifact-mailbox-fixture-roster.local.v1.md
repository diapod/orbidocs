# Isolated Matrix Mailbox Signer Roster

Source schema: [`doc/schemas/artifact-mailbox-fixture-roster.local.v1.schema.json`](../../schemas/artifact-mailbox-fixture-roster.local.v1.schema.json)

Private, root-signed roster for an explicitly pinned isolated S023 test profile. Admission also requires the local device pin, the active federation root, exact route and current bounded time.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
| [`schema`](#field-schema) | `yes` | const: `artifact-mailbox-fixture-roster.local.v1` |  |
| [`federation/id`](#field-federation-id) | `yes` | string | Federation selector of the independently admitted isolated root. |
| [`root/version`](#field-root-version) | `yes` | integer | Version of that active root pack. |
| [`root/sha256`](#field-root-sha256) | `yes` | string | Digest of the exact active root pack bytes. |
| [`issuer/subject`](#field-issuer-subject) | `yes` | string | Sovereign subject selected independently in the local fixture admission. |
| [`not-before`](#field-not-before) | `yes` | ref: `#/$defs/timestamp` |  |
| [`not-after`](#field-not-after) | `yes` | ref: `#/$defs/timestamp` |  |
| [`nodes`](#field-nodes) | `yes` | array | One unique legacy node address and one unique composite signer per node. |
| [`routes`](#field-routes) | `yes` | array | Directed mailbox routes between roster members. |
| [`signatures`](#field-signatures) | `yes` | array | Ed25519 signatures satisfying the selected sovereign subject custody rule. |

## Definitions

| Definition | Shape | Description |
|---|---|---|
| [`timestamp`](#def-timestamp) | string | Whole-second UTC RFC 3339 instant. |
| [`node-address`](#def-node-address) | string |  |
| [`node`](#def-node) | object |  |
| [`route`](#def-route) | object |  |
| [`signature`](#def-signature) | object |  |
## Field Semantics

<a id="field-schema"></a>
## `schema`

- Required: `yes`
- Shape: const: `artifact-mailbox-fixture-roster.local.v1`

<a id="field-federation-id"></a>
## `federation/id`

- Required: `yes`
- Shape: string

Federation selector of the independently admitted isolated root.

<a id="field-root-version"></a>
## `root/version`

- Required: `yes`
- Shape: integer

Version of that active root pack.

<a id="field-root-sha256"></a>
## `root/sha256`

- Required: `yes`
- Shape: string

Digest of the exact active root pack bytes.

<a id="field-issuer-subject"></a>
## `issuer/subject`

- Required: `yes`
- Shape: string

Sovereign subject selected independently in the local fixture admission.

<a id="field-not-before"></a>
## `not-before`

- Required: `yes`
- Shape: ref: `#/$defs/timestamp`

<a id="field-not-after"></a>
## `not-after`

- Required: `yes`
- Shape: ref: `#/$defs/timestamp`

<a id="field-nodes"></a>
## `nodes`

- Required: `yes`
- Shape: array

One unique legacy node address and one unique composite signer per node.

<a id="field-routes"></a>
## `routes`

- Required: `yes`
- Shape: array

Directed mailbox routes between roster members.

<a id="field-signatures"></a>
## `signatures`

- Required: `yes`
- Shape: array

Ed25519 signatures satisfying the selected sovereign subject custody rule.

## Definition Semantics

<a id="def-timestamp"></a>
## `$defs.timestamp`

- Shape: string

Whole-second UTC RFC 3339 instant.

<a id="def-node-address"></a>
## `$defs.node-address`

- Shape: string

<a id="def-node"></a>
## `$defs.node`

- Shape: object

<a id="def-route"></a>
## `$defs.route`

- Shape: object

<a id="def-signature"></a>
## `$defs.signature`

- Shape: object
