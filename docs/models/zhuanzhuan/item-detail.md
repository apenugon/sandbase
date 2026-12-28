# Zhuanzhuan Item Details and Inspection Report API: pricing, parameters and code examples

`zhuanzhuan/item-detail` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fitem-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up complete product specifications, pricing, seller statistics, and quality inspection reports for a Zhuanzhuan listing using an item URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fitem-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fitem-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/item-detail", "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/item-detail', {'url': 'https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/item-detail", {
  "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953"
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
	result, err := c.Run(ctx, "zhuanzhuan/item-detail", sandbase.Params{
		"url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/item-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message.…  |

## Details

This endpoint delivers full information for a single Zhuanzhuan item, including title, description, pricing, condition rating, and seller statistics. It also returns the official quality control inspection report detailing component test results when present. The request requires an item link, raw item ID, or a copied platform share message.

### Use cases

- Track resale valuations and discount margins for pre-owned electronics.
- Inspect battery health, cosmetic flaws, and hardware test results from official quality reports.
- Evaluate merchant reliability through registration age, active listings, and feedback metrics.
- Verify real-time stock and sales status for catalog monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/item-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "item_detail",
  "platform": "zhuanzhuan",
  "results": {
    "brand_id": "10530",
    "category_id": "101",
    "category_ids": [
      "101"
    ],
    "city": "抚州",
    "collect_count": 0,
    "collected_at": "2026-12-27T08:47:44+00:00",
    "comment_count": 0,
    "condition": "95新",
    "cost_performance_label": "性价比解读：该商品价格偏低，品质适中，值得入手！",
    "currency": "CNY",
    "discount_amount": 140,
    "discount_label": "9.6折",
    "final_price": 3208,
    "image_url": "https://pic6.zhuanstatic.com/zhuanzh/fa0b6c9c-87f4-4c21-b914-0b19dac94fa9.jpg",
    "images": [
      "https://pic6.zhuanstatic.com/zhuanzh/fa0b6c9c-87f4-4c21-b914-0b19dac94fa9.jpg"
    ],
    "is_in_stock": true,
    "is_sold": false,
    "item_id": "2134947309816189953",
    "location": "抚州 临川",
    "model": "iPhone 15 Pro",
    "model_id": "129388",
    "original_price": 3348,
    "platform": "zhuanzhuan",
    "price": 3348,
    "qc_report": {
      "check_groups": [
        {
          "fail_label": "1项",
          "failed_items": [
            {
              "name": "外壳外观痕迹",
              "result": "掉漆/磨损"
            }
          ],
          "title": "外观检测",
          "total_label": "5项"
        }
      ],
      "conditions": [
        {
          "name": "电池健康值",
          "value": "95%-100%"
        }
      ],
      "engineer_name": "陈*鹏",
      "engineer_title": "验机师",
      "imei_masked": "358*****833",
      "inspected_at": "2026-12-21",
      "params": [
        {
          "name": "SIM卡",
          "value": "支持双卡"
        }
      ],
      "qc_id": "1240121815",
      "summary": "请注意：该机外观请参考真机实拍图，商品检测拆修情况目前仅针对部件有第三方拆修情况进行检测，对于厂家官方的维修因技术原因无法进行判断，检测结果详见验机报告。",
      "warranty_label": "售后安心：支持7天无理由退货，退货包运费，整机一年质保"
    },
    "rank_label": "2000-4000元苹果手机热销榜·第3名",
    "seller_avatar_url": "https://pic3.zhuanstatic.com/zhuanzh/2d7e0ad9-1272-47ba-b5fc-600b4eb31af6.jpg",
    "seller_id": "1526102172100465664",
    "seller_item_count": 68492,
    "seller_name": "九**一",
    "seller_positive_count": 27276018,
    "seller_registered_days": 1687,
    "seller_response_rate_label": "近期回复100%",
    "short_title": "苹果 iPhone 15 Pro",
    "status": "on_sale",
    "tags": [
      "电池健康95%+"
    ],
    "text": "苹果\n请注意：该机外观请参考真机实拍图，商品检测拆修情况目前仅针对部件有第三方拆修情况进行检测，对于厂家官方的维修因技术原因无法进行判断，检测结果详见验机报告。",
    "title": "95新 iPhone 15 Pro 128G 黑色钛金属 国行 全网通",
    "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953",
    "view_count": 46
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.item_id` | Unique numeric identifier for the listing. |
| `results.title` | Full title of the product listing. |
| `results.final_price` | Current listing price after applied discounts. |
| `results.condition` | Cosmetic condition grade assigned to the second-hand item. |
| `results.images[]` | List of URLs for product photos. |
| `results.status` | Availability status of the item on the platform. |
| `results.seller_id` | Platform identifier for the seller account. |
| `results.seller_registered_days` | Total days elapsed since the seller account registered. |
| `results.qc_report.check_groups[].failed_items[]` | Defects or component replacements flagged during official quality inspection. |
| `results.qc_report.conditions[]` | Hardware metrics and diagnostic values recorded by the inspection engineer. |

### Notes

- The url parameter accepts a complete item link, a raw numeric item ID, or a full shared text string containing the link.
- The qc_report field returns null for items that did not undergo official platform inspection.
- Seller display names and device IMEI values contain platform-applied character masking.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/item-detail.json`](../../../catalog/models/zhuanzhuan/item-detail.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/item-detail
