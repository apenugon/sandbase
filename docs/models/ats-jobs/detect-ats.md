# ATS Job Boards Hiring System Lookup API: pricing, parameters and code examples

`ats-jobs/detect-ats` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fdetect-ats#inspect)

**Price:** $0.001667 per run in this example (actual price may vary) · **Modes:** sync

Look up which applicant tracking system an employer's career board runs on using a board name or URL. Returns matching board links, verified company names, and active job counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001667 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001667)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fdetect-ats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fdetect-ats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/detect-ats", "company": "linear"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/detect-ats', {'company': 'linear'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/detect-ats", {
  "company": "linear"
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
	result, err := c.Run(ctx, "ats-jobs/detect-ats", sandbase.Params{
		"company": "linear",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/detect-ats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |

## Details

This endpoint determines which hiring platform powers a company's public career board across services like Greenhouse, Lever, Ashby, and Workable. It requires an employer board name, a system-prefixed identifier, or a direct board link. Responses include the primary detected system, direct board URLs, and counts of open listings.

### Use cases

- Determine which hiring platform API to query for subsequent job listing data.
- Resolve direct career board links from raw company names or URLs.
- Check open job counts to verify if an employer is actively hiring.
- Disambiguate organizations that share identical board slugs across different systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/detect-ats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "linear"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "detect_ats",
  "platform": "ats_jobs",
  "results": {
    "checked_ats": [
      "greenhouse"
    ],
    "collected_at": "2026-12-27T18:12:35+00:00",
    "company": "linear",
    "detected": true,
    "match_count": 1,
    "matches": [
      {
        "ats": "ashby",
        "board_url": "https://jobs.ashbyhq.com/linear",
        "company": "linear",
        "company_name": "Linear",
        "open_job_count": 30
      }
    ],
    "platform": "ats_jobs",
    "primary_ats": "ashby",
    "primary_board_url": "https://jobs.ashbyhq.com/linear",
    "primary_company_name": "Linear"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.detected` | Indicates whether a matching career board was found on any checked system. |
| `results.primary_ats` | The primary applicant tracking system identified for the company. |
| `results.primary_board_url` | The web address of the company's primary career board. |
| `results.primary_company_name` | The formal employer name displayed on the primary career board. |
| `results.match_count` | The number of career board matches found across checked systems. |
| `results.matches[].ats` | The applicant tracking system name for the specific match. |
| `results.matches[].board_url` | The web address for the matched career board. |
| `results.matches[].company_name` | The company name associated with the matched board. |
| `results.matches[].open_job_count` | The total number of active job openings listed on the board. |
| `results.checked_ats[]` | A hiring system inspected during the lookup process. |

### Notes

- The company parameter accepts a plain board slug, a system-prefixed value like ashby:linear, or a full board URL.
- Unmatched queries return an empty result with detected set to false.
- Different employers can share identical board identifiers across different systems, so verify company_name in the matches array.

### Pricing

$0.001667 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/detect-ats.json`](../../../catalog/models/ats-jobs/detect-ats.json) · Store page: https://www.sandbase.ai/model/ats-jobs/detect-ats
