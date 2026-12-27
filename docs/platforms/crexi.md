# Crexi API: 2 endpoints with pricing and code examples

Call 2 Crexi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`crexi/property-detail`](../models/crexi/property-detail.md) | Retrieve comprehensive listing details, pricing, location data, and property attributes for a specific commercial listing on Crexi using… | from $0.002084 per run, depending on parameters |
| [`crexi/search`](../models/crexi/search.md) | Search Crexi commercial real estate listings by location, keyword, property type, or price range. Returns property details including… | from $0.002084 to $0.01042 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crexi/property-detail", "url": "https://www.crexi.com/properties/2592583"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
