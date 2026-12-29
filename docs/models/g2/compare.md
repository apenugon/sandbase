# G2 Software Product Comparison API: pricing, parameters and code examples

`g2/compare` · data API · G2 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/g2.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=g2%2Fcompare#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

Get side-by-side comparison metrics for two software products on G2 using their slugs or page URLs.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=g2%2Fcompare#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=g2%2Fcompare#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "g2/compare", "product": "slack", "compareWith": "microsoft-teams"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('g2/compare', {'product': 'slack', 'compareWith': 'microsoft-teams'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("g2/compare", {
  "product": "slack",
  "compareWith": "microsoft-teams"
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
	result, err := c.Run(ctx, "g2/compare", sandbase.Params{
		"product": "slack",
		"compareWith": "microsoft-teams",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/g2/compare` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product` | string | yes | G2 product slug or URL (e.g. slack or https://www.g2.com/products/slack).  |
| `compareWith` | string | yes | G2 product to compare it with slug or URL (e.g. microsoft-teams or https://www.g2.com/products/microsoft-teams).  |

## Details

This endpoint returns comparison data between two software tools listed on G2. It requires two product inputs, supplied either as product slugs or full URLs. The output provides review scores, entry plans, implementation timelines, and primary pros and cons for both tools.

### Use cases

- Evaluate competing software platforms against metrics such as implementation time and return on investment.
- Extract structured user pros and cons to build competitive analysis charts.
- Compare review volumes and overall satisfaction scores across software vendors.
- Check entry-level plan structures and free trial availability between alternative tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/g2/compare" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "slack", "compareWith": "microsoft-teams"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | Yes | G2 product slug or URL (e.g. slack or https://www.g2.com/products/slack). |
| `compareWith` | string | Yes | G2 product to compare it with slug or URL (e.g. microsoft-teams or https://www.g2.com/products/microsoft-teams). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "averageDiscount": "11%",
        "categories": [
          "Enterprise AI Assistants"
        ],
        "cons": [
          "Excessive Notifications"
        ],
        "freeTrial": false,
        "image": "https://images.g2crowd.com/uploads/product/image/thumb/thumb_f6ee5c9dddbf5c28b136829c8782ed1b/slack.png",
        "name": "Slack",
        "pricePlan": "Standard",
        "priceText": "$6.67 per active user, per month (billed annually)",
        "priceUnit": "· Standard",
        "pros": [
          "Easy Daily Navigation"
        ],
        "rating": 4.5,
        "returnOnInvestment": "6 months",
        "reviewCount": 40921,
        "slug": "slack",
        "timeToImplement": "6 months",
        "url": "https://www.g2.com/products/slack/reviews"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the comparison data was located for the requested products. |
| `data.items[].name` | The official name of the software product. |
| `data.items[].rating` | The average review rating score on a five-point scale. |
| `data.items[].reviewCount` | The total number of user reviews recorded on G2. |
| `data.items[].priceText` | The stated base rate and billing frequency for the product entry tier. |
| `data.items[].freeTrial` | Whether the vendor provides an evaluation trial at no cost. |
| `data.items[].timeToImplement` | The average estimated duration needed to deploy the software. |
| `data.items[].returnOnInvestment` | The average duration required for customers to achieve positive investment returns. |
| `data.items[].pros[]` | A feature or experience most frequently praised by user reviewers. |
| `data.items[].cons[]` | A drawback or issue most frequently cited by user reviewers. |

### Notes

- Each product parameter accepts either a simple slug or a full G2 product URL.
- The items array lists the two requested products in order.
- When a product lacks data for a metric, the value may be omitted or set to null.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/g2/compare.json`](../../../catalog/models/g2/compare.json) · Store page: https://www.sandbase.ai/model/g2/compare
