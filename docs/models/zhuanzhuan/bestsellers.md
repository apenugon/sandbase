# Zhuanzhuan Best-Selling Models API: pricing, parameters and code examples

`zhuanzhuan/bestsellers` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fbestsellers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the top-selling product models over the trailing 30 days across categories on Zhuanzhuan, along with sub-rank identifiers and minimum listing prices.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fbestsellers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fbestsellers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/bestsellers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/bestsellers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/bestsellers", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/bestsellers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/bestsellers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `rank_id` | string |  | Read one narrower ranking, such as 440 (Apple): a rank_id in the first row's sub_ranks, used with the same category. Leave it out for the overall list.  |
| `category` | string |  | Which category's bestsellers: phones (default), tablets, computers, cameras, digital, appliances, styluses, computer_accessories, computer_parts, gaming, office or chargers.  |

## Details

This endpoint returns the top 20 best-selling device models on Zhuanzhuan over the previous 30 days for a given category. It outputs sales counts, lowest current listing values, and available sub-rank category IDs. Users can query by product category and filter into specific brand, highlight, or price-tier rankings via rank ID.

### Use cases

- Track secondary-market demand and unit volume trends for consumer electronics.
- Benchmark lowest listing values for popular pre-owned phone models.
- Monitor top-performing brands and price tiers across specific hardware categories.
- Collect sales metrics to guide used-device inventory acquisition.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/bestsellers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Which category's bestsellers: phones (default), tablets, computers, cameras, digital, appliances, styluses, computer_accessories, computer_parts, gaming, office or chargers. |
| `rank_id` | string | No | Read one narrower ranking, such as 440 (Apple): a rank_id in the first row's sub_ranks, used with the same category. Leave it out for the overall list. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bestsellers",
  "count": 20,
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "10530",
      "category_id": "101",
      "collected_at": "2026-12-27T08:48:04+00:00",
      "currency": "CNY",
      "image_url": "https://pic1.zhuanstatic.com/zhuanzh/0eea280d-82cf-4291-9854-1080875e1bfb.jpg",
      "model": "苹果 iPhone 16 Pro Max",
      "model_id": "381412",
      "platform": "zhuanzhuan",
      "price_min": 4528,
      "rank": 1,
      "rank_id": "463",
      "rank_name": "总榜",
      "recommend_label": "月销量400+",
      "rule_label": "根据近30日销量数据排序，每天中午12点更新",
      "sales_count": 457,
      "sales_count_label": "月销量400+",
      "sub_ranks": {
        "brands": [
          {
            "name": "安卓",
            "rank_id": "6840"
          }
        ],
        "highlights": [
          {
            "name": "畅玩游戏",
            "rank_id": "6860"
          }
        ],
        "prices": [
          {
            "name": "1000以下",
            "rank_id": "6421"
          }
        ]
      },
      "title": "苹果 iPhone 16 Pro Max"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].model` | The name and model designation of the ranked product. |
| `results[].model_id` | The internal identifier for the product model. |
| `results[].sales_count` | The number of units sold over the previous 30 days. |
| `results[].price_min` | The lowest current listing price for the model in CNY. |
| `results[].rank` | The numerical ranking position of the model in the list. |
| `results[].sub_ranks` | Available sub-rank groupings and their identifiers for brands, price ranges, and feature highlights. |
| `results[].new_price_label` | A comparative label detailing the difference from original retail value, when available. |
| `results[].image_url` | The direct URL to the product image thumbnail. |

### Notes

- Rankings refresh once daily at 12:00 PM Beijing time.
- Pagination is not supported; each query returns at most 20 models.
- Sub-ranking categories and their corresponding rank IDs appear only within the first result item.
- The limit parameter restricts the count of returned records but does not alter the underlying dataset.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/bestsellers.json`](../../../catalog/models/zhuanzhuan/bestsellers.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/bestsellers
