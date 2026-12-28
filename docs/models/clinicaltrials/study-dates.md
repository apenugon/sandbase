# ClinicalTrials.gov Study Dates API: pricing, parameters and code examples

`clinicaltrials/study-dates` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/clinicaltrials-gov.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Fstudy-dates#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You already have NCT numbers and need to know whether their start and primary completion dates are actual or estimated, or their current status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=clinicaltrials%2Fstudy-dates#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=clinicaltrials%2Fstudy-dates#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/study-dates", "nct_ids": ["NCT05159778", "NCT03544723"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/study-dates', {'nct_ids': ['NCT05159778', 'NCT03544723']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("clinicaltrials/study-dates", {
  "nct_ids": [
    "NCT05159778",
    "NCT03544723"
  ]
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
	result, err := c.Run(ctx, "clinicaltrials/study-dates", sandbase.Params{
		"nct_ids": []any{"NCT05159778", "NCT03544723"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/clinicaltrials/study-dates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `nct_ids` | array | yes | NCT numbers to resolve. Duplicates are collapsed.  |

## Details

This API retrieves trial statuses and milestone dates for a list of up to 200 NCT IDs in a single request. It returns start, primary completion, and study completion dates along with explicit tags indicating whether each date is actual or estimated. It also provides verification dates, status reasons, and lists any IDs that were not found in the registry.

### Use cases

- Confirm whether clinical trial start and completion milestones are verified actual dates or planned estimates.
- Track recruitment status updates, study terminations, and stated reasons for halted trials across a portfolio.
- Audit the staleness of clinical trial records using verification and last update posting dates.
- Validate a batch of NCT identifiers before running more comprehensive queries on individual studies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/study-dates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nct_ids": ["NCT05159778", "NCT03544723"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `nct_ids` | array<string> | Yes | NCT numbers to resolve. Duplicates are collapsed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies?filter.ids=NCT05159778,NCT03544723&fields=NCTId,OverallStatus,LastKnownStatus,WhyStopped,StatusVerifiedDate,StartDa...",
  "found_count": 2,
  "not_found_ids": [],
  "observed_at_ms": 1797263020944,
  "requested_count": 2,
  "studies": [
    {
      "completion_date": {
        "date": "2023-04-12",
        "type": "ACTUAL"
      },
      "last_known_status": null,
      "last_update_post_date": {
        "date": "2023-06-22",
        "type": "ACTUAL"
      },
      "nct_id": "NCT05159778",
      "overall_status": "COMPLETED",
      "primary_completion_date": {
        "date": "2023-03-22",
        "type": "ACTUAL"
      },
      "source_url": "https://clinicaltrials.gov/study/NCT05159778",
      "start_date": {
        "date": "2021-11-09",
        "type": "ACTUAL"
      },
      "status_verified_date": "2022-07",
      "study_first_post_date": {
        "date": "2021-12-16",
        "type": "ACTUAL"
      },
      "why_stopped": null
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found_count` | The total number of submitted NCT IDs that were successfully located in the registry. |
| `not_found_ids` | An array of requested NCT IDs that could not be found in the registry. |
| `studies[].nct_id` | The unique identifier assigned to the trial by ClinicalTrials.gov. |
| `studies[].overall_status` | The current recruitment or execution status of the trial, such as COMPLETED, RECRUITING, or UNKNOWN. |
| `studies[].start_date.date` | The date the study began or is scheduled to begin, formatted as YYYY-MM-DD. |
| `studies[].start_date.type` | Indicates whether the start date is ACTUAL or ESTIMATED. |
| `studies[].primary_completion_date.date` | The date the final participant was examined or received an intervention for primary outcome data collection, formatted as YYYY-MM-DD. |
| `studies[].status_verified_date` | The most recent month and year the sponsor verified the trial information, formatted as YYYY-MM. |
| `studies[].why_stopped` | An explanation provided by the sponsor if the trial was halted, suspended, or terminated early, or null if active or normally completed. |

### Notes

- Accepts an array of up to 200 NCT IDs per request, and duplicate IDs are automatically deduplicated.
- If some requested IDs are invalid or unknown, they appear in not_found_ids while valid ones are returned; the request only fails if none of the provided IDs exist.
- To retrieve comprehensive trial details beyond dates and status, query [clinicaltrials/study](/apis/clinicaltrials/study) with the specific NCT ID.
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study-dates.json`](../../../catalog/models/clinicaltrials/study-dates.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study-dates
