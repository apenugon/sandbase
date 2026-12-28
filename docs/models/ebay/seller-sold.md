# eBay Seller Sold Items API: pricing, parameters and code examples

`ebay/seller-sold` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-sold#inspect)

**Price:** $0.003583 per run in this example (actual price may vary) · **Modes:** sync

List items sold by an eBay seller based on their received feedback records. Takes a seller username or store link with optional keyword filtering and time range constraints.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-sold#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-sold#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/seller-sold", "seller": "musicmagpie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/seller-sold', {'seller': 'musicmagpie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/seller-sold", {
  "seller": "musicmagpie"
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
	result, err := c.Run(ctx, "ebay/seller-sold", sandbase.Params{
		"seller": "musicmagpie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/seller-sold` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | eBay site: ebay.com (default), ebay.co.uk, ebay.de, ebay.com.au, ebay.ca, ebay.fr, ebay.it or ebay.es.  |
| `period` | string |  | all (default), 1m, 6m or 12m for the last 1, 6 or 12 months.  |
| `seller` | string | yes | An eBay seller username such as musicmagpie, or a seller or store page link.  |
| `keyword` | string |  | Keep sales whose title contains these words. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns sold listings and transaction details extracted from an eBay seller's feedback profile. It requires a seller username or store URL, with options to filter by title keyword, time frame, and regional eBay site. Each entry includes item details, sale prices, and the corresponding buyer feedback.

### Use cases

- Analyze recent sales volume and pricing trends for a specific competitor store.
- Track the inventory turnover of specific items by filtering feedback listings by keyword.
- Inspect buyer feedback text alongside transaction amounts to evaluate customer satisfaction per item.
- Monitor price ranges and sold amounts across different regional eBay domains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/seller-sold" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller": "musicmagpie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller` | string | Yes | An eBay seller username such as musicmagpie, or a seller or store page link. |
| `keyword` | string | No | Keep sales whose title contains these words. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `period` | string | No | all (default), 1m, 6m or 12m for the last 1, 6 or 12 months. |
| `site` | string | No | eBay site: ebay.com (default), ebay.co.uk, ebay.de, ebay.com.au, ebay.ca, ebay.fr, ebay.it or ebay.es. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_sold",
  "count": 100,
  "next_page_token": "pt1.A65nTJJfkH9NadeXNS7FcQ1PRNKotPd4CJSn1MDihS851tmTLPKUamsmgpKSvAIK0pfF-IWRwfIH52OF-DMEog-rH2awq3biI3LTaH0fKrSq3GLyL9XJHOyPhhNYRHzrJtbmyYozCAIc6cj0pEYuePgpw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ebay",
  "results": [
    {
      "currency": "GBP",
      "feedback_type": "positive",
      "id": "3157367549019",
      "is_automated": false,
      "item_id": "900083181737",
      "page_max_price": 478.39,
      "page_median_price": 3.48,
      "page_min_price": 2.06,
      "platform": "ebay",
      "price_text": "GBP 20.99",
      "rank": 1,
      "seller_username": "musicmagpie",
      "site": "ebay.com",
      "sold_price": 20.99,
      "text": "All perfect, thank you! Highly recommend!!!",
      "time_label": "Past month",
      "title": "Joseph Haydn: Haydn: Complete String Quartets",
      "url": "https://www.ebay.com/itm/900083181737",
      "username": "e***d",
      "verified_purchase": true
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The listing title of the sold item. |
| `results[].sold_price` | The final sale price recorded for the item. |
| `results[].currency` | The currency code associated with the sale price. |
| `results[].time_label` | The relative time period reported by eBay, such as Past month. |
| `results[].text` | The feedback comment left by the buyer for this transaction. |
| `results[].feedback_type` | The rating category of the feedback, such as positive, neutral, or negative. |
| `results[].item_id` | The unique eBay listing identifier for the sold item. |
| `next_page_token` | A cursor string passed to the page_token parameter to retrieve the next page of results. |

### Notes

- Only transactions that received buyer feedback appear in the results; sales without feedback are omitted.
- To paginate through records, provide the next_page_token from the response as the page_token parameter in subsequent requests.
- The period parameter filters feedback records by all time or across the last 1, 6, or 12 months.
- Each response returns up to 100 sold items per page.

### Pricing

$0.003583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/seller-sold.json`](../../../catalog/models/ebay/seller-sold.json) · Store page: https://www.sandbase.ai/model/ebay/seller-sold
