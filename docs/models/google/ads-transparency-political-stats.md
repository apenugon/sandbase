# Google Political Ad Statistics API: pricing, parameters and code examples

`google/ads-transparency-political-stats` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-political-stats#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get aggregate political and election ad metrics across specified regions, including total spend, format breakdowns, and top advertisers. Filter data by country codes, individual advertiser identifiers, or date ranges.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-political-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-political-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-political-stats", "region": "US"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-political-stats', {'region': 'US'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-political-stats", {
  "region": "US"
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
	result, err := c.Run(ctx, "google/ads-transparency-political-stats", sandbase.Params{
		"region": "US",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-political-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string | yes | The region: a two-letter country code, or EU for the 27 EU member states; separate several with commas, such as US,IN. US includes US overseas territories. Countries with political ad data: US, GB, AR, AU, BR, CL, IL,…  |
| `advertiser_id` | string |  | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge.  |
| `shown_end_date` | string |  | Optional: the last day the ads were shown, YYYY-MM-DD, inclusive; not before shown_start_date.  |
| `shown_start_date` | string |  | Optional: the first day the ads were shown, YYYY-MM-DD, inclusive.  |

## Details

This endpoint returns political ad statistics such as total expenditure, ad formats, subregion distributions, and daily spend history. Requests require a region code or list of region codes, with optional filters for a specific advertiser ID and date intervals. All proportional metrics appear as fractions between 0 and 1.

### Use cases

- Track historical political campaign expenditure across specific election cycles and jurisdictions.
- Identify the top 100 political ad buyers by spend share in a target country.
- Compare ad format distributions between video, image, and text for political messaging.
- Monitor daily fluctuations in election ad spend leading up to voting dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-political-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"region": "US"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `region` | string | Yes | The region: a two-letter country code, or EU for the 27 EU member states; separate several with commas, such as US,IN. US includes US overseas territories. Countries with political ad data: US, GB, AR, AU, BR, CL, IL, IN, MX, NZ, TW, ZA, and each of the 27 EU member states. Other countries return zero counts or an empty list. |
| `advertiser_id` | string | No | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge. |
| `shown_end_date` | string | No | Optional: the last day the ads were shown, YYYY-MM-DD, inclusive; not before shown_start_date. |
| `shown_start_date` | string | No | Optional: the first day the ads were shown, YYYY-MM-DD, inclusive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "political_stats",
  "platform": "google_ads_transparency",
  "results": {
    "ad_count": 967710,
    "collected_at": "2026-12-27T14:50:57+00:00",
    "currency": "USD",
    "formats": [
      {
        "ad_share": 0.22777795000568352,
        "format": "image",
        "spend_share": 0.03651086094479554
      }
    ],
    "platform": "google_ads_transparency",
    "region_codes": [
      "US"
    ],
    "regions": [
      {
        "ad_share": 0.01625280300916597,
        "country_code": "AS",
        "full_name": "American Samoa",
        "geo_id": "2016",
        "name": "American Samoa",
        "spend_share": 1.8179210979144686e-06,
        "type": "country"
      }
    ],
    "spend_by_currency": [
      {
        "amount": 3442151900,
        "currency": "USD"
      }
    ],
    "spend_history": [
      {
        "spend_share": 3.377102642340043e-07,
        "ts": "2018-05-31T00:00:00+00:00"
      }
    ],
    "spend_rounding": 100,
    "top_advertisers": [
      {
        "advertiser_id": "AR03821862303154831361",
        "advertiser_name": "Kalshi Inc",
        "country_code": "US",
        "rank": 1,
        "spend_share": 0.03985841956187341
      }
    ],
    "total_spend": 3442151900
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.ad_count` | Total count of political advertisements matching the request criteria. |
| `results.currency` | Currency code for the total spend amount, omitted when querying regions with multiple currencies. |
| `results.total_spend` | Cumulative monetary amount spent on political advertisements across the requested regions. |
| `results.formats[].format` | Creative format of the advertisements, such as image, video, or text. |
| `results.formats[].spend_share` | Proportion of total spend allocated to this ad format, expressed as a fraction from 0 to 1. |
| `results.regions[].name` | Name of the subregion or territory where the advertisements appeared. |
| `results.spend_history[].ts` | Timestamp indicating the date of the daily spend entry in ISO 8601 format. |
| `results.top_advertisers[].advertiser_name` | Display name of the political advertiser ranked among the top spenders. |

### Notes

- Supply region parameters as two-letter country codes or EU for all 27 member states, separated by commas for multi-region queries.
- Advertiser identifiers must start with AR or use a direct Google Ads Transparency Center URL.
- Dates must follow the YYYY-MM-DD format, with shown_end_date occurring on or after shown_start_date.
- Regions outside supported political ad reporting jurisdictions return zero counts or empty lists.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-political-stats.json`](../../../catalog/models/google/ads-transparency-political-stats.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-political-stats
