# Zhuanzhuan Item Page Reviews API: pricing, parameters and code examples

`zhuanzhuan/reviews` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Freviews#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List buyer reviews for a specific Zhuanzhuan item listing using an item URL or ID. Includes review text, ratings, tags, condition grades, and media attachments.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/reviews", "url": "2135567616778997761"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/reviews', {'url': '2135567616778997761'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/reviews", {
  "url": "2135567616778997761"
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
	result, err := c.Run(ctx, "zhuanzhuan/reviews", sandbase.Params{
		"url": "2135567616778997761",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message.…  |
| `sort` | string |  | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest.  |
| `has_images` | string |  | Set to true to keep only reviews with photos.  |
| `has_videos` | string |  | Set to true to keep only reviews with videos.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |

## Details

Retrieve buyer reviews displayed on a Zhuanzhuan item page, covering units of the same product type. Input an item link or item ID, with options to filter for entries containing images or videos. Each review record provides text feedback, masked buyer names, SKU condition grades, and media links.

### Use cases

- Analyze customer feedback and satisfaction for specific second-hand electronics models.
- Inspect actual product condition photos uploaded by buyers across different condition grades.
- Track recurring product tags and positive or negative themes on specific merchant listings.
- Audit buyer satisfaction across distinct storage capacities and color configurations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "2135567616778997761"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message. Other forms are rejected before any charge. |
| `has_images` | string | No | Set to true to keep only reviews with photos. |
| `has_videos` | string | No | Set to true to keep only reviews with videos. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |
| `sort` | string | No | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 22,
  "next_page_token": "pt1.5fvDxVZzwfW6DgoGLVUc8nREoJdmtfPMrC_WAg6mIP-dovU3JxMJFOmX2tbT54AT8_OkJXxg8-QO3QapW-e4TCvtvUzhH5nlZkvl-WRDf6balLHaNz317RFuwMCo14YikdUJJNwUAOYnBAxd4nOa4G-kT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "author_avatar_url": "https://pic1.zhuanstatic.com/zhuanzh/3792a7c3-9569-44db-b796-40063709d3c3.jpeg",
      "author_name": "垃**圾",
      "collected_at": "2026-12-27T08:48:01+00:00",
      "id": "2133884494997164033",
      "image_urls": [
        "https://pic2.zhuanstatic.com/zhuanzh/4fea61e0-672d-4c99-bf3a-ad67429db9a9.jpg"
      ],
      "item_id": "2110088371392287232",
      "like_count": 7,
      "order_id": "2133430787421862271",
      "platform": "zhuanzhuan",
      "posted_at": "2026-12-18",
      "rank": 1,
      "sku_label": "95C·256G蓝色",
      "sku_params": [
        "95"
      ],
      "tags": [
        "堪比新机"
      ],
      "text": "本人真的很喜欢第一次用苹果成色非常好直接给到一个夯!",
      "total_reviews": 1163,
      "video_urls": []
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the review entry. |
| `results[].item_id` | Identifier of the specific unit received by the reviewer. |
| `results[].author_name` | Masked display name of the reviewer as shown on the platform. |
| `results[].text` | Written review content from the buyer. |
| `results[].sku_label` | Product configuration and condition grade evaluated by the reviewer. |
| `results[].tags` | Structured feedback tags assigned to the review, such as service or hardware quality. |
| `results[].image_urls` | Array of URLs pointing to images uploaded by the reviewer. |
| `results[].like_count` | Number of helpful votes or likes the review received. |
| `results[].total_reviews` | Total count of reviews matching the selected filter criteria for the listing. |

### Notes

- Accepts a full Zhuanzhuan item URL, a numeric item ID, or a raw share text message in the url parameter.
- Pagination uses next_page_token passed back into page_token on subsequent requests.
- Results can be limited to reviews with media attachments by setting has_images or has_videos to true.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/reviews.json`](../../../catalog/models/zhuanzhuan/reviews.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/reviews
