# Tokopedia Product Buyer Reviews API: pricing, parameters and code examples

`tokopedia/reviews` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Freviews#inspect)

**Price:** from $0.007791 per run, depending on parameters · **Modes:** sync

List buyer reviews, rating scores, review media, and variant tags for a Tokopedia listing using its product ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007791)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/reviews", "product_id": "100520424370"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/reviews', {'product_id': '100520424370'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tokopedia/reviews", {
  "product_id": "100520424370"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tokopedia/reviews", sandbase.Params{
	"product_id": "100520424370",
})
```

Same call via the path form: `POST /v1/api/tokopedia/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest,…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `product_id` | string | yes | A product number such as 100520424370, the id on product rows.  |

## Details

This endpoint returns buyer reviews for a single Tokopedia product, including ratings, feedback text, masked author names, and attached photos. Each call delivers up to 20 reviews along with engagement metrics and pagination tokens. A numeric product ID is required, with optional parameters to sort and paginate through results.

### Use cases

- Analyze customer satisfaction and common quality concerns on individual product listings.
- Inspect customer feedback and satisfaction levels across specific product variants.
- Collect buyer-submitted photos to review real-world product appearance and packaging.
- Track rating trends over time by sorting reviews from newest to oldest.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "100520424370"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | A product number such as 100520424370, the id on product rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest, rating_desc, rating_asc. shop_reviews: newest (default), helpful, rating_desc, rating_asc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1._Z7OdK4r_vrEP0mmrQmoStHmgOUOvxiNyxK0iRPCsIWRF9OcIHI4teVgEzjsvcetTWjcprkL7pUWpVF6T3QQvuU3iMmN8icGzkndjfS8MF2c8m--bxtW8qlZo1Noq_UNKbPUuTwxNm9d9c_gX9g8ZpGZD...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "author_avatar_url": "https://images.tokopedia.net/img/cache/100-square/default_v3-usrnophoto.png",
      "author_name": "H***s",
      "collected_at": "2026-12-27T08:45:42+00:00",
      "id": "2072250452",
      "image_urls": [
        "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/465cdd6078c8472ba2b93ae400adc0d8~tplv-aphluv4xwc-resize-jpeg:600:0.jpeg?lk3s=fddc9f..."
      ],
      "is_anonymous": true,
      "like_count": 0,
      "platform": "tokopedia",
      "posted_at": "2026-04-30T03:17:12+00:00",
      "posted_at_label": "8 bulan lalu",
      "product_id": "100520424370",
      "rank": 1,
      "rating_score": 5,
      "text": "Performa: Bagus banget cepet banget terkoneksinya dan juga pelayanan nya jika terjadi apa-apa bisa konfirmasi sama cs nya dan kualitas bagus dengan harga ter...",
      "total_reviews": 10000,
      "variant_label": "Merah Muda"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the review. |
| `results[].author_name` | Platform-masked name of the reviewer. |
| `results[].rating_score` | Numerical score assigned by the buyer out of 5. |
| `results[].text` | Body text of the customer feedback. |
| `results[].image_urls[]` | URL pointing to an image attached to the review. |
| `results[].variant_label` | Selected product variant purchased by the reviewer. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the review was posted. |
| `results[].like_count` | Number of users who marked the review as helpful. |
| `results[].total_reviews` | Total count of reviews on the listing, displaying 10000 for totals of 10,000 or greater. |
| `next_page_token` | Token to supply in the subsequent call to fetch the next batch of reviews. |

### Notes

- Omit page_token on the initial request and provide next_page_token unchanged on subsequent calls for up to 100 pages.
- Supported values for sort are helpful (default), newest, rating_desc, and rating_asc.
- The total_reviews field caps at 10000 when a product has 10,000 or more total reviews.

### Pricing

$0.007791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/reviews.json`](../../../catalog/models/tokopedia/reviews.json) · Store page: https://www.sandbase.ai/model/tokopedia/reviews
