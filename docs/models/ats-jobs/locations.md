# ATS Job Boards Openings by Location API: pricing, parameters and code examples

`ats-jobs/locations` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Flocations#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List an employer's open job counts grouped by location in descending order using their career board identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Flocations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Flocations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/locations", "company": "lever:palantir"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/locations', {'company': 'lever:palantir'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/locations", {
  "company": "lever:palantir"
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
	result, err := c.Run(ctx, "ats-jobs/locations", sandbase.Params{
		"company": "lever:palantir",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns an employer's active job postings aggregated by location, ordered from the highest job count to lowest, along with up to five sample job titles per area. It requires a company board handle or URL, and accepts an optional applicant tracking system identifier if omitted from the company string. Results provide pagination details to step through all locations.

### Use cases

- Track which regional offices of a target company are expanding their headcount.
- Identify geographic hiring concentrations across competing employers.
- Inspect the proportion of on-site roles versus remote roles across different company locations.
- Examine local hiring priorities by reviewing sample job titles listed for major cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "lever:palantir"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "locations",
  "count": 24,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "ats_jobs",
  "results": [
    {
      "ats": "lever",
      "collected_at": "2026-12-27T18:12:31+00:00",
      "company": "palantir",
      "location": "New York, NY",
      "open_job_count": 106,
      "platform": "ats_jobs",
      "rank": 1,
      "remote_job_count": 0,
      "sample_titles": [
        "Backend Software Engineer - Application Development"
      ],
      "share_pct": 33.65,
      "total_count": 24
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of location records returned in the current response. |
| `next_page_token` | The pagination token to provide for the next page, or null on the final page. |
| `results[].location` | The location name as labeled directly by the employer. |
| `results[].rank` | The ranking of this location ordered by open job count, starting at 1 for the highest. |
| `results[].open_job_count` | The total number of open jobs available at this location. |
| `results[].remote_job_count` | The total number of remote openings tied to this location. |
| `results[].sample_titles[]` | An open job title sample from this location. |
| `results[].share_pct` | The percentage of the employer's total open jobs located here. |

### Notes

- The company parameter accepts a board slug (stripe), a system prefix (lever:palantir), or a direct career site link.
- Supported systems include Greenhouse, Lever, Ashby, and Workable.
- Locations reflect the employer's exact text, so one metropolitan area can appear under multiple distinct entries.
- Each page returns up to 50 location entries; supply next_page_token as page_token to view the next page.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/locations.json`](../../../catalog/models/ats-jobs/locations.json) · Store page: https://www.sandbase.ai/model/ats-jobs/locations
