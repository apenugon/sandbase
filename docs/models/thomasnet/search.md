# Thomasnet Manufacturer and Supplier Search API: pricing, parameters and code examples

`thomasnet/search` · data API · Thomasnet · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/thomasnet.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=thomasnet%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search North American industrial manufacturers, distributors, and service providers by keyword. Filter company profiles by geographic region, state, or province.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=thomasnet%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=thomasnet%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thomasnet/search", "keyword": "stainless steel tubing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('thomasnet/search', {'keyword': 'stainless steel tubing'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("thomasnet/search", {
  "keyword": "stainless steel tubing"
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
	result, err := c.Run(ctx, "thomasnet/search", sandbase.Params{
		"keyword": "stainless steel tubing",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/thomasnet/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Where the manufacturer is, for search and company; NA by default, meaning all of the United States and Canada, the only two countries covered. You can also pass one state or province. United States: AL, AK, AZ, AR, CO,…  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies the search term for industrial products, materials, or manufacturing services (e.g., injection molding) in the search action. Returns North American manufacturer and industrial-company listings rather than…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API returns North American industrial supplier listings matching a specified product, material, or service keyword. Requests can filter results to specific US states, regional split zones, or Canadian provinces. Each record includes company contact details, address coordinates, annual sales estimates, employee ranges, and product categories.

### Use cases

- Find domestic suppliers and contract manufacturers for specialized industrial parts.
- Filter industrial distributors within specific states or regional zones.
- Collect vendor contact details and headquarters locations for procurement verification.
- Assess supplier capacity using reported annual sales brackets and employee headcount ranges.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/thomasnet/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "stainless steel tubing"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term for industrial products, materials, or manufacturing services (e.g., injection molding) in the search action. Returns North American manufacturer and industrial-company listings rather than consumer retail products. |
| `area` | string | No | Where the manufacturer is, for search and company; NA by default, meaning all of the United States and Canada, the only two countries covered. You can also pass one state or province. United States: AL, AK, AZ, AR, CO, CT, DE, DC, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MI, MN, MS, MO, MT, NE, NV, NH, NM, NC, ND, OK, OR, RI, SC, SD, TN, UT, VT, VA, WA, WV, WI, WY, PR, VI. States split in two: California CN (north) and CS (south), Texas NT (north) and GT (south), New York DN (metro) and UN (upstate), New Jersey JN (north) and JS (south), Pennsylvania EP (east) and WP (west), Ohio NO (north) and SO (south), Massachusetts EM (east) and WM (west). Canada: AB, BC, MB, NB, NL, NS, NU, ON, PE, QC, SK, YT, and NW for the Northwest Territories. Country codes such as US, state codes not listed here such as TX, and city names return no results. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.EUe6-cccfJctHFYCgAvikNktdyMPsO1U_s3Hdx8JsqjTMoHC7AtwR1lAIfTDEBmjHcZ_a0a3FaPoVoSpKCqr8nQcp22hGEOM7xYpaJPhQQgcj0Sjr0fqGgFTs7qpigMCkOIW9XER34L1gpw6HeWGQ2Atl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "thomasnet",
  "results": [
    {
      "address": {
        "address1": "3020 NE 32nd Ave Suite 222",
        "city": "Fort Lauderdale",
        "country": "USA",
        "latitude": 26.12164519,
        "longitude": -80.1440386,
        "state": "FL",
        "stateName": "Florida",
        "zip": "33303"
      },
      "annual_sales": "$10 - 24.9 Mil",
      "categories": [
        {
          "headingId": "88672423",
          "naturalName": "Stainless Steel Tubing"
        }
      ],
      "employees_count": "10-49",
      "id": "1080186",
      "image_url": "https://cdn.thomasnet.com/ccp/01080186/32520.jpg",
      "is_claimed": true,
      "is_multi_location": false,
      "location_types": [
        {
          "id": 999,
          "name": "No Location Type Found"
        }
      ],
      "name": "Continental Steel & Tube Co.",
      "phone": "(954) 332-2290",
      "platform": "thomasnet",
      "text": "Distributor of titanium, nickel, carbon steel, stainless steel, aluminum, copper, brass, and bronze. Gratings, reinforcing mesh, beams, blanks, rails, corrug...",
      "url": "https://continentalsteel.com"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier for the company on Thomasnet. |
| `results[].name` | The business name of the manufacturer or supplier. |
| `results[].address.city` | The city where the business facility is located. |
| `results[].address.state` | The two-letter postal abbreviation for the state or province. |
| `results[].annual_sales` | The estimated annual revenue range of the business. |
| `results[].employees_count` | The reported employee headcount count or bracket. |
| `results[].categories[].headingId` | The taxonomy category identifier associated with the supplier listing. |
| `results[].text` | A summary description of the company's capabilities, products, and services. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of results. |

### Notes

- The area parameter accepts US state abbreviations, Canadian province abbreviations, or specialized sub-state codes such as CN (Northern California) and GT (Southern Texas).
- Generic country codes like US and standard postal codes for split states (such as TX or CA) return no results.
- Pagination requires passing next_page_token from the prior response with all other query parameters left unchanged.
- The limit parameter controls how many rows return per request, accepting integers from 1 to 200 with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/thomasnet/search.json`](../../../catalog/models/thomasnet/search.json) · Store page: https://www.sandbase.ai/model/thomasnet/search
