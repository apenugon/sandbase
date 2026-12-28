# Tokopedia Store Reviews API: pricing, parameters and code examples

`tokopedia/shop-reviews` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-reviews#inspect)

**Price:** $0.006478 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews across all products sold by a Tokopedia store, with optional filters for ratings, topics, and media.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006478 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006478)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-reviews", "shop": "ky-fast-indonesia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-reviews', {'shop': 'ky-fast-indonesia'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/shop-reviews", {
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
	result, err := c.Run(ctx, "tokopedia/shop-reviews", sandbase.Params{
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

Same call via the path form: `POST /v1/api/tokopedia/shop-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number.  |
| `sort` | string |  | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest,…  |
| `topic` | string |  | Keep reviews that mention one topic: quality, service, packaging, price, as_described, delivery.  |
| `rating` | integer |  | Keep reviews with this many stars, a whole number from 1 to 5.  |
| `has_media` | string |  | true keeps reviews with photos or videos.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves customer reviews and ratings across an entire Tokopedia shop catalog. It requires a shop domain, store URL, or shop ID, returning 20 reviews per page sorted by newest first by default. Results include review text, star ratings, reviewer handles, attached media, and the specific product and variant reviewed.

### Use cases

- Monitor buyer sentiment and recurring feedback across a merchant's entire inventory.
- Inspect customer-uploaded images and videos for product quality audits.
- Track low-score reviews and seller responses to evaluate customer service performance.
- Analyze common review topics such as delivery speed, packaging, and item accuracy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ky-fast-indonesia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number. |
| `has_media` | string | No | true keeps reviews with photos or videos. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `rating` | integer | No | Keep reviews with this many stars, a whole number from 1 to 5. |
| `sort` | string | No | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest, rating_desc, rating_asc. shop_reviews: newest (default), helpful, rating_desc, rating_asc. |
| `topic` | string | No | Keep reviews that mention one topic: quality, service, packaging, price, as_described, delivery. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_reviews",
  "count": 20,
  "next_page_token": "pt1.FR-sqVp7fySVlyl_zu58YKG3l88QXiRULtEPbYDeruxX4mqxsI2w3kogdXTcVuzBPjesV07WzOK-_9wDyyhLUa-fljFWzCa4y7FzHRWn8Ya5UGeqyPSLnZWlTBWkah72X5XT4LLhb-ypWJPdjrNuBSJiq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "author_avatar_url": "https://images.tokopedia.net/img/cache/100-square/default_v3-usrnophoto.png",
      "author_name": "K***f",
      "collected_at": "2026-12-27T08:45:57+00:00",
      "id": "2470377698",
      "image_urls": [
        "https://p19-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/1a670e7160b14cc5a576845cc132a538~tplv-aphluv4xwc-resize-jpeg:600:0.jpeg?lk3s=fddc9f..."
      ],
      "is_anonymous": true,
      "like_count": 0,
      "platform": "tokopedia",
      "posted_at_label": "Hari ini",
      "product_id": "100520058532",
      "product_image_url": "https://images.tokopedia.net/img/cache/200-square/aphluv/1997/1/1/57eb485662474a34b7b05f1028fb16f3~.jpeg",
      "product_title": "KY X55 Earphone Tidur Suara Stereo Level HiFi, Tahan Air iPX5, Mikrofon Internal, ENC Noise Reduction Layar Digital Cerdas Kontrol Sentuh untuk iPhone dan An...",
      "product_url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-...",
      "rank": 1,
      "rating_score": 5,
      "shop_id": "7496156860489960224",
      "text": "Bagus, berfungsi dengan baik n dapat harga disct.. thank seller..",
      "total_reviews": 10000,
      "variant_label": "Hitam",
      "video_urls": []
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the review. |
| `results[].rating_score` | Rating score out of 5 stars given by the customer. |
| `results[].text` | Review text submitted by the buyer. |
| `results[].product_id` | Identifier of the reviewed product. |
| `results[].product_title` | Title of the product associated with the review. |
| `results[].variant_label` | Specific variation or option chosen by the buyer, such as color or size. |
| `results[].image_urls[]` | Web address of a photo uploaded with the review. |
| `results[].posted_at_label` | Time label indicating when the review was posted as formatted by the platform. |
| `results[].total_reviews` | Total count of reviews matching the selected filters, reporting 10000 when 10,000 or more exist. |
| `next_page_token` | Token used to retrieve the next page of results. |

### Notes

- The shop parameter accepts a store domain, a full store URL, or a numeric store ID.
- To retrieve subsequent pages, supply next_page_token into page_token while keeping all other parameters identical, up to a maximum of 100 pages.
- Each call returns up to 20 reviews per page; the final page returns no next_page_token.

### Pricing

$0.006478 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-reviews.json`](../../../catalog/models/tokopedia/shop-reviews.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-reviews
