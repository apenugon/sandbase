# Expedia API: 4 endpoints with pricing and code examples

Call 4 Expedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`expedia/car-rental`](../models/expedia/car-rental.md) | Search car rental quotes, vehicle categories, and vendor rates on Expedia using location keywords or car search URLs. | from $0.002084 to $0.01042 per run, depending on parameters |
| [`expedia/profile`](../models/expedia/profile.md) | Retrieve comprehensive hotel information, star classifications, guest review scores, and physical location data from an Expedia or… | from $0.002084 per run, depending on parameters |
| [`expedia/reviews`](../models/expedia/reviews.md) | List guest reviews, ratings, and stay details for a specific property using an Expedia or Hotels.com hotel URL. | from $0.002084 to $0.02084 per run, depending on parameters |
| [`expedia/search`](../models/expedia/search.md) | Search for hotels and accommodation listings on Expedia by destination keyword. Returns property details, nightly rates, total rates,… | from $0.002084 to $0.018756 per run, depending on parameters |

## Quick start

[Preview `expedia/car-rental` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=expedia%2Fcar-rental) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/car-rental", "keyword": "Las Vegas, Nevada, United States of America"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
