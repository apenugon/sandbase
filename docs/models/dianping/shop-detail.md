# Dianping Shop Details API: pricing, parameters and code examples

`dianping/shop-detail` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fshop-detail#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive shop profile data, ratings, business hours, and popular dishes from Dianping using a shop URL or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fshop-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fshop-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/shop-detail", "url": "https://www.dianping.com/shop/57770318"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/shop-detail', {'url': 'https://www.dianping.com/shop/57770318'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/shop-detail", {
  "url": "https://www.dianping.com/shop/57770318"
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
	result, err := c.Run(ctx, "dianping/shop-detail", sandbase.Params{
		"url": "https://www.dianping.com/shop/57770318",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/shop-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On shop_detail: a shop ID such as 57770318 or a shop link such as https://www.dianping.com/shop/57770318. On note_detail: a note ID (digits) or a note link such as https://m.dianping.com/discovery/2414585861. Other…  |

## Details

This endpoint extracts full profile details for a specific Dianping business listing. It returns ratings, category labels, location coordinates, operating hours, and top dish recommendations. Queries accept either a direct Dianping shop URL or a numerical shop identifier.

### Use cases

- Extract structured business information and operating hours for local commercial venues.
- Track customer review scores across categories like taste, environment, and service.
- Gather top-rated dish recommendations and menu photos for restaurant analysis.
- Map store locations using geographic coordinates in the GCJ-02 format.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/shop-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dianping.com/shop/57770318"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On shop_detail: a shop ID such as 57770318 or a shop link such as https://www.dianping.com/shop/57770318. On note_detail: a note ID (digits) or a note link such as https://m.dianping.com/discovery/2414585861. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_detail",
  "platform": "dianping",
  "results": {
    "address_label": "李纲中路2******",
    "avg_price": 26,
    "avg_price_label": "¥26/人",
    "branch_count": 0,
    "branch_shop_ids": [],
    "business_status_label": "营业中",
    "category": "快餐简餐",
    "category_id": "210",
    "city_id": "1004",
    "collected_at": "2026-12-27T08:38:26+00:00",
    "currency": "CNY",
    "deal_count": 2,
    "detail_source": "dianping_page",
    "full_name": "阿东永安粿条",
    "has_deals": true,
    "has_queue": false,
    "has_takeaway": true,
    "id": "57770318",
    "image_url": "http://p0.meituan.net/biztone/741b66cd9f7ab02003fe4db6c4d5d1f5390596.jpg%40750w_1e_1l%7Cwatermark%3D0.webp",
    "latitude": 26.393961,
    "longitude": 117.791512,
    "menu_image_count": 7,
    "menu_image_urls": [
      "https://p0.meituan.net/ugcshaitu/78299b4763b5106cbfea68587e4170b9741379.jpg"
    ],
    "name": "阿东永安粿条",
    "neighborhood": "金鼎城/步行街",
    "opening_hours_label": "周一至周日\n07:30-03:00",
    "phone_label": "13*****",
    "phones": [],
    "photo_count": 1260,
    "photo_count_label": "1260",
    "platform": "dianping",
    "rank_label": "2026年上榜餐厅",
    "rating": 4,
    "rating_categories": [
      {
        "name": "口味",
        "rating": 4
      }
    ],
    "rating_scale": 5,
    "rating_star_label": "4星",
    "recommended_dish_count": 93,
    "recommended_dishes": [
      {
        "dish_id": "658682733",
        "image_url": "https://qcloud.dpfile.com/pc/F5n_0yfIqXrtqJCdHbBlOoaXK-c8BbeewyJ_h3z-5TGFff-3Vpg1uQyjg14tVv6erN2OTQBCkke2ZGfpZ5SDFFEuLYk00OmSS1IdNpm8K8sG4JN9RIm2mTKcbLtc2o2v...",
        "name": "活肉",
        "recommend_count": 18
      }
    ],
    "url": "https://www.dianping.com/shop/57770318",
    "video_count": 228
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique identifier of the Dianping shop. |
| `results.name` | The primary business name displayed on the shop listing. |
| `results.category` | The primary business category classification assigned to the venue. |
| `results.rating` | The overall customer rating score out of five. |
| `results.rating_categories[]` | Category-specific review scores covering aspects like taste, environment, and service. |
| `results.avg_price` | The estimated average spend per customer in Chinese Yuan. |
| `results.latitude` | The latitude coordinate of the shop location based on the GCJ-02 coordinate system. |
| `results.longitude` | The longitude coordinate of the shop location based on the GCJ-02 coordinate system. |
| `results.recommended_dishes[]` | Top recommended menu items including dish names, IDs, recommendation counts, and images. |
| `results.detail_source` | The origin of the detail data, indicating whether it came from Dianping or Meituan. |

### Notes

- Accepts a shop ID string or full URL from dianping.com desktop or mobile links.
- Visitor views contain partially masked phone numbers and street addresses.
- Closed locations return missing rating and pricing data, and individual user reviews are not provided.
- Hotels sourced from must_stay_list do not have standard shop pages and return empty results.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/shop-detail.json`](../../../catalog/models/dianping/shop-detail.json) · Store page: https://www.sandbase.ai/model/dianping/shop-detail
