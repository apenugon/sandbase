# ATS Job Boards Greenhouse Offices API: pricing, parameters and code examples

`ats-jobs/greenhouse-offices` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fgreenhouse-offices#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List office locations and active hiring departments for an employer using Greenhouse, ordered by open job count.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fgreenhouse-offices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fgreenhouse-offices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/greenhouse-offices", "company": "mongodb"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/greenhouse-offices', {'company': 'mongodb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/greenhouse-offices", {
  "company": "mongodb"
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
	result, err := c.Run(ctx, "ats-jobs/greenhouse-offices", sandbase.Params{
		"company": "mongodb",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/greenhouse-offices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `only_open` | string |  | true keeps only departments or offices with open jobs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Retrieve office records for any company using Greenhouse, sorted from highest to lowest open job volume. Each record provides location names, direct open job counts, parent region identifiers, and up to 15 hiring departments. The query requires a company board identifier, with optional filtering to exclude offices without open roles.

### Use cases

- Analyze geographic hiring concentration across an employer's office network.
- Identify which functional departments are actively hiring in specific cities.
- Map company location structures using office identifiers and parent region IDs.
- Filter for active branch locations by hiding offices without current job postings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/greenhouse-offices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "mongodb"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `only_open` | string | No | true keeps only departments or offices with open jobs. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "greenhouse_offices",
  "count": 100,
  "next_page_token": "pt1.7npQhF1PrjPijgHAMo3141-68QS0gT2Hi0256hwK4MSIyEz-irdiBf85Lum4CvJnD41AE0WnOddVjVhYcIP9DWLm_q031SaRYpCjDFFCDJbhJGsjTW4hpOMRa6A09kOlYSrC3pqu88LOe1-4XIN8uaun7...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ats_jobs",
  "results": [
    {
      "active_departments": [
        "Assurance, Risk & Compliance"
      ],
      "collected_at": "2026-12-27T18:12:37+00:00",
      "company": "mongodb",
      "location": "Dublin, Ireland",
      "name": "Dublin",
      "office_id": "3962",
      "open_job_count": 65,
      "parent_id": "23658",
      "platform": "ats_jobs",
      "rank": 1,
      "total_count": 213
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].office_id` | Unique identifier for the office location on Greenhouse. |
| `results[].name` | Name of the office or region. |
| `results[].location` | Geographic location string for the office. |
| `results[].parent_id` | Identifier of the parent office or region. |
| `results[].open_job_count` | Number of active jobs listed directly under this office or region. |
| `results[].active_departments[]` | Name of a department with active job openings at this location. |
| `results[].rank` | Position of the office sorted by open job volume. |
| `next_page_token` | Token to pass into page_token to fetch the next page of results. |

### Notes

- The company parameter accepts a Greenhouse board token, prefixed system name, or full board URL.
- Results yield up to 100 locations per call, sorted with the highest open job counts first.
- Regions appear as individual entries and only tally jobs assigned directly to the region, excluding child offices.
- Set only_open to true to omit offices and regions that have zero open jobs.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/greenhouse-offices.json`](../../../catalog/models/ats-jobs/greenhouse-offices.json) · Store page: https://www.sandbase.ai/model/ats-jobs/greenhouse-offices
