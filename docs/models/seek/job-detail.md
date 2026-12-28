# SEEK Job Details API: pricing, parameters and code examples

`seek/job-detail` · data API · SEEK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/seek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=seek%2Fjob-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up detailed information for a single job posting on SEEK, Jobstreet, or JobsDB using its URL or job ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fjob-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fjob-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/job-detail", "url": "https://www.seek.com.au/job/96579700"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('seek/job-detail', {'url': 'https://www.seek.com.au/job/96579700'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("seek/job-detail", {
  "url": "https://www.seek.com.au/job/96579700"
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
	result, err := c.Run(ctx, "seek/job-detail", sandbase.Params{
		"url": "https://www.seek.com.au/job/96579700",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/seek/job-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Job link on any of the eight SEEK, Jobstreet or JobsDB sites, such as https://www.seek.com.au/job/96579700, or just the job number, which is the id from search.  |
| `country` | string |  | Selects the job market using the full lowercase country name. Allowed values are australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore, and thailand. NZ is not read as New Zealand;…  |

## Details

This endpoint returns full job post data, including the job title, text description, compensation, application link, and posting dates. It accepts a job link or numeric job identifier along with an optional country selection. Output covers job postings across SEEK, Jobstreet, and JobsDB regional networks.

### Use cases

- Extract full job descriptions and requirement highlights for role analysis.
- Check expiration status and application deadlines for active job postings.
- Collect employer details and compensation text across regional job boards.
- Direct job seekers to external application links using verified job listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/seek/job-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.seek.com.au/job/96579700"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Job link on any of the eight SEEK, Jobstreet or JobsDB sites, such as https://www.seek.com.au/job/96579700, or just the job number, which is the id from search. |
| `country` | string | No | Selects the job market using the full lowercase country name. Allowed values are australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore, and thailand. NZ is not read as New Zealand; record new zealand. Results for markets other than Australia and New Zealand may be incomplete. Rows carry no country field, so check location and the job link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "job_detail",
  "platform": "seek",
  "results": {
    "advertiser_id": "35874096",
    "apply_url": "https://au.seek.com/job/96579700/apply",
    "category": "Engineering - Software (Information & Communication Technology)",
    "company_id": "171409234096775",
    "company_name": "One Playground",
    "employment_type": "Full time",
    "expires_at": "2027-01-20T12:59:59+00:00",
    "highlights": [
      "Build software and integrations that make a real impact across our clubs"
    ],
    "id": "96579700",
    "is_expired": false,
    "is_verified": true,
    "location": "Sydney NSW",
    "platform": "seek",
    "posted_at": "2026-12-21T02:35:02+00:00",
    "salary": "Competitive salary package + bonuses",
    "text": "ONE PLAYGROUND PHILOSOPHY: “GREAT HUMANS”.\nWe are driven by our core values including “One Team” of “Great Humans” who “Master their Craft” and of course “Do...",
    "title": "Software Engineer (In Club Technology)",
    "url": "https://au.seek.com/job/96579700?tracking=SHR-WEB-SharedJob-anz-1"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the job listing. |
| `results.company_name` | The name of the hiring organization. |
| `results.location` | The geographic location or city associated with the role. |
| `results.employment_type` | The work arrangement type, such as full time. |
| `results.salary` | The compensation details as displayed in the posting. |
| `results.highlights[]` | A key point or summary highlight listed for the job. |
| `results.text` | The complete text of the job description. |
| `results.apply_url` | The direct web link for job applications. |
| `results.expires_at` | The timestamp indicating when the job listing expires. |
| `results.is_expired` | A boolean flag indicating whether the listing has ended. |

### Notes

- The url parameter accepts either a full job URL or just the numeric job identifier.
- The country parameter requires full lowercase country names, such as australia or new zealand, rather than country codes.
- Response records do not include an explicit country field, requiring market verification through the location text or listing URL.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/seek/job-detail.json`](../../../catalog/models/seek/job-detail.json) · Store page: https://www.sandbase.ai/model/seek/job-detail
