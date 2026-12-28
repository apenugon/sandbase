# Alibaba B2b Supplier API: pricing, parameters and code examples

`alibaba/b2b-supplier` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fb2b-supplier#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read the supplier summary attached to an Alibaba product: identity, country, business type, platform tenure and source-reported response/delivery metrics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fb2b-supplier#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fb2b-supplier#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-supplier", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-supplier', {'url': 'https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/b2b-supplier", {
  "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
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
	result, err := c.Run(ctx, "alibaba/b2b-supplier", sandbase.Params{
		"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba/b2b-supplier` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$.  |

## Details

This API retrieves supplier profile metadata associated with an Alibaba product listing using its canonical product detail URL. It returns basic vendor identification, location, business category, platform tenure, and platform-reported operational metrics. This endpoint provides listing-level summaries and does not perform comprehensive background checks.

### Use cases

- Evaluating vendor reliability using platform-reported delivery rates and average response times.
- Distinguishing whether a product listing is supplied directly by a manufacturer or through a trading company.
- Filtering catalog leads by supplier operating country and years of presence on the platform.
- Checking whether a supplier holds a platform-verified source assessment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-supplier" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "observed_at_ms": 1797150520739,
  "records": [
    {
      "business_type": "Manufacturer,Trading Company",
      "company_id": "274845515",
      "company_name": "Ningbo Purly Imp. & Exp. Co., Ltd.",
      "country": "CN",
      "on_time_delivery_text": "99.3%",
      "product_id": "1601651021684",
      "response_time_text": "≤2h",
      "source_assessment_passed": true,
      "years_on_platform": 5
    }
  ],
  "source_url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the supplier data was observed. |
| `records[].company_id` | Unique platform identifier string for the supplier company. |
| `records[].company_name` | Full registered name of the supplier business. |
| `records[].business_type` | Comma-separated classification of the supplier's operations, such as manufacturer or trading company. |
| `records[].country` | Two-letter ISO country code indicating the supplier's registered location. |
| `records[].years_on_platform` | Total number of completed years the supplier has maintained an account on Alibaba. |
| `records[].response_time_text` | Platform-reported average vendor response speed represented as a comparative text string (for example, '≤2h'). |
| `records[].on_time_delivery_text` | Platform-reported on-time shipment rate expressed as a percentage string. |
| `records[].source_assessment_passed` | Boolean flag indicating if the vendor passed the platform's supplier assessment. |

### Notes

- The 'url' parameter must strictly match the canonical pattern '^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$' without URL parameters or trailing hash fragments.
- Reported delivery and response metrics are self-reported platform summaries rather than independent external audits.
- To retrieve core item data or catalog attributes for the same listing, use [alibaba/b2b-product](/apis/alibaba/b2b-product) or [alibaba/b2b-specifications](/apis/alibaba/b2b-specifications).
- Data comes from Alibaba and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-supplier.json`](../../../catalog/models/alibaba/b2b-supplier.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-supplier
