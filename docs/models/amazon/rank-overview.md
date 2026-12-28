# Amazon Product Keyword Rank Overview API: pricing, parameters and code examples

`amazon/rank-overview` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Frank-overview#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Look up organic keyword ranking metrics and estimated search volume for up to 20 Amazon US product ASINs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Frank-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Frank-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/rank-overview", "asins": ["B0C2JXSHSK", "B0CM8STPNH"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/rank-overview', {'asins': ['B0C2JXSHSK', 'B0CM8STPNH']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/rank-overview", {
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
	result, err := c.Run(ctx, "amazon/rank-overview", sandbase.Params{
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

Same call via the path form: `POST /v1/api/amazon/rank-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asins` | array | yes | The ASINs for rank_overview (1 to 20) or keyword_intersections (2 to 10), as an array or a comma-separated string; each is 10 uppercase letters or digits, such as B0C2JXSHSK. Only the US marketplace (amazon.com) is…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns organic keyword counts, top ranking positions, and search volume for products on the Amazon United States marketplace. It requires a list of 1 to 20 ASINs supplied as an array or a comma-separated string. Products that have no indexed keyword records are excluded from the output.

### Use cases

- Evaluate the organic search visibility of competitor products on Amazon US.
- Monitor the count of top-ranking keywords for a specific product catalog.
- Identify products driving the highest organic search volume within a target category.
- Assess existing search presence for prospective inventory items before stocking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/rank-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asins": ["B0C2JXSHSK", "B0CM8STPNH"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asins` | array<string> | Yes | The ASINs for rank_overview (1 to 20) or keyword_intersections (2 to 10), as an array or a comma-separated string; each is 10 uppercase letters or digits, such as B0C2JXSHSK. Only the US marketplace (amazon.com) is covered. On rank_overview each ASIN gets its own row and one without keyword data is left out; on keyword_intersections each row is a keyword all of the products rank for. Any other count is rejected before the call runs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "rank_overview",
  "count": 2,
  "platform": "amazon",
  "results": [
    {
      "asin": "B0C2JXSHSK",
      "organic_keywords": 46,
      "organic_search_volume": 2524404,
      "organic_top10_keywords": 39,
      "organic_top1_keywords": 25,
      "organic_top3_keywords": 32,
      "platform": "amazon",
      "url": "https://www.amazon.com/dp/B0C2JXSHSK"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The query action performed for the request. |
| `count` | The number of matching ASIN records returned. |
| `results[].asin` | The 10-character Amazon Standard Identification Number. |
| `results[].organic_keywords` | The count of tracked organic keywords for the product, covering up to the top 50 by search volume. |
| `results[].organic_search_volume` | The estimated combined search volume across the product's tracked keywords. |
| `results[].organic_top1_keywords` | The count of tracked keywords where the product ranks in the first organic position. |
| `results[].organic_top3_keywords` | The count of tracked keywords where the product ranks within the top three organic positions. |
| `results[].organic_top10_keywords` | The count of tracked keywords where the product ranks within the top ten organic positions. |
| `results[].url` | The direct URL to the product listing on amazon.com. |

### Notes

- Accepts 1 to 20 ASINs per call as an array or comma-separated string.
- Coverage is limited exclusively to the Amazon US marketplace (amazon.com).
- ASINs lacking keyword ranking data are omitted from the results.
- Keyword counts and search volumes only account for up to each product's 50 highest-volume keywords.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/rank-overview.json`](../../../catalog/models/amazon/rank-overview.json) · Store page: https://www.sandbase.ai/model/amazon/rank-overview
