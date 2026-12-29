# P059 Provider Publication Result

Source schema: [`doc/schemas/p059-provider-publication-response.local.v1.schema.json`](../../schemas/p059-provider-publication-response.local.v1.schema.json)

Closed publication outcomes on the local operator route. Only a provider receipt yields confirmed. In v1, no-effect is terminal even with HTTP 503. Branch on status and never replay that CAS. Request validation and general host failures use the identity error contract.

## Fields

| Field | Required | Shape | Description |
|---|---|---|---|
## Field Semantics
