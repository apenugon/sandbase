# Amazon Shared Keyword Rankings API: pricing, parameters and code examples

`amazon/keyword-intersections` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fkeyword-intersections#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Get shared search keywords and rank positions for 2 to 10 Amazon ASINs. Evaluates overlapping keywords from each product's 200 highest-volume search queries in the US store.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fkeyword-intersections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fkeyword-intersections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/keyword-intersections", "asins": ["B0C2JXSHSK", "B0CM8STPNH"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/keyword-intersections', {'asins': ['B0C2JXSHSK', 'B0CM8STPNH']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/keyword-intersections", {
  "asins": [
    "B0C2JXSHSK",
    "B0CM8STPNH"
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
	result, err := c.Run(ctx, "amazon/keyword-intersections", sandbase.Params{
		"asins": []any{"B0C2JXSHSK", "B0CM8STPNH"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/keyword-intersections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asins` | array | yes | The ASINs for rank_overview (1 to 20) or keyword_intersections (2 to 10), as an array or a comma-separated string; each is 10 uppercase letters or digits, such as B0C2JXSHSK. Only the US marketplace (amazon.com) is…  |
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |

## Details

This endpoint returns search terms that all specified Amazon products rank for simultaneously, along with individual ranking positions and result classifications. Requests require a list of 2 to 10 US ASINs and accept an optional result limit. Shared keywords are evaluated only against the top 200 highest-volume search queries for each item.

### Use cases

- Identify shared search terms across competing catalog items.
- Compare organic and sponsored search positions for multiple products targeting the same query.
- Discover high-volume search phrases where competing listings already place together.
- Benchmark listing rank positions against direct category alternatives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/keyword-intersections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asins": ["B0C2JXSHSK", "B0CM8STPNH"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asins` | array<string> | Yes | The ASINs for rank_overview (1 to 20) or keyword_intersections (2 to 10), as an array or a comma-separated string; each is 10 uppercase letters or digits, such as B0C2JXSHSK. Only the US marketplace (amazon.com) is covered. On rank_overview each ASIN gets its own row and one without keyword data is left out; on keyword_intersections each row is a keyword all of the products rank for. Any other count is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_intersections",
  "count": 10,
  "platform": "amazon",
  "results": [
    {
      "keyword": "shoe deals",
      "platform": "amazon",
      "ranked_at": "2026-12-03T00:00:00+00:00",
      "rankings": [
        {
          "asin": "B0C2JXSHSK",
          "currency": "USD",
          "price": 63.07,
          "rating": 4,
          "rating_count": 10500,
          "result_type": "sponsored",
          "search_rank": 4,
          "title": "adidas Women's VL Court 3.0 Sneakers | Casual Shoes, Skateboarding-Inspired, Low-Cut, T-Toe, Lace Closure, Lightweight Cushioning, Standard Fit, For Everyday..."
        }
      ],
      "search_volume": 14099
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of overlapping keyword records returned in the response. |
| `results[].keyword` | The search term that all submitted ASINs rank for. |
| `results[].search_volume` | The estimated monthly search volume for the keyword. |
| `results[].rankings[].asin` | The 10-character Amazon Standard Identification Number for the ranked product. |
| `results[].rankings[].search_rank` | The numerical search placement position of the product for this keyword. |
| `results[].rankings[].result_type` | The placement category of the product, such as organic or sponsored. |
| `results[].rankings[].price` | The retail price of the item at the time of data collection. |
| `results[].rankings[].title` | The full catalog title of the ranked product. |

### Notes

- Supply between 2 and 10 US marketplace ASINs as an array of strings or a comma-separated string.
- Comparisons only inspect the top 200 volume keywords per ASIN, so calls frequently return fewer rows than the requested limit.
- The limit parameter accepts values from 1 to 100, and larger numbers are automatically capped at 100.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/keyword-intersections.json`](../../../catalog/models/amazon/keyword-intersections.json) · Store page: https://www.sandbase.ai/model/amazon/keyword-intersections
