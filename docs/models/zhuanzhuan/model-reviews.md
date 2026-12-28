# Zhuanzhuan Model Buyer Reviews API: pricing, parameters and code examples

`zhuanzhuan/model-reviews` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmodel-reviews#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get buyer reviews and satisfaction ratings for a specific product model on Zhuanzhuan by model ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmodel-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmodel-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/model-reviews", "model_id": "129387"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/model-reviews', {'model_id': '129387'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/model-reviews", {
  "model_id": "129387"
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
	result, err := c.Run(ctx, "zhuanzhuan/model-reviews", sandbase.Params{
		"model_id": "129387",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/model-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_id` | string | yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns buyer reviews, numerical ratings, sentiment flags, and detailed service breakdown scores for a specific device model. It requires a model_id and optionally accepts a category_id. Results include user feedback, associated product titles, review tags, and pagination tokens.

### Use cases

- Evaluate customer satisfaction and common condition complaints for specific second-hand phone models.
- Track sentiment and quality feedback on refurbished devices across different hardware specifications.
- Analyze logistics and product description accuracy scores across models.
- Aggregate authentic user photos and feedback tags for market research on used electronics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/model-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_id": "129387"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_id` | string | Yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too. |
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "model_reviews",
  "count": 23,
  "next_page_token": "pt1.nTRGLCn45Dgu_KSIrTNIo05obkwvIBSLK10Sa2IXm9s_VgW--hoyMQJN7HRvgqlKMm-kYThtA258r3JfpXp3FWx0-eZaxEiFDzRSOY6ERQYPevQsDdQrE6JcKS6jG7-TShpmGYTNODoEwo2p9HUinhctU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "author_avatar_url": "https://pic5.zhuanstatic.com/zhuanzh/b10bb2e0-7edf-4d0b-b7f9-c2b21637eece.png",
      "author_name": "靓**8",
      "collected_at": "2026-12-27T08:47:55+00:00",
      "id": "1619825",
      "image_urls": [
        "https://pic1.zhuanstatic.com/zljb2c/46c6413d-0575-411b-b4c9-b6c49a9a740a.jpg"
      ],
      "is_positive": true,
      "like_count": 76,
      "model_id": "129387",
      "model_rating_score": 5,
      "platform": "zhuanzhuan",
      "posted_at": "2023-11-28T00:00:00+00:00",
      "product_title": "全新仅拆封 iPhone 15 128G 黑色",
      "rank": 1,
      "rating_score": 5,
      "review_count_label": "1.04W+",
      "score_detail": [
        {
          "name": "物流",
          "score": 5
        }
      ],
      "tags": [
        "堪比新机"
      ],
      "text": "非常不错"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of review items returned in the current response page. |
| `next_page_token` | The cursor string to pass in the next request to fetch the subsequent page of reviews. |
| `pagination.has_more` | Indicates whether more pages of reviews are available to query. |
| `results[].id` | The unique identifier of the review record. |
| `results[].product_title` | The title and configuration of the specific product item reviewed by the buyer. |
| `results[].is_positive` | Boolean flag indicating whether the review is classified as positive. |
| `results[].score_detail[].name` | The label for the specific rating dimension, such as logistics, description, or service. |
| `results[].score_detail[].score` | The numerical rating assigned to a specific service or transaction dimension. |
| `results[].review_count_label` | The total review count label for the model, which includes unwritten default ratings. |

### Notes

- The first page returns 23 reviews, while subsequent pages return approximately 20 reviews.
- To retrieve the next page, pass the next_page_token value into the page_token parameter unchanged.
- Invalid model IDs or models with no written reviews return an empty results list.
- The total count in review_count_label includes default ratings without text, meaning paginated results will end before reaching that total.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/model-reviews.json`](../../../catalog/models/zhuanzhuan/model-reviews.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/model-reviews
