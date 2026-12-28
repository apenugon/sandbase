# Omio API: 1 endpoints with pricing and code examples

Call 1 Omio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`omio/search`](../models/omio/search.md) | Search multi-modal transit options across trains, buses, and flights using departure and arrival place identifiers and travel dates. | $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "omio/search", "departure_id": "376217", "arrival_id": "376946", "outbound_date": "2027-02-10"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
