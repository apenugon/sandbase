# Owler Company Profile API: pricing, parameters and code examples

`owler/company` · data API · Owler · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/owler.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=owler%2Fcompany#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve firmographic data, executive leadership, financial metrics, and competitor information using an Owler company profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=owler%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=owler%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "owler/company", "url": "https://www.owler.com/company/stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('owler/company', {'url': 'https://www.owler.com/company/stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("owler/company", {
  "url": "https://www.owler.com/company/stripe"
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
	result, err := c.Run(ctx, "owler/company", sandbase.Params{
		"url": "https://www.owler.com/company/stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/owler/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Owler company page link, such as https://www.owler.com/company/stripe. Links without https or www also work.  |

## Details

This endpoint returns business profiles from Owler, including annual revenue estimates, employee counts, leadership details, and rival organizations. It requires an Owler company profile URL as the primary input. Responses deliver structured data covering corporate locations, social links, and total funding history.

### Use cases

- Enrich internal CRM records with estimated revenue and employee headcounts.
- Map competitive landscapes by retrieving direct rivals for a target organization.
- Identify key leadership contacts including CEO names and LinkedIn profiles.
- Assess company scale through historical funding totals and acquisition counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/owler/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.owler.com/company/stripe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Owler company page link, such as https://www.owler.com/company/stripe. Links without https or www also work. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company",
  "platform": "owler",
  "results": {
    "acquisition_count": 24,
    "ceo": {
      "linkedin_url": "https://www.linkedin.com/in/johnbcollison/",
      "name": "John Collison",
      "title": "President"
    },
    "competitor_count": 23,
    "competitors": [
      {
        "employee_count": 850,
        "founded_year": 2016,
        "id": "12641255",
        "name": "Rapyd",
        "ownership": "Private",
        "revenue_usd": 105000000,
        "url": "https://www.owler.com/company/rapydlimited",
        "website": "https://www.rapyd.net/"
      }
    ],
    "description": "Stripe is a California-based financial infrastructure platform that offers solutions such as payment processing, VAT automation and invoice management for bu...",
    "domain": "stripe.com",
    "employee_count": 8200,
    "employee_count_range": "5,000 - 10,000",
    "follower_count": 319764,
    "founded_year": 2009,
    "headquarters": {
      "city": "San Francisco",
      "country_code": "US",
      "postal_code": "94107",
      "state": "California",
      "street": "185 Berry Street"
    },
    "id": "100441",
    "industries": [
      "Banking, Financial Services and Insurance"
    ],
    "name": "Stripe, Inc.",
    "ownership": "Private",
    "phone": "1-415-298-5539",
    "platform": "owler",
    "revenue_range": "$5B - 10B",
    "revenue_usd": 5100000000,
    "sectors": [
      "Fintech Software"
    ],
    "short_name": "Stripe",
    "social_links": [
      "https://twitter.com/stripe"
    ],
    "total_funding_rounds": 24,
    "total_funding_usd": 9787455541,
    "url": "https://www.owler.com/company/stripe",
    "website": "https://stripe.com/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Full legal name of the organization. |
| `results.ceo.name` | Full name of the chief executive officer or top executive. |
| `results.employee_count` | Total estimated number of current employees. |
| `results.revenue_usd` | Estimated annual revenue denominated in US dollars. |
| `results.total_funding_usd` | Cumulative funding raised across all investment rounds in US dollars. |
| `results.headquarters.city` | City where the corporate headquarters is based. |
| `results.competitors[].name` | Name of an identified competitor organization. |
| `results.competitors[].revenue_usd` | Estimated annual revenue of the competitor in US dollars. |

### Notes

- The url parameter accepts full Owler URLs with or without https or www prefixes.
- Revenue and funding totals are provided as integer values standardized in US dollars.
- Competitor lists provide embedded profiles containing company IDs, ownership structures, and external website links.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/owler/company.json`](../../../catalog/models/owler/company.json) · Store page: https://www.sandbase.ai/model/owler/company
