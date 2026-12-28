# Trendyol Bought Together Products API: pricing, parameters and code examples

`trendyol/bought-together` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fbought-together#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List complementary products bought together with a target Trendyol item using its product URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fbought-together#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fbought-together#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/bought-together", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/bought-together', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/bought-together", {
  "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"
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
	result, err := c.Run(ctx, "trendyol/bought-together", sandbase.Params{
		"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/bought-together` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves products frequently bought together with a specified Trendyol item. It requires a valid Trendyol product link or numeric product ID. Each result provides pricing, seller data, review metrics, stock indicators, and bookmark statistics.

### Use cases

- Discover bundling opportunities by analyzing frequently paired items.
- Populate store recommendation widgets with real customer co-ordering patterns.
- Track complementary product trends across competing brands on Trendyol.
- Assess cross-category basket combinations to refine catalog merchandising.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/bought-together" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bought_together",
  "count": 20,
  "next_page_token": "pt1.JnkrBMPpO0mSdTVgDat1niEgLIeMJCehxiu_QgTS3NO5WoH0vpdM8l9vbRvJIsmb38L1LnYdeQkG6cGJPTnC8qwjoZ4SAaeZNQfO1Ei3az-G5pnntOkd1gQvAjKfEeWjXXIdMaaVhb1Q5u7yuLlZiJF8y...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "bookmark_count": 5469,
      "brand_id": "25496",
      "brand_name": "Kiwi",
      "category_id": "1772",
      "category_name": "Blender Seti",
      "collected_at": "2026-12-27T08:46:17+00:00",
      "currency": "TRY",
      "id": "1092650857",
      "image_url": "https://cdn.dsmcdn.com/ty1816/prod/QC_PREP/20260127/09/72e9b266-b063-37eb-8b4e-c19ff96b12be/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/ty1816/prod/QC_PREP/20260127/09/72e9b266-b063-37eb-8b4e-c19ff96b12be/1_org_zoom.jpg"
      ],
      "is_fast_delivery": true,
      "is_free_shipping": true,
      "is_in_stock": true,
      "is_official_seller": false,
      "original_price": 1299,
      "platform": "trendyol",
      "price": 1299,
      "rank": 1,
      "rating_score": 4.46,
      "review_count": 317,
      "shop_id": "327785",
      "title": "KHB-4421 Paslanmaz Çelik Bıçaklı El Blenderi | 500 Watt & Sessiz Motor & 1,5 m Güç Kablosu",
      "total_count": 24,
      "url": "https://www.trendyol.com/kiwi/khb-4421-paslanmaz-celik-bicakli-el-blenderi-500-watt-sessiz-motor-1-5-m-guc-kablosu-p-1092650857"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on Trendyol. |
| `results[].title` | Product title as displayed on the platform. |
| `results[].price` | Current selling price in Turkish Lira. |
| `results[].original_price` | Original listed price in Turkish Lira prior to discounts. |
| `results[].bookmark_count` | Total count of users who saved the product to favorites. |
| `results[].rating_score` | Average customer review rating score. |
| `results[].is_in_stock` | Flag indicating whether the item is currently available. |
| `next_page_token` | Pagination token used to fetch the next set of results. |

### Notes

- Supply the url field as a full Trendyol product link or as a standalone numeric product ID.
- Responses return up to 20 items per page; supply next_page_token as page_token to fetch subsequent pages.
- The final page leaves next_page_token empty or omitted.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/bought-together.json`](../../../catalog/models/trendyol/bought-together.json) · Store page: https://www.sandbase.ai/model/trendyol/bought-together
