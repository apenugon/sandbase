# Dribbble API: 8 endpoints with pricing and code examples

Call 8 Dribbble endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`dribbble/jobs`](../models/dribbble/jobs.md) | List currently open design jobs on Dribbble with optional filtering by title, company, or location. | from $0.088355 per run, depending on parameters |
| [`dribbble/profile`](../models/dribbble/profile.md) | Fetch public account details, professional status, and listed skills for a specific Dribbble user handle. | from $0.005396 per run, depending on parameters |
| [`dribbble/search`](../models/dribbble/search.md) | Search Dribbble for designers and creative agencies using keywords, locations, categories, and budget criteria. | from $0.002084 to $0.008336 per run, depending on parameters |
| [`dribbble/services`](../models/dribbble/services.md) | List design and development services available on Dribbble with optional category filtering. | from $0.032688 per run, depending on parameters |
| [`dribbble/shots`](../models/dribbble/shots.md) | Search design shots on Dribbble using keywords to retrieve project previews, designer information, and engagement metrics. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`dribbble/showcase`](../models/dribbble/showcase.md) | List featured design shots from the Dribbble designer directory, optionally filtered by designer location. | from $0.162 per run, depending on parameters |
| [`dribbble/user-services`](../models/dribbble/user-services.md) | List all services offered by a specific Dribbble designer, including pricing text, turnaround times, and preview assets. Takes a designer… | from $0.008166 per run, depending on parameters |
| [`dribbble/user-shots`](../models/dribbble/user-shots.md) | Get recent shots from a Dribbble designer profile using their username or profile link. | from $0.028791 per run, depending on parameters |

## Quick start

[Preview `dribbble/jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dribbble%2Fjobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/jobs"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
