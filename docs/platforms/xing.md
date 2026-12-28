# XING API: 6 endpoints with pricing and code examples

Call 6 XING endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`xing/company`](../models/xing/company.md) | Look up company profile information on XING using a company slug or URL. Returns organization metadata such as industry, employee metrics,… | from $0.002084 per run, depending on parameters |
| [`xing/company-directory`](../models/xing/company-directory.md) | List curated company directory entries or industries from XING based on the chosen section. | from $0.017084 per run, depending on parameters |
| [`xing/company-posts`](../models/xing/company-posts.md) | List recent feed posts from a designated organization's XING profile page. Takes a company slug or page URL and returns post text,… | from $0.045 per run, depending on parameters |
| [`xing/job-detail`](../models/xing/job-detail.md) | Retrieves comprehensive information about a specific XING job posting using its URL. | from $0.002084 per run, depending on parameters |
| [`xing/jobs`](../models/xing/jobs.md) | Search job openings on XING by keywords, location, employment type, discipline, and salary thresholds. Returns detailed job posts with… | from $0.002084 to $0.01042 per run, depending on parameters |
| [`xing/profile`](../models/xing/profile.md) | Retrieve profile information or job posting details from XING using a target page link. | from $0.002084 per run, depending on parameters |

## Quick start

[Preview `xing/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xing%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/company", "company": "sap"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
