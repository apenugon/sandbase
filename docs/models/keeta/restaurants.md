# Keeta Delivery Restaurants API: pricing, parameters and code examples

`keeta/restaurants` · data API · Keeta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/keeta.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=keeta%2Frestaurants#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List restaurants and shops offering delivery on Keeta across supported regions by address coordinates or city center.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=keeta%2Frestaurants#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=keeta%2Frestaurants#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "keeta/restaurants"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('keeta/restaurants', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("keeta/restaurants", {});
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
	result, err := c.Run(ctx, "keeta/restaurants", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/keeta/restaurants` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | string |  | Latitude of the delivery address, together with lng. Leave both out for the center of the region's main city.  |
| `lng` | string |  | Longitude of the delivery address, together with lat.  |
| `region` | string |  | Where: hk Hong Kong (default), sa Saudi Arabia, ae United Arab Emirates, qa Qatar, kw Kuwait or bh Bahrain.  |
| `language` | string |  | Language of names and labels, such as en or zh-HK; zh-HK in Hong Kong and en elsewhere when left out.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint lists merchants providing delivery services on Keeta, complete with delivery fees, estimated arrival times, distance, ratings, and promotional offers. It accepts optional latitude and longitude coordinates or defaults to the center of the selected region's main city. Results return in pages of 18 items using cursor tokens.

### Use cases

- Compare delivery fees and estimated arrival times for merchants near specific coordinates.
- Track active merchant discounts and delivery fee promotions across target neighborhoods.
- Catalog cuisine categories and merchant ratings available in different regional markets.
- Analyze restaurant density and price level distributions across supported cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/keeta/restaurants" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Language of names and labels, such as en or zh-HK; zh-HK in Hong Kong and en elsewhere when left out. |
| `lat` | string | No | Latitude of the delivery address, together with lng. Leave both out for the center of the region's main city. |
| `lng` | string | No | Longitude of the delivery address, together with lat. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `region` | string | No | Where: hk Hong Kong (default), sa Saudi Arabia, ae United Arab Emirates, qa Qatar, kw Kuwait or bh Bahrain. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "restaurants",
  "count": 18,
  "next_page_token": "pt1.Xdxun_jjJ3A7nMKvK-YLpO1JF_-MFncZr4k1YvbGEZtyF0oU-QcrxhYbRv3Kal1k4ZEGfFolyKpWU45-FeDNVxRKosa5h59fwZv7yUL55NYl6afpY7kPUjfVwLaHolcj6aX_WLapRDeIFQH3cvJlQOcuW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "keeta",
  "results": [
    {
      "brand_id": "1109",
      "category": "粉麵",
      "city_id": "810001",
      "currency": "HKD",
      "delivery_fee": 10,
      "delivery_time": "20 min",
      "distance": "0.7 km",
      "image_url": "https://img-ap-hongkong.mykeeta.net/sailorfempcpublic/9c8a8bdc5b8338909de73b4ab026796b285361.jpg",
      "is_quick_delivery": false,
      "name": "田記碧街【Ricky帶路🏆🐮馳名牛腩🥇 魚蛋🐟】",
      "original_delivery_fee": 25,
      "parent_category": "快餐小食",
      "platform": "keeta",
      "price_level": "$$",
      "promotion": "即減運費$15",
      "rating": 4.8,
      "rating_scale": 5,
      "region": "HK",
      "shop_id": "389138"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_id` | Unique identifier for the merchant on the platform. |
| `results[].name` | Display name of the restaurant or store. |
| `results[].category` | Specific cuisine or item category assigned to the merchant. |
| `results[].delivery_fee` | Current delivery fee amount in the local currency. |
| `results[].delivery_time` | Estimated duration for delivery to the target location. |
| `results[].distance` | Distance between the target location and the merchant. |
| `results[].rating` | Customer rating score on a 5-point scale. |
| `results[].price_level` | Relative price tier of the merchant indicated by dollar signs. |
| `results[].promotion` | Promotional offers and delivery discounts currently active for the store. |
| `next_page_token` | Opaque token to pass into page_token for retrieving the next page of results. |

### Notes

- Omit lat and lng to target the center of the region's primary city, or supply both together for a custom coordinate.
- Supported regions include hk for Hong Kong, sa for Saudi Arabia, ae for the UAE, qa for Qatar, kw for Kuwait, and bh for Bahrain.
- Responses return 18 records per page; pass next_page_token into page_token on the next request while keeping all other parameters identical.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/keeta/restaurants.json`](../../../catalog/models/keeta/restaurants.json) · Store page: https://www.sandbase.ai/model/keeta/restaurants
