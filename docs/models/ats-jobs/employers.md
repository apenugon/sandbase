# ATS Job Boards Employer Directory API: pricing, parameters and code examples

`ats-jobs/employers` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Femployers#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List well-known employers alongside their career board URLs, applicant tracking systems, industry categories, and headquarters countries. Filter by hiring platform, industry category, or keyword.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=50 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Femployers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Femployers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/employers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/employers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/employers", {});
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
	result, err := c.Run(ctx, "ats-jobs/employers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/employers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. default `50`; range 1–50 |
| `keyword` | string |  | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name.  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |

## Details

This endpoint returns a directory of companies with public career boards across Greenhouse, Lever, Ashby, and Workable. Results include the employer name, ATS provider, industry classification, headquarters country, and direct board link. Requests can filter by ATS provider, industry category, name keyword, and record limit.

### Use cases

- Identify which applicant tracking system a target tech company uses for recruitment.
- Build a curated list of career site URLs for companies in specific industries like AI or fintech.
- Find company slugs needed to query job listings and departmental openings on other endpoints.
- Monitor industry hiring hubs by gathering public job board links for employers based in specific regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/employers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |
| `category` | string | No | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech, saas_dev and biotech_autonomy. |
| `keyword` | string | No | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "employers",
  "count": 44,
  "platform": "ats_jobs",
  "results": [
    {
      "ats": "greenhouse",
      "board_url": "https://boards.greenhouse.io/anthropic",
      "category": "ai",
      "collected_at": "2026-12-27T18:12:23+00:00",
      "company": "anthropic",
      "company_name": "Anthropic",
      "hq_country": "US",
      "platform": "ats_jobs",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of employer records returned in the response. |
| `results[].company_name` | The display name of the employer. |
| `results[].company` | The identifier or slug for the company on its hiring board. |
| `results[].ats` | The applicant tracking system used by the employer, such as Greenhouse, Lever, Ashby, or Workable. |
| `results[].board_url` | The direct web address to the employer's public career board. |
| `results[].category` | The industry classification assigned to the employer. |
| `results[].hq_country` | The two-letter country code of the employer's headquarters. |
| `results[].rank` | The numeric position of the employer within the directory results. |

### Notes

- The limit parameter accepts an integer from 1 to 50, defaulting to 50.
- The category parameter filters by industries such as ai, fintech, cloud_infra, saas_dev, consumer_social, or biotech_autonomy.
- The keyword parameter performs literal text matching on employer names up to 100 characters.

### Pricing

$0.0045 per block of 50 rows: the default 50 rows cost $0.0045, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/employers.json`](../../../catalog/models/ats-jobs/employers.json) · Store page: https://www.sandbase.ai/model/ats-jobs/employers
