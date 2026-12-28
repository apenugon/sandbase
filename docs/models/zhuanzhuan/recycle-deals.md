# Zhuanzhuan Recent Trade-Ins API: pricing, parameters and code examples

`zhuanzhuan/recycle-deals` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-deals#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent trade-in transactions and seller reviews across Zhuanzhuan using pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-deals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-deals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/recycle-deals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-deals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/recycle-deals", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/recycle-deals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-deals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |

## Details

This endpoint returns completed device trade-ins across Zhuanzhuan, including device model, agreed transaction amount, transfer method, location, and user reviews. Requests accept an optional pagination token to navigate through sequential pages of records.

### Use cases

- Track secondhand device trade-in pricing trends across popular electronics models.
- Evaluate user satisfaction across postal, doorstep, and store collection methods.
- Analyze geographical distribution of consumer electronics recycling.
- Examine common customer feedback tags regarding inspection speed and pricing fairness.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-deals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_deals",
  "count": 10,
  "next_page_token": "pt1.qjvylXHJ1QFXN0iZ14qUOfw5JWrdkCd1n8tsATiiXV812F5ddlY_7FxyxwL-zOB3gL67JAyJJ1Z9af8X2J33Yo2YKRUVzxEDDGMwgoV_ca-PbfSXl96D-d38eawNcsQ3gCiwnYe7uGgOep4nZ7k6YWExl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "collected_at": "2026-12-27T08:48:12+00:00",
      "currency": "CNY",
      "deal_price": 851,
      "deal_time_label": "2天前",
      "grade_label": "普通好评",
      "id": "444550981581013127",
      "image_urls": [
        "https://pic4.zhuanstatic.com/zhuanzh/5a686fcc-1fd3-40e2-a737-737623700750.jpg"
      ],
      "location": "广东佛山",
      "model": "任天堂 Switch OLED 喷射战士3 限定版",
      "order_id": "2136067165570793500",
      "platform": "zhuanzhuan",
      "posted_at": "2026-12-26T13:47:00+00:00",
      "qc_id": "1242125209",
      "rank": 1,
      "rating_label": "满意",
      "recycle_type_label": "上门回收",
      "tags": [
        "价格公道"
      ],
      "text": "非常满意，因为是限定款还多加了一点钱，打款速度很快"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].model` | The device brand, model, and edition traded in. |
| `results[].deal_price` | The transaction amount in Chinese Yuan received by the seller. |
| `results[].recycle_type_label` | The collection method used, such as doorstep, postal, or in-store collection. |
| `results[].location` | The city and province where the transaction took place. |
| `results[].text` | The feedback comment left by the seller. |
| `results[].tags[]` | Standardized appraisal and service tags selected by the seller. |
| `results[].image_urls[]` | Links to device photos uploaded with the review. |
| `results[].posted_at` | ISO 8601 timestamp when the seller left the review. |
| `next_page_token` | Token to pass as page_token to fetch the next page of records. |

### Notes

- Omit page_token on the first call to retrieve the most recent transactions.
- Each request returns 10 transaction records per page.
- Pass next_page_token back as the page_token value without altering other parameters to view subsequent pages.
- The final page omits next_page_token when no further results remain.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-deals.json`](../../../catalog/models/zhuanzhuan/recycle-deals.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-deals
