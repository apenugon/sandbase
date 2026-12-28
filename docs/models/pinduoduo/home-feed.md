# Pinduoduo Home Feed API: pricing, parameters and code examples

`pinduoduo/home-feed` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fhome-feed#inspect)

**Price:** $0.015 per run in this example (actual price may vary) · **Modes:** sync

List products featured on the standard Pinduoduo mobile home page using page tokens for pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fhome-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fhome-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/home-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/home-feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/home-feed", {});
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
	result, err := c.Run(ctx, "pinduoduo/home-feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/home-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for home_feed and channel_feed. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds about 20…  |

## Details

This endpoint returns the non-personalized product list displayed on the Pinduoduo mobile home page. It yields about 20 items per page and between 80 to 90 items in total across all pages. A page token from a previous response is required to fetch subsequent pages.

### Use cases

- Monitor featured items and pricing displayed on the default mobile landing page.
- Track changes in storefront sales volume labels over time for highlighted inventory.
- Audit service tags and guarantees assigned to front-page promotions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/home-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for home_feed and channel_feed. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds about 20 products and counts as one call; home_feed runs to 80 to 90 products in all, and channel_feed accepts only the last 3 page tokens. The last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "home_feed",
  "count": 20,
  "next_page_token": "pt1.D2Bc4nTaBB57PHbs9iHQ3sqJBs8frYYbWsUNthNFFAvURq2Uvyz2ild9EmLDmmttC4eKM1ZDPSLyDBNv3hUrOlN_w_s_2Okvc35EYtofOOdjm4fe7aOFNu3VcbyaiLX10dlPU97JWyXaTWd6g1CAwVwxu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:42:37+00:00",
      "currency": "CNY",
      "group_member_count": 2,
      "id": "1008362944021",
      "image_urls": [
        "https://img.pddpic.com/open-gw/2024-07-24/5dbe7d9bdbb5857b7c9d687e8b388cf8.jpg"
      ],
      "original_price": 219.9,
      "platform": "pinduoduo",
      "price": 195,
      "rank": 1,
      "sales_count_label": "本店已拼4.9万件",
      "single_buy_price": 218.9,
      "tags": [
        "退货包运费"
      ],
      "title": "外贸出口SOKANY15030热风梳美容美发干卷直4in1卷发棒电动美发梳",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1008362944021"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Pagination token to provide in the subsequent request to fetch the next set of results. |
| `results[].id` | Unique numeric identifier for the product. |
| `results[].title` | Full display title of the product listing. |
| `results[].price` | Active group-buy price for the product denominated in Chinese Yuan (CNY). |
| `results[].single_buy_price` | Price for purchasing the item individually without joining a group buy. |
| `results[].original_price` | Struck-through list price of the product. |
| `results[].group_member_count` | Number of participants required to complete the group-buying tier. |
| `results[].sales_count_label` | Raw text label indicating aggregate sales volume, typically measured across the entire shop. |
| `results[].rank` | Sequential position index of the product across all feed pages. |
| `results[].tags` | List of promotional, service, or guarantee badges applied to the listing. |

### Notes

- Omit page_token on the first call, then pass back next_page_token from the previous response without modifying other parameters.
- The feed contains approximately 80 to 90 total products across all pages, and the final page has no next_page_token.
- Duplicate products from prior pages are omitted, which can cause individual pages to contain fewer than 20 items.
- The listing is not personalized by user and cannot be filtered by category or shop.

### Pricing

$0.015 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/home-feed.json`](../../../catalog/models/pinduoduo/home-feed.json) · Store page: https://www.sandbase.ai/model/pinduoduo/home-feed
