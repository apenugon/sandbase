# Thomasnet Company Profiles API: pricing, parameters and code examples

`thomasnet/company` · data API · Thomasnet · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/thomasnet.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=thomasnet%2Fcompany#inspect)

**Price:** $0.002084–$0.04168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for industrial suppliers and manufacturers by company name on Thomasnet. Returns supplier profiles containing location details, product categories, annual sales, and employee counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=200 | 0.04168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=thomasnet%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=thomasnet%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thomasnet/company", "company": "Parker Hannifin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('thomasnet/company', {'company': 'Parker Hannifin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("thomasnet/company", {
  "company": "Parker Hannifin"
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
	result, err := c.Run(ctx, "thomasnet/company", sandbase.Params{
		"company": "Parker Hannifin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/thomasnet/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Where the manufacturer is, for search and company; NA by default, meaning all of the United States and Canada, the only two countries covered. You can also pass one state or province. United States: AL, AK, AZ, AR, CO,…  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. default `10`; range 1–200 |
| `company` | string | yes | Specifies the manufacturer or industrial-company name for the company action. Matches are processed by company name and may return multiple entities, requiring location and website verification rather than acting as a…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API retrieves industrial company and manufacturer listings matching a company name search. It accepts a target company name and an optional regional area filter covering states and provinces in the United States and Canada. Results detail entity contact information, operating facilities, product lines, and firmographic attributes.

### Use cases

- Verify physical locations and phone numbers for specific industrial equipment manufacturers.
- Identify product categories and industrial classifications associated with a supplier.
- Evaluate supplier firmographics including employee headcounts and estimated annual sales.
- Locate regional branches and manufacturing plants of multi-facility corporations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/thomasnet/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "Parker Hannifin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | Specifies the manufacturer or industrial-company name for the company action. Matches are processed by company name and may return multiple entities, requiring location and website verification rather than acting as a unique company ID lookup. |
| `area` | string | No | Where the manufacturer is, for search and company; NA by default, meaning all of the United States and Canada, the only two countries covered. You can also pass one state or province. United States: AL, AK, AZ, AR, CO, CT, DE, DC, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MI, MN, MS, MO, MT, NE, NV, NH, NM, NC, ND, OK, OR, RI, SC, SD, TN, UT, VT, VA, WA, WV, WI, WY, PR, VI. States split in two: California CN (north) and CS (south), Texas NT (north) and GT (south), New York DN (metro) and UN (upstate), New Jersey JN (north) and JS (south), Pennsylvania EP (east) and WP (west), Ohio NO (north) and SO (south), Massachusetts EM (east) and WM (west). Canada: AB, BC, MB, NB, NL, NS, NU, ON, PE, QC, SK, YT, and NW for the Northwest Territories. Country codes such as US, state codes not listed here such as TX, and city names return no results. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company",
  "count": 10,
  "next_page_token": "pt1.NiQyns61yKvq8PJjomiAYAQPqPZz6BWLaVXxukFbtbAGFKupbT2D9tkPlkggo07fFlh-LO_HnVkWJwj1HkeR5GcUUPL9Vbc82ZZjrOXTQWv229WMfQrAO_UV2JOP4ZT4w75Owv0tXtn7VgAkSllHxIjwq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "thomasnet",
  "results": [
    {
      "address": {
        "address1": "9225 Forsyth Park Drive",
        "city": "Charlotte",
        "country": "USA",
        "latitude": 35.12348155,
        "longitude": -80.9344171,
        "state": "NC",
        "stateName": "North Carolina",
        "zip": "28273"
      },
      "annual_sales": "$250 Mil. and over",
      "brands": [
        {
          "name": "EcoSmart"
        }
      ],
      "categories": [
        {
          "description": "From collected compressor condensate",
          "familyName": "Coolers",
          "headingId": "561001",
          "name": "Aftercoolers: Air",
          "url": null
        }
      ],
      "employees_count": 1000,
      "employees_count_display": "1000+",
      "id": "5052",
      "is_claimed": false,
      "is_multi_location": false,
      "location_types": [
        {
          "id": 999,
          "name": "No Location Type Found"
        }
      ],
      "name": "Parker Hannifin Corp.",
      "phone": "(704) 588-3246",
      "platform": "thomasnet",
      "text": "Manufacturer of motion and control technological systems for the mobile, industrial and aerospace markets. Systems include climate control, electromechanical...",
      "url": "https://www.parker.com/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier assigned to the listing on Thomasnet. |
| `results[].name` | Registered business or operating name of the company. |
| `results[].address.city` | City where the facility or office is located. |
| `results[].address.state` | Two-letter state or province abbreviation for the facility location. |
| `results[].phone` | Primary telephone number for the listed business location. |
| `results[].annual_sales` | Estimated annual sales volume bracket for the business. |
| `results[].employees_count` | Reported employee count or range of employees. |
| `results[].categories[].name` | Name of the industrial service or product category associated with the listing. |
| `results[].url` | Official website address of the company. |

### Notes

- The area parameter accepts specific state and province codes, including sub-state divisions such as CN for northern California and GT for south Texas; city names and general country codes like US return no results.
- Company name queries match text and often return multiple branch locations rather than a single corporate entity.
- Pagination uses page_token, which is valid for 24 hours and must be passed with the remaining request parameters unchanged.
- Results can be fetched in limits ranging from 1 to 200 items per request.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/thomasnet/company.json`](../../../catalog/models/thomasnet/company.json) · Store page: https://www.sandbase.ai/model/thomasnet/company
