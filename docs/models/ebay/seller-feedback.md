# eBay Seller Feedback API: pricing, parameters and code examples

`ebay/seller-feedback` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-feedback#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

Look up feedback comments, detailed seller ratings, and historical score metrics for an eBay seller by username.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-feedback#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-feedback#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/seller-feedback", "username": "musicmagpie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/seller-feedback', {'username': 'musicmagpie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/seller-feedback", {
  "username": "musicmagpie"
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
	result, err := c.Run(ctx, "ebay/seller-feedback", sandbase.Params{
		"username": "musicmagpie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/seller-feedback` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Pagination cursor: pass the previous response's nextCursor; omit for the first page.  |
| `username` | string | yes | eBay seller username, as in https://www.ebay.com/usr/<username>, e.g. musicmagpie. eBay Search and eBay Product return it as sellerName.  |

## Details

This endpoint returns feedback comments, detailed performance ratings, and aggregate review counts across 1, 6, and 12 months for an eBay seller. It requires a seller username and provides cursor-based pagination to browse historical entries.

### Use cases

- Evaluate seller reliability and fulfillment quality before placing orders.
- Monitor recent buyer sentiment and recurring product complaints for a competitor's store.
- Track detailed ratings such as item description accuracy and shipping speed over time.
- Audit automated versus manual feedback entries across a merchant's sales history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/seller-feedback" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "musicmagpie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | eBay seller username, as in https://www.ebay.com/usr/<username>, e.g. musicmagpie. eBay Search and eBay Product return it as sellerName. |
| `cursor` | string | No | Pagination cursor: pass the previous response's nextCursor; omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "accurateDescriptionRating": 4.9,
    "communicationRating": 5,
    "items": [
      {
        "automated": false,
        "comment": "Exciting and well produced. Very prompt delivry.",
        "feedbackId": "3157173608019",
        "from": "j***o",
        "fromFeedbackScore": 2392,
        "itemCurrency": "GBP",
        "itemId": "301243682635",
        "itemPrice": 2.17,
        "itemTitle": "The Brave One DVD (2008) Jodie Foster, Jordan (DIR) cert 18 Fast and FREE P & P",
        "rating": "positive",
        "timeframe": "Past month",
        "verifiedPurchase": true
      }
    ],
    "negativeLast12Months": 9077,
    "negativeLast6Months": 5201,
    "negativeLastMonth": 1145,
    "neutralLast12Months": 13246,
    "neutralLast6Months": 6715,
    "neutralLastMonth": 1144,
    "nextCursor": "cur_KX0FXwTc6d0L5N5st5GvPA",
    "positiveLast12Months": 2472356,
    "positiveLast6Months": 1557546,
    "positiveLastMonth": 350256,
    "shippingCostRating": 5,
    "shippingSpeedRating": 4.9,
    "totalFeedback": 21881315
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the seller account exists and feedback was retrieved. |
| `data.totalFeedback` | Total count of all feedback ratings received by the seller. |
| `data.accurateDescriptionRating` | Average seller score out of five for item description accuracy. |
| `data.items[].comment` | Text of the review left for the transaction. |
| `data.items[].rating` | Feedback rating classification, such as positive, neutral, or negative. |
| `data.items[].itemTitle` | Title of the listing tied to the feedback entry. |
| `data.items[].itemPrice` | Sale price of the listing tied to the feedback entry. |
| `data.items[].automated` | Indicates whether the feedback was generated automatically by eBay. |
| `data.nextCursor` | Pagination token to provide in subsequent requests for the next page of results. |

### Notes

- Supply the eBay username exactly as it appears in the seller profile URL.
- Pass nextCursor from the previous response into the cursor parameter to retrieve the next page.
- Results display in reverse chronological order, starting with the newest entries.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/seller-feedback.json`](../../../catalog/models/ebay/seller-feedback.json) · Store page: https://www.sandbase.ai/model/ebay/seller-feedback
