# Kalshi Series Directory API: pricing, parameters and code examples

`kalshi/series` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fseries#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List Kalshi market series with their recurrence frequencies, tags, and resolution sources. Filter by category and adjust the maximum number of items returned.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=200 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 200) * 1.0)) / 200.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fseries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fseries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/series"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/series', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/series", {});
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
	result, err := c.Run(ctx, "kalshi/series", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 200). Billed per block of 200 rows. default `200`; range 1–200 |
| `category` | string |  | Keep one category, as Kalshi writes it, such as Economics, Politics or Sports.  |

## Details

This endpoint returns up to 200 Kalshi series, detailing contract titles, category tags, and official resolution sources. Users can specify a single category to narrow down the listing or adjust the row limit. All request parameters are optional.

### Use cases

- Identify the external data sources and URLs used to resolve contract outcomes.
- Categorize series by recurrence schedules such as annual, custom, or one-off events.
- Retrieve regulatory certification document links for specific trading lines.
- Filter available series across specific sectors like Economics, Politics, or Entertainment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Keep one category, as Kalshi writes it, such as Economics, Politics or Sports. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 200). Billed per block of 200 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series",
  "count": 200,
  "platform": "kalshi",
  "results": [
    {
      "category": "Politics",
      "contract_url": "https://assets.kalshi.com/regulatory/product-certifications/ZYNBAN.pdf",
      "frequency": "custom",
      "platform": "kalshi",
      "rank": 1,
      "series_ticker": "ZYNBAN",
      "settlement_sources": [
        {
          "name": "Bloomberg",
          "url": "https://www.bloomberg.com/"
        }
      ],
      "tags": [
        "Culture war"
      ],
      "title": "Zyn ban in the United States"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of series items returned in the current response. |
| `results[].category` | Topic category assigned to the series, such as Politics or Economics. |
| `results[].contract_url` | Direct link to the regulatory product certification document. |
| `results[].frequency` | Interval at which the series repeats, such as annual, custom, or one_off. |
| `results[].series_ticker` | Unique ticker symbol identifying the series. |
| `results[].settlement_sources[].name` | Entity or organization providing the resolution data. |
| `results[].settlement_sources[].url` | Web address for the specific source data used to settle the contracts. |
| `results[].tags[]` | Subject keyword associated with the series. |
| `results[].title` | Full title describing the subject matter of the series. |

### Notes

- The limit parameter accepts integer values from 1 to 200, with a default of 200.
- The category parameter requires exact text matching against Kalshi naming conventions, such as Economics, Politics, or Sports.
- If a category has no active series, the results array returns empty.

### Pricing

$0.0045 per block of 200 rows: the default 200 rows cost $0.0045, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/series.json`](../../../catalog/models/kalshi/series.json) · Store page: https://www.sandbase.ai/model/kalshi/series
