# Kuaishou Shop Details API: pricing, parameters and code examples

`kuaishou/shop-info` · data API · Kuaishou · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kuaishou.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kuaishou%2Fshop-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up performance metrics, review tags, total sales, and search trends for a specific Kuaishou shop using a seller ID or shop URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kuaishou/shop-info", "seller_id": "1724232032"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kuaishou/shop-info', {'seller_id': '1724232032'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kuaishou/shop-info", {
  "seller_id": "1724232032"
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
	result, err := c.Run(ctx, "kuaishou/shop-info", sandbase.Params{
		"seller_id": "1724232032",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kuaishou/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string | yes | Shop ID, which is the seller's numeric user ID, such as 1724232032 (the seller_id of a product_detail or shopping_rank row), or the shop's app.kwaixiaodian.com link. An account without a shop returns an empty result.  |

## Details

This endpoint returns store details and customer evaluation metrics for an individual Kuaishou merchant. It provides overall shop ratings, follower totals, estimated units sold, review tags, and popular search terms within the store. Requests require either a numeric seller ID or a direct shop link.

### Use cases

- Monitor competitor store ratings and estimated sales volume on Kuaishou.
- Track top customer review feedback tags to assess merchant service quality.
- Analyze trending in-store search keywords to detect popular merchant inventory.
- Verify store metrics and reputation scores before establishing brand partnerships.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kuaishou/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "1724232032"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | Shop ID, which is the seller's numeric user ID, such as 1724232032 (the seller_id of a product_detail or shopping_rank row), or the shop's app.kwaixiaodian.com link. An account without a shop returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "kuaishou",
  "results": {
    "collected_at": "2026-12-27T14:53:29+00:00",
    "follower_count": 312000,
    "follower_count_estimated": true,
    "hot_search_words": [
      "大嘴鳄老式蒜肠"
    ],
    "live_stream_id": "15164551924",
    "logo_url": "https://p66.a.yximgs.com/uhead/AB/2023/02/01/15/BMjAyMzAyMDExNTU5MDFfMTcyNDIzMjAzMl8yX2hkMjc0Xzg3NQ==_s.jpg",
    "platform": "kuaishou",
    "repeat_buyer_count_label": "273.5万",
    "review_tags": [
      {
        "count": 2511401,
        "label": "251.1万人说“值得买”",
        "name": "值得买",
        "tag_id": "5"
      }
    ],
    "seller_id": "1724232032",
    "shop_name": "大嘴鳄旗舰店",
    "shop_score": 4.92,
    "shop_score_level": "优秀",
    "sold_count": 15661000,
    "sold_count_estimated": true,
    "star_level": 5,
    "url": "https://app.kwaixiaodian.com/page/kwaishop-c-shop-detail?sellerId=1724232032"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_name` | The official display name of the storefront. |
| `results.seller_id` | The unique numeric identifier of the merchant. |
| `results.shop_score` | The overall customer experience rating assigned to the store. |
| `results.sold_count` | The total number of items sold by the shop. |
| `results.sold_count_estimated` | Indicates whether the returned sold count is rounded by the platform. |
| `results.follower_count` | The total number of users following the shop. |
| `results.hot_search_words[]` | A search keyword frequently queried by users within the shop. |
| `results.review_tags[].name` | The label of a customer evaluation category. |
| `results.repeat_buyer_count_label` | The formatted text representing the volume of returning customers. |

### Notes

- The seller_id parameter accepts either a numeric user identifier or a full app.kwaixiaodian.com link.
- User accounts that do not operate a shop return an empty result object.
- Numerical counts such as follower_count and sold_count are often rounded by the platform, which is flagged by corresponding _estimated boolean fields.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kuaishou/shop-info.json`](../../../catalog/models/kuaishou/shop-info.json) · Store page: https://www.sandbase.ai/model/kuaishou/shop-info
