# Kuaishou Product Photo Reviews API: pricing, parameters and code examples

`kuaishou/reviews` · data API · Kuaishou · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kuaishou.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kuaishou%2Freviews#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews containing photos or videos for a specific Kuaishou shop item using its product ID or link. The endpoint provides media links, review text, variant details, and like counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kuaishou/reviews", "product_id": "3853620558032"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kuaishou/reviews', {'product_id': '3853620558032'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kuaishou/reviews", {
  "product_id": "3853620558032"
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
	result, err := c.Run(ctx, "kuaishou/reviews", sandbase.Params{
		"product_id": "3853620558032",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kuaishou/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Each page has 10 reviews and is one call. Leave it out for the first page, then pass back next_page_token as received, with the same product_id; the last page has no next_page_token.  |
| `product_id` | string | yes | The product whose reviews you want: its ID, such as 3853620558032, or its app.kwaixiaodian.com link. Only reviews with photos or a video are returned; a product without any returns an empty result.  |

## Details

This endpoint retrieves customer reviews that include attached images or videos for a Kuaishou shop listing. It requires a product ID or store URL and supports an optional pagination token to navigate results in batches of ten. Text-only submissions are excluded, and customer identities are omitted.

### Use cases

- Assess real-world item quality and packaging condition through buyer-submitted photos.
- Monitor customer satisfaction and common issues across different product variants.
- Collect user media to benchmark how competitor items look upon delivery.
- Analyze sentiment tags and like counts to pinpoint top-performing item options.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kuaishou/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "3853620558032"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | The product whose reviews you want: its ID, such as 3853620558032, or its app.kwaixiaodian.com link. Only reviews with photos or a video are returned; a product without any returns an empty result. |
| `page_token` | string | No | Page token. Each page has 10 reviews and is one call. Leave it out for the first page, then pass back next_page_token as received, with the same product_id; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 10,
  "next_page_token": "pt1.zk_58ueJCfYYTxAZaYXgtktokOFBNpE_8Ed90OyRvh7qXEJp87eNM849lsCcleakP3_ZjoyBG03Z1qB3Aw66ZJZkoIk-wIHUBqVxqwecJhl-BoQWUbxrHMN82KBxTRTSOPGWj46cmLplGDgiMviQkgb0R...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kuaishou",
  "results": [
    {
      "collected_at": "2026-12-27T14:53:29+00:00",
      "cover_url": "https://p66-ec.becukwai.com/ufile/adsocial/f789f8bb-d9cb-4635-95b5-8dd50c663834.jpg",
      "image_urls": [
        "https://p66-ec.becukwai.com/ufile/adsocial/f789f8bb-d9cb-4635-95b5-8dd50c663834.jpg"
      ],
      "like_count": 7,
      "platform": "kuaishou",
      "product_id": "3853620558032",
      "rank": 1,
      "review_id": "19171067694",
      "sku_id": "89174907255032",
      "tags": [
        "很满意"
      ],
      "text": "不错，很好吃，已经回购好多次了，真的，炒着吃烤着吃，煎着吃都很好吃，而且这次还有好几个组合，还送了那个干爹比前面都要划算好多，值得大家购买。",
      "variant": "【尝新首选】原味+黑椒+藤椒+蒜香各1袋+5根原味+干碟5包",
      "video_urls": []
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].review_id` | Unique identifier for the customer review. |
| `results[].text` | Content of the written review provided by the customer. |
| `results[].image_urls[]` | URL links to photos attached to the review. |
| `results[].like_count` | Total count of likes or upvotes received by the review. |
| `results[].tags[]` | Keywords or category tags associated with the review. |
| `results[].variant` | Name and specification of the product option selected by the customer. |
| `next_page_token` | Cursor token to supply in page_token to retrieve the next page of ten reviews. |

### Notes

- Accepts either a numeric product ID or a full app.kwaixiaodian.com product URL.
- Each page contains 10 reviews; pass next_page_token as page_token to retrieve the next batch.
- Products that do not exist or lack reviews with photos or videos return an empty results array.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kuaishou/reviews.json`](../../../catalog/models/kuaishou/reviews.json) · Store page: https://www.sandbase.ai/model/kuaishou/reviews
