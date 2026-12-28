# Zhuanzhuan Recent Model Deals API: pricing, parameters and code examples

`zhuanzhuan/model-deals` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmodel-deals#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent completed buyer transactions for a specific device model using its model identifier. Returns transaction amounts, hardware specifications, condition grades, and relative timestamps for up to 40 recent records.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmodel-deals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmodel-deals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/model-deals", "model_id": "129387"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/model-deals', {'model_id': '129387'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/model-deals", {
  "model_id": "129387"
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
	result, err := c.Run(ctx, "zhuanzhuan/model-deals", sandbase.Params{
		"model_id": "129387",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/model-deals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `model_id` | string | yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too.  |

## Details

This endpoint provides the latest completed transactions for a single device model on Zhuanzhuan, ordered from newest to oldest. It requires a model identifier and accepts an optional limit parameter to trim the number of records returned. Results include transaction amounts in CNY, masked buyer names, condition descriptions, and product image links.

### Use cases

- Track market clearing values across different storage tiers and condition grades for a specific phone model.
- Monitor recent transaction frequency and sales activity for secondhand consumer electronics.
- Benchmark inventory valuation against actual completed consumer transaction amounts.
- Analyze resale depreciation patterns by observing transaction values over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/model-deals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_id": "129387"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_id` | string | Yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "model_deals",
  "count": 40,
  "platform": "zhuanzhuan",
  "results": [
    {
      "buyer_name": "用**X",
      "collected_at": "2026-12-27T08:48:05+00:00",
      "currency": "CNY",
      "deal_price": 2228,
      "deal_time_label": "1分钟前",
      "image_url": "https://pic4.zhuanstatic.com/zhuanzh/67460448-ffb4-4e82-9caf-27c04b2d5161.jpg",
      "model_id": "129387",
      "note_label": "仅展示40条购买记录",
      "order_id": "2137107931172117106",
      "platform": "zhuanzhuan",
      "rank": 1,
      "specs_label": "95B 128G 国行"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of transaction records returned in the response. |
| `results[].order_id` | The unique identifier for the completed transaction. |
| `results[].deal_price` | The final transaction amount in Chinese Yuan (CNY). |
| `results[].specs_label` | The condition grade, storage capacity, and regional variant of the item. |
| `results[].deal_time_label` | The relative or text-based time description of when the transaction occurred. |
| `results[].buyer_name` | The platform-masked username of the buyer. |
| `results[].image_url` | The URL of the item image associated with the transaction. |
| `results[].rank` | The sort index of the item, starting at one for the most recent transaction. |

### Notes

- The endpoint returns up to 40 records in a single response and does not support pagination.
- The model_id value can be retrieved from category listings, search outputs, or item detail records.
- The limit parameter restricts the count of returned items but does not fetch additional older transactions.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/model-deals.json`](../../../catalog/models/zhuanzhuan/model-deals.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/model-deals
