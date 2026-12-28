# Wellfound Company Jobs API: pricing, parameters and code examples

`wellfound/company-jobs` · data API · Wellfound · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wellfound.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wellfound%2Fcompany-jobs#inspect)

**Price:** $0.02 per call · **Modes:** async

List all open job positions at a specific company. Returns job listings with title, compensation, location, and job type.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wellfound%2Fcompany-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wellfound%2Fcompany-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wellfound/company-jobs", "company_slug": "stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wellfound/company-jobs', {'company_slug': 'stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wellfound/company-jobs", {
  "company_slug": "stripe"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "wellfound/company-jobs", sandbase.Params{
		"company_slug": "stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/wellfound/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_slug` | string | yes | Company slug (e.g., 'mixpanel', 'juniper-square')  |

## Details

Returns the open job listings for one company on Wellfound. You pass the company's Wellfound slug, such as `stripe`, and get back each job's title, job type, locations, remote flag, and compensation text.

### Use cases

- Track the open roles at a target employer and spot new postings over time.
- Build a list of engineering or product openings at a company you want to apply to.
- Compare hiring locations across a company's open positions.
- Feed a recruiting dashboard with the current job slugs and IDs for a set of startups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wellfound/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_slug": "stripe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_slug` | string | Yes | Company slug (e.g., 'mixpanel', 'juniper-square') |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "company": "Stripe",
    "jobs": [
      {
        "compensation": "",
        "id": "4956127",
        "jobType": "full_time",
        "locationNames": [
          "Toronto"
        ],
        "remote": false,
        "slug": "product-manager-terminal-payments",
        "title": "Product Manager, Terminal Payments"
      }
    ]
  },
  "status": "success"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.company` | Name of the company the jobs belong to. |
| `data.jobs[].id` | Identifier of the job listing, returned as a string. |
| `data.jobs[].title` | Job title as listed, for example `Product Manager, Terminal Payments`. |
| `data.jobs[].slug` | URL-style name of the job listing. |
| `data.jobs[].jobType` | Type of employment, for example `full_time`. |
| `data.jobs[].locationNames[]` | List of city names where the job is based. |
| `data.jobs[].remote` | Boolean that shows whether the job is marked as remote. |
| `data.jobs[].compensation` | Compensation text for the job. It can be an empty string when the listing shows no pay. |
| `status` | Result status of the call, `success` when it worked. |

### Notes

- Use the company's Wellfound slug for `company_slug`. It is the company name part of its Wellfound URL, in lowercase with hyphens, such as `juniper-square`.
- The `compensation` value is often empty, so do not rely on it being filled.
- To get details about the company itself, call [Wellfound Company Profile](/apis/wellfound/company-profile).
- To see which roles and startups are popular right now, try [Wellfound Trending Jobs](/apis/wellfound/trending-jobs) or [Wellfound Trending Startups](/apis/wellfound/trending-startups).

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wellfound/company-jobs.json`](../../../catalog/models/wellfound/company-jobs.json) · Store page: https://www.sandbase.ai/model/wellfound/company-jobs
