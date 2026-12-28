# Meituan Shop Photo Album API: pricing, parameters and code examples

`meituan/shop-photos` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fshop-photos#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List photos from a Meituan merchant album by providing a shop ID or store link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fshop-photos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fshop-photos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/shop-photos", "url": "1948692"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/shop-photos', {'url': '1948692'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/shop-photos", {
  "url": "1948692"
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
	result, err := c.Run(ctx, "meituan/shop-photos", sandbase.Params{
		"url": "1948692",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/meituan/shop-photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The shop: its Meituan shop ID, a digit string such as 1017683353 (the shop_id on must_eat_list and must_play_list rows), or a Meituan shop link such as https://www.meituan.com/shop/1017683353 or…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the photo gallery of a specific Meituan merchant, categorized into types such as dishes, interior environment, and price lists. It accepts a numeric shop ID or a direct Meituan store URL. Each record includes full-size image links, category ranks, and descriptions.

### Use cases

- Extract dish images and labels to display food options in local dining directories.
- Review restaurant interior and environment photos to verify seating layout and store atmosphere.
- Differentiate merchant-uploaded official photos from general gallery submissions.
- Collect price list photos to monitor merchant menu pricing and offerings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/shop-photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1948692"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The shop: its Meituan shop ID, a digit string such as 1017683353 (the shop_id on must_eat_list and must_play_list rows), or a Meituan shop link such as https://www.meituan.com/shop/1017683353 or https://i.meituan.com/poi/1017683353. Links from other sites and other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_photos",
  "count": 72,
  "platform": "meituan",
  "results": [
    {
      "collected_at": "2026-12-27T08:41:45+00:00",
      "description": "海胆刺身",
      "image_url": "https://img.meituan.net/msmerchant/a941c2744150bdbe486c643596a7bf47228413.jpg",
      "is_official": true,
      "photo_type": "dish",
      "photo_type_label": "菜品",
      "platform": "meituan",
      "rank": 1,
      "shop_id": "1948692"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of photo items returned in the response. |
| `results[].description` | Caption or item name associated with the photo, such as the dish name. |
| `results[].image_url` | Direct URL to the full-size image file. |
| `results[].is_official` | Indicates whether the image was uploaded directly by the shop merchant. |
| `results[].photo_type` | Category code of the photo, such as dish, environment, or price_list. |
| `results[].photo_type_label` | Localized display label corresponding to the photo category. |
| `results[].rank` | Sorting position of the photo within its specific category. |
| `results[].shop_id` | Numeric Meituan identifier for the shop. |

### Notes

- The url parameter accepts raw numeric shop IDs as well as web or mobile Meituan shop URLs.
- A single call outputs the full photo album without pagination, displaying at most 20 photos per category.
- Invalid shop IDs or stores without an album yield an empty results array.
- Setting the limit parameter restricts the total count of returned photo objects.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/shop-photos.json`](../../../catalog/models/meituan/shop-photos.json) · Store page: https://www.sandbase.ai/model/meituan/shop-photos
