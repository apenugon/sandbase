# Xianyu Home Feed Listings API: pricing, parameters and code examples

`xianyu/home-feed` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Fhome-feed#inspect)

**Price:** $0.002979 per run in this example (actual price may vary) · **Modes:** sync

List current recommended items from the Xianyu home feed, with an optional count limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002979 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002979)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fhome-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fhome-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/home-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/home-feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/home-feed", {});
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
	result, err := c.Run(ctx, "xianyu/home-feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/home-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns listings from the first page of the Xianyu home recommendation feed in platform order. Feed items change between successive requests, and no pagination parameters exist. You can supply an optional limit parameter to cap the number of items returned in the response.

### Use cases

- Monitor real-time product recommendations appearing on the Xianyu homepage.
- Track category distribution and pricing patterns across the default marketplace feed.
- Sample user engagement signals by evaluating want counts on featured second-hand goods.
- Observe regional listing trends based on seller city tags displayed in the feed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/home-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "home_feed",
  "count": 20,
  "platform": "xianyu",
  "results": [
    {
      "category_id": "50025387",
      "city": "广州",
      "collected_at": "2026-12-27T15:00:33+00:00",
      "currency": "CNY",
      "free_shipping": true,
      "has_video": false,
      "image_url": "https://img.alicdn.com/bao/uploaded/i1/O1CN01Eq3QwpcDq3G2b8G8_!!4611686018427379728-0-fleamarket.jpg",
      "images": [
        "https://img.alicdn.com/bao/uploaded/i1/O1CN01Eq3QwpcDq3G2b8G8_!!4611686018427379728-0-fleamarket.jpg"
      ],
      "is_auction": false,
      "item_id": "1080830100327",
      "listed_at": "2026-08-31T09:51:25+00:00",
      "platform": "xianyu",
      "price": 52,
      "rank": 1,
      "seller_avatar_url": "https://img.alicdn.com/bao/uploaded/i4/O1CN01JuNruokeHdH21stD_!!4611686018427379728-0-mtopupload.jpg",
      "seller_name": "学***物",
      "title": "Hello Kitty摩天轮八音盒，粉色木质，KT猫+库洛米 Hello Kitty摩天轮八音盒，粉色木质款，KT猫+库",
      "url": "https://www.goofish.com/item?id=1080830100327",
      "want_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of listings returned in the response. |
| `results[].item_id` | Unique identifier for the item. |
| `results[].title` | Title of the listing. |
| `results[].price` | Item price in the specified currency. |
| `results[].rank` | Display position of the item in the feed, starting from 1. |
| `results[].city` | City location associated with the listing by the platform. |
| `results[].seller_name` | Seller username masked by the platform. |
| `results[].want_count` | Number of users who added the listing to their want list. |
| `results[].free_shipping` | Indicates whether the seller includes shipping at no extra cost, when provided by the platform. |

### Notes

- Pagination is not available because the platform only provides the first page of the feed.
- Feed contents change dynamically between requests.
- The limit parameter only truncates the results returned from the current call and does not retrieve extra items.
- Optional fields like listed_at and free_shipping appear only when supplied by the platform.

### Pricing

$0.002979 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/home-feed.json`](../../../catalog/models/xianyu/home-feed.json) · Store page: https://www.sandbase.ai/model/xianyu/home-feed
