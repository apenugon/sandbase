# AliExpress Product Rating Summary API: pricing, parameters and code examples

`aliexpress/ratings` · data API · AliExpress · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/aliexpress.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=aliexpress%2Fratings#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve aggregate star ratings, score counts, and positive feedback percentages for an AliExpress item using its product URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fratings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fratings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aliexpress/ratings", "url": "https://www.aliexpress.com/item/3256806025886958.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('aliexpress/ratings', {'url': 'https://www.aliexpress.com/item/3256806025886958.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("aliexpress/ratings", {
  "url": "https://www.aliexpress.com/item/3256806025886958.html"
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
	result, err := c.Run(ctx, "aliexpress/ratings", sandbase.Params{
		"url": "https://www.aliexpress.com/item/3256806025886958.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/aliexpress/ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target AliExpress item using a full URL (such as https://www.aliexpress.com/item/<item_id>.html); profile, variants and product_detail also accept a numeric item ID. profile and product_detail return the…  |

## Details

This API retrieves aggregate rating statistics and star distribution counts for a specific AliExpress listing. It requires the item's full web address. Items without buyer ratings return zero counts and omit average scores and percentage rates.

### Use cases

- Evaluate customer satisfaction across competitor listings on AliExpress.
- Monitor changes in positive and negative rating percentages over time.
- Filter out low-scoring merchandise during catalog curation.
- Analyze star distribution volume to detect shifts in buyer sentiment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/aliexpress/ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.aliexpress.com/item/3256806025886958.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target AliExpress item using a full URL (such as https://www.aliexpress.com/item/<item_id>.html); profile, variants and product_detail also accept a numeric item ID. profile and product_detail return the same product record (profile is not a shopper profile); variants returns a result only when the SKUs come back, and on some requests only the SKUs; reviews and ratings return reviews or the rating summary. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ratings",
  "platform": "aliexpress",
  "results": {
    "average_star": 4.3,
    "five_star": {
      "count": 150
    },
    "four_star": {
      "count": 30
    },
    "negative_rate": 11.9,
    "one_star": {
      "count": 17
    },
    "platform": "aliexpress",
    "positive_rate": 82.6,
    "three_star": {
      "count": 12
    },
    "total_reviews": 216,
    "two_star": {
      "count": 9
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.average_star` | The overall average star score for the listing out of five. |
| `results.total_reviews` | The count of customer reviews that include text feedback. |
| `results.positive_rate` | The percentage of feedback marked as positive. |
| `results.negative_rate` | The percentage of feedback marked as negative. |
| `results.five_star.count` | The number of five-star ratings, including ratings without text. |
| `results.four_star.count` | The number of four-star ratings, including ratings without text. |
| `results.one_star.count` | The number of one-star ratings, including ratings without text. |

### Notes

- The target product must be specified using a full AliExpress item URL.
- Summing individual star counts can exceed total_reviews because star counts include rating-only submissions.
- Listings with no ratings return a total_reviews value of zero and omit average_star, positive_rate, and negative_rate.
- The neutral_rate metric is typically omitted from the results.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/aliexpress/ratings.json`](../../../catalog/models/aliexpress/ratings.json) · Store page: https://www.sandbase.ai/model/aliexpress/ratings
