# Upwork API: 3 endpoints with pricing and code examples

Call 3 Upwork endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`upwork/freelancers`](../models/upwork/freelancers.md) | Search Upwork freelancer profiles by keyword, continent, and rating status. Returns profile summaries, hourly rates, skills, earnings, and… | from $0.002084 to $0.04168 per run, depending on parameters |
| [`upwork/job-detail`](../models/upwork/job-detail.md) | Get detailed information about a single public Upwork job posting using its URL or job ID. | from $0.001188 per run, depending on parameters |
| [`upwork/jobs`](../models/upwork/jobs.md) | Search Upwork job postings by keyword, with up to 25 fresh listings per request. | about $0.007 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upwork/freelancers", "keyword": "web scraping"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
