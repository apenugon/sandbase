# Tokopedia Store Rating Breakdown API: pricing, parameters and code examples

`tokopedia/shop-rating-summary` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-rating-summary#inspect)

**Price:** $0.002146 per run in this example (actual price may vary) · **Modes:** sync

Look up the rating score, total review counts, and star-level distribution for a Tokopedia store using its domain, URL, or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002146 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002146)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-rating-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-rating-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-rating-summary", "shop": "ky-fast-indonesia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-rating-summary', {'shop': 'ky-fast-indonesia'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/shop-rating-summary", {
  "shop": "ky-fast-indonesia"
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
	result, err := c.Run(ctx, "tokopedia/shop-rating-summary", sandbase.Params{
		"shop": "ky-fast-indonesia",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/shop-rating-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number.  |

## Details

This endpoint provides complete rating metrics for an individual Tokopedia merchant, including average rating score and review distribution across 1 to 5 stars. It requires a store identifier such as a domain slug, store URL, or numeric store ID.

### Use cases

- Evaluate vendor reputation and customer satisfaction before partnering with a merchant.
- Monitor competitor feedback trends and star rating distributions over time.
- Audit merchant reliability metrics for e-commerce intelligence platforms.
- Filter out unrated or low-rated sellers during catalog ingestion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-rating-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ky-fast-indonesia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_rating_summary",
  "platform": "tokopedia",
  "results": {
    "collected_at": "2026-12-27T08:45:46+00:00",
    "platform": "tokopedia",
    "rating_distribution": [
      {
        "percentage": 84.83,
        "rate": 5,
        "review_count": 115504
      }
    ],
    "rating_score": 4.8,
    "shop_domain": "ky-fast-indonesia",
    "shop_id": "7496156860489960224",
    "shop_name": "KY FAST INDONESIA",
    "shop_url": "https://www.tokopedia.com/ky-fast-indonesia",
    "text_and_image_count": 48245,
    "total_rating_count": 136156
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.rating_score` | The overall average rating score out of 5 stars. |
| `results.total_rating_count` | The total number of ratings submitted for the store. |
| `results.text_and_image_count` | The total number of reviews that include both text and images. |
| `results.rating_distribution[]` | The list of breakdown metrics across individual star ratings. |
| `results.rating_distribution[].rate` | The star rating level, ranging from 1 to 5. |
| `results.rating_distribution[].percentage` | The percentage of total reviews represented by this star level. |
| `results.rating_distribution[].review_count` | The absolute count of reviews received for this star level. |
| `results.shop_name` | The display name of the Tokopedia merchant. |
| `results.shop_domain` | The domain handle or slug of the merchant. |

### Notes

- The shop parameter accepts a store domain name, full store URL, or numeric shop ID.
- Stores that have not received any ratings return a total_rating_count of 0 and omit the rating_score.
- Results return as a single consolidated summary per store query.

### Pricing

$0.002146 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-rating-summary.json`](../../../catalog/models/tokopedia/shop-rating-summary.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-rating-summary
