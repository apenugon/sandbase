# Pinterest Ad Search API: pricing, parameters and code examples

`pinterest/ads` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fads#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

List advertisements running on Pinterest filtered by country, date range, and demographic targeting criteria.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fads#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fads#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/ads", "country": "de"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/ads', {'country': 'de'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/ads", {
  "country": "de"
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
	result, err := c.Run(ctx, "pinterest/ads", sandbase.Params{
		"country": "de",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/ads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `age` | string |  | Only ads aimed at this age group: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64 or 65+ (one value).  |
| `gender` | string |  | Only ads aimed at this gender: female or male.  |
| `country` | string | yes | Two-letter code of the country the ads ran in: AT, BE, BG, BR, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, TR.  |
| `end_date` | string |  | Last day (YYYY-MM-DD), at most 31 days after start_date. When left out, today (UTC), or 30 days after start_date (not past today) if only that is given. For a longer span, query it in parts.  |
| `advertiser` | string |  | Only this advertiser's ads. Use the name exactly as advertiser_search returns it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |
| `start_date` | string |  | First day (YYYY-MM-DD), at the earliest one year and one day ago; when left out, 30 days before end_date. Ads whose run overlaps the range are included.  |

## Details

This endpoint returns Pinterest ads along with their creative assets, targeting criteria, and reach metrics. Requests require a two-letter country code and can be refined by advertiser name, target age group, target gender, and date range. Each result provides image links, country-level reach intervals, and demographic buckets.

### Use cases

- Monitor competitor visual creatives and promotional headlines in specific geographic regions.
- Inspect demographic targeting settings such as age brackets and gender selection for commercial pins.
- Track estimated audience reach bands across various countries for brand campaigns.
- Review historical advertising activity across custom 31-day date windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country": "de"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | Yes | Two-letter code of the country the ads ran in: AT, BE, BG, BR, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, TR. |
| `advertiser` | string | No | Only this advertiser's ads. Use the name exactly as advertiser_search returns it. |
| `age` | string | No | Only ads aimed at this age group: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64 or 65+ (one value). |
| `end_date` | string | No | Last day (YYYY-MM-DD), at most 31 days after start_date. When left out, today (UTC), or 30 days after start_date (not past today) if only that is given. For a longer span, query it in parts. |
| `gender` | string | No | Only ads aimed at this gender: female or male. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |
| `start_date` | string | No | First day (YYYY-MM-DD), at the earliest one year and one day ago; when left out, 30 days before end_date. Ads whose run overlaps the range are included. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ads",
  "count": 25,
  "next_page_token": "pt1.DLXYK0A97YZrrFelq0_GTNM9Fk8VDG3XQA5GLAyZGOCANjz8zM0WEGUrElcmPBuSemkyhTqmp_239TesazfFGZ3atqqBnvUO6ZJIKTsIHzGlyhi_XXVAZeUZzu6RP4NpL8VIAk-ZManl7ExPv90WsKoeK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "age_buckets": [
        "18+"
      ],
      "collected_at": "2026-12-27T18:15:34+00:00",
      "countries": [
        "Austria"
      ],
      "genders": [
        "UNSPECIFIED"
      ],
      "has_excluded_locations": false,
      "has_keywords": false,
      "has_negative_keywords": false,
      "id": "4607323240151824448",
      "image_url": "https://i.pinimg.com/474x/f2/5c/13/f25c131b20ded6e1d47b46c3d97c19dd.jpg",
      "is_commercial": true,
      "is_local_inventory": false,
      "platform": "pinterest",
      "rank": 1,
      "reach_by_country": {
        "Austria": "0 - 10000",
        "Belgium": "0 - 10000",
        "Brazil": "0 - 10000",
        "Czech Republic": "0 - 10000",
        "Denmark": "0 - 10000",
        "Finland": "0 - 10000",
        "France": "0 - 10000",
        "Germany": "0 - 10000",
        "Greece": "0 - 10000",
        "Ireland": "0 - 10000",
        "Italy": "0 - 10000",
        "Luxembourg": "0 - 10000",
        "Netherlands": "0 - 10000",
        "Poland": "0 - 10000",
        "Sweden": "0 - 10000"
      },
      "reach_eu_label": "0 - 10000",
      "title": "Drebella CY0357 Olive Green Chiffon Halter V-Neck Sleeveless Long A-Line Prom Dress With Corset Same as Picture-US24W"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the advertisement. |
| `results[].title` | Headline or product description displayed on the ad. |
| `results[].image_url` | URL to the image creative used in the ad. |
| `results[].countries[]` | Country where the advertisement was shown. |
| `results[].age_buckets[]` | Target age group assigned to the advertisement. |
| `results[].genders[]` | Target gender criteria specified for the ad. |
| `results[].reach_by_country` | Object mapping country names to estimated impression reach ranges. |
| `results[].reach_eu_label` | Estimated reach range across European Union territories. |
| `results[].is_commercial` | Flag indicating whether the pin is flagged as commercial advertising. |
| `next_page_token` | Cursor token passed to retrieve the subsequent page of ads. |

### Notes

- The date interval between start_date and end_date can span up to 31 days, going back at most one year and one day from today.
- For pagination, supply next_page_token into page_token on the next request while keeping all other parameters identical.
- The country parameter accepts two-letter codes such as DE, FR, or AT.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/ads.json`](../../../catalog/models/pinterest/ads.json) · Store page: https://www.sandbase.ai/model/pinterest/ads
