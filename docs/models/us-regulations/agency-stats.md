# US Regulations Agency Document Counts API: pricing, parameters and code examples

`us-regulations/agency-stats` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fagency-stats#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List document counts and rankings for federal agencies with optional keyword and date filters.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=100 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fagency-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fagency-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/agency-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/agency-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/agency-stats", {});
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
	result, err := c.Run(ctx, "us-regulations/agency-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/agency-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `since` | string |  | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on.  |
| `until` | string |  | Only up to this date, YYYY-MM-DD.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |

## Details

This endpoint returns document volume statistics and rankings across United States government agencies. Users can filter records by keyword or restrict counts to specific date windows. Each agency entry includes total document counts, relative ranking, and official reference links.

### Use cases

- Identify which federal departments file the highest volume of regulatory documents over a specific calendar year.
- Track regulatory activity changes for specific agencies by comparing document counts across different timeframes.
- Find agencies associated with specific regulatory topics such as tariffs or cosmetic labeling.
- Populate compliance dashboards that benchmark agency regulatory output against total government activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/agency-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `since` | string | No | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on. |
| `until` | string | No | Only up to this date, YYYY-MM-DD. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "agency_stats",
  "count": 100,
  "platform": "us_regulations",
  "results": [
    {
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "document_count": 110018,
      "license": "US-Public-Domain",
      "name": "Health and Human Services Department",
      "platform": "us_regulations",
      "rank": 1,
      "slug": "health-and-human-services-department",
      "source": "federal_register",
      "total_agencies": 450,
      "url": "https://www.federalregister.gov/agencies/health-and-human-services-department"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of agency records returned in the response. |
| `results[].rank` | Numerical position of the agency ordered by total document volume. |
| `results[].name` | Official name of the federal department or sub-agency. |
| `results[].slug` | URL-formatted identifier for the agency. |
| `results[].document_count` | Total number of Federal Register documents associated with the agency. |
| `results[].total_agencies` | Total count of tracked agencies available in the system. |
| `results[].url` | Web address for the agency page on the Federal Register site. |

### Notes

- Date parameters accept values formatted as YYYY-MM-DD.
- The limit parameter accepts an integer between 1 and 100, defaulting to 100.
- Keyword filters accept search terms up to 100 characters.
- A document issued by both a department and its bureau counts toward both entities.

### Pricing

$0.045 per block of 100 rows: the default 100 rows cost $0.045, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/agency-stats.json`](../../../catalog/models/us-regulations/agency-stats.json) · Store page: https://www.sandbase.ai/model/us-regulations/agency-stats
