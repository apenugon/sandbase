# Indeed API: 2 endpoints with pricing and code examples

Call 2 Indeed endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`indeed/company-profile`](../models/indeed/company-profile.md) | Get a comprehensive company profile including overview, employee reviews, ratings by category, salary data by role, interview information,… | $0.01 per call |
| [`indeed/jobs`](../models/indeed/jobs.md) | Search Indeed job listings by keyword and location, with title, company, location, salary, job type and posting date. | $0.01 per call |

## Quick start

[Preview `indeed/company-profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=indeed%2Fcompany-profile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "indeed/company-profile", "company": "stripe"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
