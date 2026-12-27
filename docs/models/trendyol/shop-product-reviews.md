# Trendyol Store Product Reviews API: pricing, parameters and code examples

`trendyol/shop-product-reviews` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-product-reviews#inspect)

**Price:** from $0.004791 per run, depending on parameters · **Modes:** sync

List product reviews across all items sold by a Trendyol store using a shop ID or store URL. Returns review text, scores, timestamps, product details, and aggregate store-level rating statistics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/shop-product-reviews", "shop": "968"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/shop-product-reviews', {'shop': '968'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("trendyol/shop-product-reviews", {
  "shop": "968"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "trendyol/shop-product-reviews", sandbase.Params{
	"shop": "968",
})
```

Same call via the path form: `POST /v1/api/trendyol/shop-product-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves product reviews for all inventory listed by a specific Trendyol merchant. It requires a store identifier or store URL, returning 20 reviews per page alongside product metadata and overall store rating distributions. Subsequent pages are retrieved using the pagination token.

### Use cases

- Analyze customer feedback across a competitor's complete catalog on Trendyol.
- Track store-wide product rating distributions and total comment volumes over time.
- Identify frequently praised or criticized items sold by a specific merchant.
- Gather buyer review text and user-submitted images for sentiment analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/shop-product-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "968"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_product_reviews",
  "count": 20,
  "next_page_token": "pt1.HThAk7UuEYeRdtV2DxwH_P1aqDuvzYqNdxLcwJ0TRb-9VaYwq3VqNRSJv8Q3m6Fz1yNTTsTrJDEsqU9Wi_LQNIl9aKuNacqc8uFxzrLAED2X9ZbPxSnskwO8mvz5f00TOOHT-AB3Vtw7MFormVKk5I8jt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "author_name": "G** G**",
      "average_rating": 4.4,
      "collected_at": "2026-12-27T08:46:22+00:00",
      "edited_at": "2026-12-27T08:44:39+00:00",
      "id": "695893663",
      "image_urls": [],
      "is_verified_purchase": true,
      "language": "tr",
      "like_count": 0,
      "platform": "trendyol",
      "posted_at": "2026-12-27T08:43:36+00:00",
      "product_id": "798139793",
      "product_image_url": "https://cdn.dsmcdn.com/mnresize/-/-/ty1139/product/media/images/prod/PIM/20240119/11/9cd6df3a-7431-41ef-94f5-e1513f3edbaa/1_org_thumb.jpg",
      "product_price": 343.49,
      "product_title": "Kadın Siyah Tam Balıkçı Kalın Fitilli Mini Elbise ELB-19002025",
      "product_url": "https://www.trendyol.com/olalook/kadin-siyah-tam-balikci-kalin-fitilli-mini-elbise-elb-19002025-p-798139793?boutiqueId=691374&merchantId=968",
      "rank": 1,
      "rating_distribution": {
        "1": 102005,
        "2": 39684,
        "3": 75483,
        "4": 131125,
        "5": 904004
      },
      "rating_score": 1,
      "shop_id": "968",
      "text": "Bedenimi almama rağmen kalıbı çok dar geldi . Elbise sürekli toplanıyor o da çok rahatsız edici",
      "total_comment_count": 169438,
      "total_rating_count": 1252301
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the review. |
| `results[].rating_score` | Product score given by the reviewer, on a scale of 1 to 5. |
| `results[].text` | Written review content from the customer. |
| `results[].posted_at` | Timestamp when the review was submitted. |
| `results[].product_id` | Unique identifier of the specific product being reviewed. |
| `results[].product_title` | Title of the reviewed product. |
| `results[].product_price` | Price of the reviewed product at collection time. |
| `results[].image_urls[]` | Direct URLs to photos attached by the reviewer. |
| `results[].rating_distribution` | Count of 1- to 5-star ratings summed across all products sold by the store. |
| `next_page_token` | Token to pass as page_token in the subsequent request to fetch the next batch of results. |

### Notes

- The shop parameter accepts either a numeric store ID (such as 968) or a full Trendyol store link containing -m-<number> or mid=<number>.
- Results return up to 20 reviews per page.
- For pagination, pass next_page_token as page_token with all other parameters unchanged; the final page omits next_page_token.
- This endpoint covers product reviews; merchant service and delivery feedback require separate store review endpoints.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/shop-product-reviews.json`](../../../catalog/models/trendyol/shop-product-reviews.json) · Store page: https://www.sandbase.ai/model/trendyol/shop-product-reviews
