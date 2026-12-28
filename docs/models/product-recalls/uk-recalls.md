# Product Recalls UK Safety Notices API: pricing, parameters and code examples

`product-recalls/uk-recalls` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Fuk-recalls#inspect)

**Price:** $0.004188 per run in this example (actual price may vary) · **Modes:** sync

List UK product recalls, safety reports, and safety alerts from the Office for Product Safety and Standards with optional keyword, category, date, and risk level filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fuk-recalls#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fuk-recalls#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/uk-recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/uk-recalls', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/uk-recalls", {});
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
	result, err := c.Run(ctx, "product-recalls/uk-recalls", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/uk-recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date_to` | string |  | Only up to this date, YYYY-MM-DD.  |
| `keyword` | string |  | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search.  |
| `measure` | string |  | Only one kind of measure, such as recall-of-product-from-end-users or removal-of-listing-by-online-marketplace.  |
| `category` | string |  | Only one product category: a GOV.UK code such as toys on uk_recalls, the official English name such as Toys on eu_recalls.  |
| `date_from` | string |  | Only from this date on, YYYY-MM-DD.  |
| `page_token` | string |  | Pagination token: omit it for the first page, then pass back the next_page_token you received, unchanged and with the same other parameters. Each page is one call; the last page has no next_page_token.  |
| `risk_level` | string |  | Only one risk level: serious, high, medium or low on uk_recalls; Serious risk, Other risk levels or Other types of alerts on eu_recalls.  |

## Details

This endpoint returns official UK product recalls, safety alerts, and safety reports ordered from newest to oldest. Users can filter records by keyword, risk level, category, measure, or date range. Each result includes the notice title, alert identifier, issue date, summary, and official link.

### Use cases

- Track safety notices for consumer electronics distributed in the UK.
- Check whether a specific retail ASIN or SKU matches an active UK product alert.
- Monitor newly flagged child safety hazards and toy recall notices.
- Audit online marketplace listings against official Office for Product Safety and Standards reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/uk-recalls" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only one product category: a GOV.UK code such as toys on uk_recalls, the official English name such as Toys on eu_recalls. |
| `date_from` | string | No | Only from this date on, YYYY-MM-DD. |
| `date_to` | string | No | Only up to this date, YYYY-MM-DD. |
| `keyword` | string | No | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search. |
| `measure` | string | No | Only one kind of measure, such as recall-of-product-from-end-users or removal-of-listing-by-online-marketplace. |
| `page_token` | string | No | Pagination token: omit it for the first page, then pass back the next_page_token you received, unchanged and with the same other parameters. Each page is one call; the last page has no next_page_token. |
| `risk_level` | string | No | Only one risk level: serious, high, medium or low on uk_recalls; Serious risk, Other risk levels or Other types of alerts on eu_recalls. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "uk_recalls",
  "count": 20,
  "next_page_token": "pt1.NA90734X8a2q1vLQMxdOCxaai0mFJu_OM6OXgzAt0LJcA-KIj2K-EbihOPix-clOzgyhsKq96tJH4t05t4DjsnPr89AtTcoYX6IN_PiW-yd8BVmK8G2i83vUZ16-r_DvXbi6cGJnU1zacRoDZu2B8j4Nr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "product_recalls",
  "results": [
    {
      "alert_date": "2026-12-24",
      "alert_number": "2612-0229",
      "attribution": "UK Office for Product Safety and Standards via GOV.UK Content/Search API (https://www.gov.uk/product-safety-alerts-reports-recalls). Contains public sector i...",
      "collected_at": "2026-12-27T14:54:45+00:00",
      "description": "Product Safety Report for JAMES In-Home Locators presenting a risk of fire.",
      "license": "OGL-UK-3.0",
      "platform": "product_recalls",
      "rank": 1,
      "source": "uk_opss",
      "title": "Product Safety Report: JAMES In-Home Locators (2612-0229)",
      "total_count": 3929,
      "updated_at": "2026-12-24T12:03:22+00:00",
      "url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-james-in-home-locators-2612-0229"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].alert_number` | Official reference number assigned to the safety alert or report. |
| `results[].alert_date` | Calendar date when the alert was officially issued in YYYY-MM-DD format. |
| `results[].title` | Headline of the safety report or recall notice. |
| `results[].description` | Summary detailing the affected item and the associated physical hazard. |
| `results[].url` | Link leading to the complete notice on the GOV.UK website. |
| `results[].total_count` | Total count of notices matching the specified query criteria. |
| `next_page_token` | Pagination token required to fetch the subsequent page of notices. |
| `pagination.has_more` | Boolean indicator showing if additional records remain for the query. |

### Notes

- Responses contain up to 20 notices per page and at most 1,000 total notices per query.
- To access the next page, pass the value from next_page_token into page_token while keeping other parameters identical.
- Date filters date_from and date_to require the YYYY-MM-DD format.
- Reused data requires attribution under the Open Government Licence v3.0.

### Pricing

$0.004188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/uk-recalls.json`](../../../catalog/models/product-recalls/uk-recalls.json) · Store page: https://www.sandbase.ai/model/product-recalls/uk-recalls
