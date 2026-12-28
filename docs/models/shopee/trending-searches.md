# Shopee Trending Searches API: pricing, parameters and code examples

`shopee/trending-searches` · data API · Shopee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopee%2Ftrending-searches#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List current trending search terms across regional Shopee marketplaces by country code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopee/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopee/trending-searches", {});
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
	result, err := c.Run(ctx, "shopee/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopee/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop…  |

## Details

This API returns active trending search keywords, their ranks, and associated image links for regional Shopee storefronts. It accepts an optional country code and defaults to Singapore when left unspecified. Results reflect platform-ordered keywords refreshed roughly every 30 minutes.

### Use cases

- Track fast-moving consumer search interests across Southeast Asian and Latin American markets.
- Identify high-demand search terms for product title and keyword optimization.
- Monitor sudden spikes in brand and product queries throughout the day.
- Display real-time marketplace search suggestions in seller analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopee/trending-searches" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop link. Configured domain detection includes sg, my, th, ph, vn, br, tw, mx, co, and cl, though a recognized domain does not guarantee data for every region. shop_info, product_specs and reviews accept only tw, vn, sg, my, ph, th, id, br and mx, and shop_info and reviews reject any other value. product_detail, product_specs and reviews usually read the region from the product URL, and a product is only found in its own market. categories, search_suggest and home_feed accept tw, vn, sg, my, ph, th, id, br and mx and default to sg; trending_searches accepts the same except br, where Shopee shows no trending searches. For these four, uppercase codes are accepted and other values are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_searches",
  "count": 35,
  "platform": "shopee",
  "results": [
    {
      "collected_at": "2026-12-27T14:54:59+00:00",
      "image_url": "https://down-sg.img.susercontent.com/file/sg-11134301-824hl-menqhgh8cg043e",
      "keyword": "Apple Official Store iPhone",
      "platform": "shopee",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed query action. |
| `count` | The total number of trending search items returned in the response. |
| `platform` | The e-commerce platform name. |
| `results[]` | The list of trending search keyword entries. |
| `results[].collected_at` | The timestamp indicating when the search keyword entry was captured. |
| `results[].image_url` | The image URL associated with the trending search term. |
| `results[].keyword` | The trending search phrase or term. |
| `results[].platform` | The platform identifier for the item. |
| `results[].rank` | The numerical rank of the keyword in the trending list. |

### Notes

- Supported country codes include tw, vn, sg, my, ph, th, id, and mx; specifying br or unsupported values produces an error.
- Defaults to sg when the country parameter is omitted.
- The API returns between 10 and 35 terms per store without search volume figures.
- Pagination is not supported, though the limit parameter can restrict the number of returned entries.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopee/trending-searches.json`](../../../catalog/models/shopee/trending-searches.json) · Store page: https://www.sandbase.ai/model/shopee/trending-searches
