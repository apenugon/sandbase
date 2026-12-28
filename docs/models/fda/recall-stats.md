# FDA Drug and Food Recall Counts API: pricing, parameters and code examples

`fda/recall-stats` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fda.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fda%2Frecall-stats#inspect)

**Price:** $0.027583 per run in this example (actual price may vary) · **Modes:** sync

Retrieve aggregated recall totals for drugs and food products grouped by risk classification, firm name, or release year.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.027583 |
| limit=100 | 0.027583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027583 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecall-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecall-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/recall-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/recall-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fda/recall-stats", {});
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
	result, err := c.Run(ctx, "fda/recall-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fda/recall-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `group_by` | string |  | What to count by: classification (the default, risk class), company or year, the year the FDA published the recall.  |
| `product_type` | string |  | Which recalls to count: drug (the default) or food.  |

## Details

This endpoint returns aggregated recall statistics for food and drug items, broken down by risk class, company, or year. Users select the target product category and the grouping field to view ranked totals. Results return up to 100 ranked entries per query.

### Use cases

- Identify drug manufacturers associated with the highest volume of recall reports.
- Track multi-year safety recall volume across food and beverage categories.
- Analyze the ratio of high-risk Class I recalls compared to Class II and Class III events.
- Supply public health monitoring dashboards with aggregated recall frequency metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/recall-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_by` | string | No | What to count by: classification (the default, risk class), company or year, the year the FDA published the recall. |
| `product_type` | string | No | Which recalls to count: drug (the default) or food. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recall_stats",
  "count": 4,
  "platform": "fda",
  "results": [
    {
      "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov), CC0 1.0 Public Domain Dedication.",
      "dataset": "drug_recall",
      "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
      "group_by": "classification",
      "license": "CC0-1.0",
      "platform": "fda",
      "rank": 1,
      "report_count": 14743,
      "source": "openfda",
      "term": "class ii"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of grouped results returned in the response. |
| `results[].dataset` | Type of product data evaluated, such as drug or food recalls. |
| `results[].group_by` | Grouping category applied to aggregate the recall counts. |
| `results[].rank` | Position of the entry ordered by report frequency. |
| `results[].term` | Name of the classification tier, company, or year being counted. |
| `results[].report_count` | Total number of recall records associated with the term. |
| `results[].disclaimer` | Advisory text regarding data completeness and medical decision limits. |

### Notes

- The group_by parameter accepts classification, company, or year, defaulting to classification.
- The product_type parameter accepts drug or food, defaulting to drug.
- Returned company names and classification terms are formatted in lowercase.
- The limit parameter controls the number of returned rows from 1 to 100.

### Pricing

$0.027583 per block of 100 rows: the default 100 rows cost $0.027583, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/recall-stats.json`](../../../catalog/models/fda/recall-stats.json) · Store page: https://www.sandbase.ai/model/fda/recall-stats
