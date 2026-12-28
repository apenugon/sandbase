# Zhuanzhuan Trending Searches API: pricing, parameters and code examples

`zhuanzhuan/trending-searches` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List ranked search box keywords and suggested terms for a specific Zhuanzhuan category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/trending-searches", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns the active search bar keywords, rotating placeholders, and suggested queries for a selected category. It accepts an optional category ID that defaults to phones (101) alongside an optional result limit. Each entry includes its ranking position, tag type, and timestamp.

### Use cases

- Track popular secondhand phone models appearing in the search box.
- Monitor rotating search suggestions across different product categories.
- Identify shifts in consumer interest based on keyword rank changes.
- Collect popular search terms to optimize product descriptions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/trending-searches" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_searches",
  "count": 20,
  "platform": "zhuanzhuan",
  "results": [
    {
      "collected_at": "2026-12-27T08:47:47+00:00",
      "keyword": "vivo iqoo 13",
      "platform": "zhuanzhuan",
      "rank": 1,
      "source_tag": "default"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The API action name executed for this request. |
| `count` | The total number of search keywords returned in the response. |
| `platform` | The marketplace platform name. |
| `results[].collected_at` | The UTC timestamp recording when the keyword entry was gathered. |
| `results[].keyword` | The search term text displayed in the platform's search box. |
| `results[].rank` | The numerical ranking position of the search term, starting from 1. |
| `results[].source_tag` | The origin label of the term, such as 'default' for rotating placeholders or 'recommend' for hot suggestions. |

### Notes

- The category_id parameter defaults to 101 (phones) when omitted.
- This endpoint returns approximately 20 items in a single response and does not support pagination.
- The limit parameter restricts the total number of items returned but does not fetch additional items beyond the default batch.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/trending-searches.json`](../../../catalog/models/zhuanzhuan/trending-searches.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/trending-searches
