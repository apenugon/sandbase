# Tokopedia Today's Deals API: pricing, parameters and code examples

`tokopedia/deals` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fdeals#inspect)

**Price:** from $0.007188 per run, depending on parameters · **Modes:** sync

List discounted products and active promotions from Tokopedia's daily deals showcase by category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007188)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/deals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/deals', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tokopedia/deals", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tokopedia/deals", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tokopedia/deals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string |  | One tab of today's deals: all (default), all_promos (the Semua Promo tab, about 20 products), food_drink, health, home_kitchen, electronics, beauty.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves daily deals and promotional listings featured on Tokopedia, including pricing, discount rates, ratings, and merchant details. Requests can target specific product categories such as electronics, health, and beauty. Results are delivered in batches of up to 20 items per page.

### Use cases

- Track daily price drops and discount percentages across specific product categories.
- Aggregate featured deal links and images for promotional catalog feeds.
- Monitor merchant participation and sales velocity across ongoing marketplace promos.
- Compare standard listing prices against promotional deal prices to evaluate discount depth.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/deals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | One tab of today's deals: all (default), all_promos (the Semua Promo tab, about 20 products), food_drink, health, home_kitchen, electronics, beauty. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "deals",
  "count": 20,
  "next_page_token": "pt1.GCNyZU_o9NgTSwiRzAcBAS9N8Lj7llET-fohiJiuXcdfjkKn4vs1gCOcPa6KENNsszvk3I-dmAE1jYywnnxKQ3D4tUxG4zy6BI14747Ve4SKjJSWR65SF1gPXyNhezJrMpP0k9gE4Hb2B5tNLkjsAPOQf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "badges": [
        "HAMMERSTOUT"
      ],
      "category_id": "1834",
      "collected_at": "2026-12-27T08:45:55+00:00",
      "currency": "IDR",
      "discount_percent": 56,
      "id": "103226750805",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/b4934e1e13d04450bd82260665d9dd94~tplv-aphluv4xwc-white-pad-v1:200:200.jpeg?lk3s=67a...",
      "is_in_stock": true,
      "location": "Kota Bandung",
      "original_price": 750000,
      "platform": "tokopedia",
      "price": 327500,
      "product_key": "hammerstout-osh-zipper-hoodie-1735049649551214125-1735049813671118381",
      "rank": 1,
      "rating_score": 5,
      "review_count": 3,
      "sales_count_label": "11 terjual",
      "shop_domain": "hammerstout",
      "shop_id": "3715070",
      "shop_name": "HAMMERSTOUT",
      "shop_tier": 2,
      "shop_url": "https://www.tokopedia.com/hammerstout",
      "title": "Hammerstout - Osh - Zipper Hoodie",
      "total_count": 96,
      "url": "https://www.tokopedia.com/hammerstout/hammerstout-osh-zipper-hoodie-1735049649551214125-1735049813671118381"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on the platform. |
| `results[].title` | Full title of the promotional product. |
| `results[].price` | Current promotional price in Indonesian Rupiah (IDR). |
| `results[].original_price` | Strikethrough price in IDR prior to the applied discount. |
| `results[].discount_percent` | Discount percentage calculated from the original price. |
| `results[].sales_count_label` | Sold item count formatted as text by the platform. |
| `results[].shop_name` | Name of the store listing the product. |
| `results[].location` | City or administrative area of the seller. |
| `next_page_token` | Token to pass into the next request to fetch the subsequent page of results. |

### Notes

- Omit page_token on the first call, then pass back next_page_token without altering category parameters to browse up to 50 pages.
- The fields original_price and discount_percent appear only when an item displays a crossed-out standard price.
- Category values are restricted to all, all_promos, food_drink, health, home_kitchen, electronics, and beauty.

### Pricing

$0.007188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/deals.json`](../../../catalog/models/tokopedia/deals.json) · Store page: https://www.sandbase.ai/model/tokopedia/deals
