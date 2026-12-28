# ATS Job Boards Greenhouse Departments API: pricing, parameters and code examples

`ats-jobs/greenhouse-departments` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fgreenhouse-departments#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the department hierarchy and open job counts for an employer on Greenhouse using company identifiers or job board URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fgreenhouse-departments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fgreenhouse-departments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/greenhouse-departments", "company": "stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/greenhouse-departments', {'company': 'stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/greenhouse-departments", {
  "company": "stripe"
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
	result, err := c.Run(ctx, "ats-jobs/greenhouse-departments", sandbase.Params{
		"company": "stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/greenhouse-departments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `only_open` | string |  | true keeps only departments or offices with open jobs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the department tree for an employer hosted on Greenhouse, including parent and child relationships and the count of active listings. It requires an employer board name, system identifier, or job board URL. Responses return up to 100 departments per page with cursor pagination.

### Use cases

- Map an employer's organizational hierarchy and team structure across business units.
- Track hiring activity and headcount demand across specific departments over time.
- Filter for active departments with open listings while omitting inactive groups.
- Resolve internal department identifiers and parent categories for recruitment reporting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/greenhouse-departments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "stripe"}'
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
  "action": "greenhouse_departments",
  "count": 100,
  "next_page_token": "pt1.LrYGHNbRYWrq4EB2ZJR27df1uF5dBzdxoaWQaDpI9NwzgtRIXi5U729QUyXyESSNjOtSlo0TYThBEajrF7ff70yMvAofWqJuKoiZlESpzMKuQmphzrTMngyVsxj08dJdeamCWIywhVHEXgHom_I11viM8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ats_jobs",
  "results": [
    {
      "child_ids": [],
      "collected_at": "2026-12-27T18:12:30+00:00",
      "company": "stripe",
      "department_id": "81431",
      "name": "1185 Account Executives (EMEA)",
      "open_job_count": 37,
      "parent_id": "81962",
      "platform": "ats_jobs",
      "rank": 1,
      "total_count": 1084
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].department_id` | Unique identifier assigned to the department by Greenhouse. |
| `results[].name` | Title or label of the department or sub-team. |
| `results[].open_job_count` | Number of active job openings currently listed under this department. |
| `results[].parent_id` | Identifier of the parent department, or null if it is a top-level department. |
| `results[].child_ids` | List of department identifiers nested directly under this department. |
| `results[].company` | Employer board identifier associated with the records. |
| `next_page_token` | Token to supply as page_token in the next request to fetch the subsequent page. |
| `pagination.has_more` | Indicates whether additional pages of department records remain. |

### Notes

- Accepts company inputs as a simple board name, a system-prefixed string such as ashby:linear, or a full career board URL.
- Set only_open to true to return only departments or offices that currently have active job openings.
- Pagination delivers up to 100 records per call; pass next_page_token into page_token until next_page_token is null or missing.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/greenhouse-departments.json`](../../../catalog/models/ats-jobs/greenhouse-departments.json) · Store page: https://www.sandbase.ai/model/ats-jobs/greenhouse-departments
