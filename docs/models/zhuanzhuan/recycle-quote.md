# Zhuanzhuan Model Trade-In Quotes API: pricing, parameters and code examples

`zhuanzhuan/recycle-quote` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-quote#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up trade-in valuation, price trends, configuration options, and recent completed transactions for a specific device model on Zhuanzhuan.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-quote#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-quote#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/recycle-quote", "model_id": "129387"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-quote', {'model_id': '129387'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/recycle-quote", {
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
	result, err := c.Run(ctx, "zhuanzhuan/recycle-quote", sandbase.Params{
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

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-quote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | How many days heat_trend covers, a whole number from 7 to 365; 30 when left out.  |
| `attrs` | string |  | The configuration to price, such as 10491:678741 (128 GB): attr_pair values from filter_groups, separated by commas. Options you leave out use their defaults; without attrs you get the model's reference price.  |
| `model_id` | string | yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too.  |

## Details

This endpoint returns current trade-in pricing metrics, 16-week price histories, daily popularity indices, and recent deal records for a device model on Zhuanzhuan. Pass a model identifier to inspect base valuations, or supply custom attribute pairs to evaluate a specific hardware configuration. Models that lack an active recycling market return empty results.

### Use cases

- Track weekly trade-in valuation changes for specific smartphone models.
- Evaluate how different storage or regional options affect buyback value.
- Audit recent completed recycling deals and seller transaction timestamps.
- Monitor consumer device demand and liquidity using daily heat trend scores.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-quote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_id": "129387"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_id` | string | Yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too. |
| `attrs` | string | No | The configuration to price, such as 10491:678741 (128 GB): attr_pair values from filter_groups, separated by commas. Options you leave out use their defaults; without attrs you get the model's reference price. |
| `days` | integer | No | How many days heat_trend covers, a whole number from 7 to 365; 30 when left out. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_quote",
  "platform": "zhuanzhuan",
  "results": {
    "applied_attrs": [
      {
        "key": "10491",
        "value": "678742"
      }
    ],
    "collected_at": "2026-12-27T08:48:10+00:00",
    "condition_distribution": [
      {
        "item_name": "机身外壳、边框",
        "percent": 65,
        "top_answer": "外壳完美，无瑕疵【几乎未使用】"
      }
    ],
    "currency": "CNY",
    "filter_groups": [
      {
        "key": "10491",
        "name": "存储容量",
        "options": [
          {
            "attr_pair": "10491:1080730",
            "enabled": true,
            "name": "512G",
            "selected": false,
            "value": "1080730"
          }
        ]
      }
    ],
    "heat_change_ratio": 0.001094,
    "heat_index": 7367.7,
    "heat_trend": [
      {
        "date": "2026-11-27",
        "heat_index": 7359.66
      }
    ],
    "image_url": "https://pic1.zhuanstatic.com/zhuanzh/1b489595-f788-4e52-a570-6cb5bd5841c8.jpg",
    "lead_pct": 99.7,
    "model": "iPhone 15",
    "model_id": "129387",
    "platform": "zhuanzhuan",
    "price_change_ratio": -0.019937,
    "price_explanation": "最近4个完整自然周，成交总额/成交单量加权；2026-11-23至2026-12-20，覆盖4/4周（实际28日）",
    "price_trend": [
      {
        "end_date": "2026-09-06",
        "price": 2548.2,
        "price_max": 3026,
        "price_min": 2253,
        "start_date": "2026-08-31"
      }
    ],
    "recent_deals": [
      {
        "currency": "CNY",
        "dealt_at": "2026-12-27T02:57:11+00:00",
        "price": 1751,
        "seller_name": "纳***舞"
      }
    ],
    "reference_price": 1970.39,
    "updated_date": "2026-12-26"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.reference_price` | The weighted average trade-in price in yuan over the last 4 full calendar weeks. |
| `results.price_change_ratio` | The fractional change in reference price compared to the preceding period. |
| `results.price_trend[]` | Weekly price statistics covering average, minimum, and maximum valuations over 16 weeks. |
| `results.heat_index` | The current platform popularity score for the model. |
| `results.heat_trend[].heat_index` | The daily popularity score recorded for a specific date. |
| `results.filter_groups[].options[].attr_pair` | The key-value identifier pair representing a specific hardware attribute like storage capacity or color. |
| `results.applied_attrs[]` | The active configuration attributes used to calculate the returned quote. |
| `results.condition_distribution[].top_answer` | The most common wear or cosmetic condition reported for a device component. |
| `results.recent_deals[].price` | The completed transaction amount in yuan for a recent recycling deal. |

### Notes

- Supply attr_pair values as comma-separated strings in attrs to price non-default configurations.
- The days parameter accepts an integer from 7 to 365 and defaults to 30 for the heat trend series.
- Models without an active trade-in market, such as standalone cameras, return an empty result set.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-quote.json`](../../../catalog/models/zhuanzhuan/recycle-quote.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-quote
