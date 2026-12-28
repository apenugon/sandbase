# Google Ads Transparency Ad Details API: pricing, parameters and code examples

`google/ads-transparency-ad-detail` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-ad-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata, geographic reach, targeting criteria, and creative assets for a specific advertisement from the Google Ads Transparency Center.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-ad-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-ad-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-ad-detail", "ad_id": "CR03239682681637699585"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-ad-detail', {'ad_id': 'CR03239682681637699585'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-ad-detail", {
  "ad_id": "CR03239682681637699585"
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
	result, err := c.Run(ctx, "google/ads-transparency-ad-detail", sandbase.Params{
		"ad_id": "CR03239682681637699585",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-ad-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ad_id` | string | yes | An ad ID starting with CR, such as CR03239682681637699585 (the ad_id on ads and removed_ads rows), or a Transparency Center ad link. Other forms are rejected before any charge.  |
| `with_content` | string |  | true also reads each ad's preview content (headline, body text, landing address, business name, video ID and so on) for up to the first 3 variants, which takes 1 to 5 seconds longer; false by default.  |
| `advertiser_id` | string |  | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge.  |

## Details

This endpoint returns comprehensive ad details, including impression estimates, active date ranges, European Economic Area surface distributions, and variant preview links. It requires a Google ad identifier or a direct Transparency Center link, with optional parameters for advertiser identifiers and creative text parsing.

### Use cases

- Track competitor advertising formats, targeting criteria, and regional display surfaces.
- Examine geographic reach and impression estimates across European Economic Area countries.
- Verify advertiser and sponsoring entity names for regulatory compliance audits.
- Retrieve preview URLs, dimensions, and image assets for specific ad variants.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-ad-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ad_id": "CR03239682681637699585"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ad_id` | string | Yes | An ad ID starting with CR, such as CR03239682681637699585 (the ad_id on ads and removed_ads rows), or a Transparency Center ad link. Other forms are rejected before any charge. |
| `advertiser_id` | string | No | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge. |
| `with_content` | string | No | true also reads each ad's preview content (headline, body text, landing address, business name, video ID and so on) for up to the first 3 variants, which takes 1 to 5 seconds longer; false by default. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ad_detail",
  "platform": "google_ads_transparency",
  "results": {
    "ad_id": "CR03239682681637699585",
    "advertiser_id": "AR18378488041124659201",
    "advertiser_name": "Nike Retail BV",
    "category_id": "10014",
    "category_source": "google",
    "collected_at": "2026-12-27T14:50:46+00:00",
    "eea_total": {
      "first_shown_date": "2025-10-23",
      "impression_count_max": 35000,
      "impression_count_min": 30000,
      "last_shown_date": "2026-12-26",
      "surfaces": [
        {
          "impression_count_max": 1000,
          "impression_count_min": 0,
          "surface": "shopping"
        }
      ]
    },
    "format": "text",
    "has_synthetic_media": false,
    "image_url": "https://tpc.googlesyndication.com/archive/simgad/17414305578087070429",
    "is_ad_grants": false,
    "is_political": false,
    "last_shown_at": "2026-12-27T01:39:00+00:00",
    "payer_name": "Nike Retail BV",
    "platform": "google_ads_transparency",
    "preview_url": "https://displayads-formats.googleusercontent.com/ads/preview/content.js?client=ads-integrity-transparency&obfuscatedCustomerId=3259543060&creativeId=77952089...",
    "regions": [
      {
        "country_code": "FR",
        "first_shown_date": "2025-10-24",
        "full_name": "France",
        "geo_id": "2250",
        "impression_count_max": 1000,
        "impression_count_min": 0,
        "last_shown_date": "2026-12-19",
        "name": "France",
        "surfaces": [
          {
            "impression_count_max": 1000,
            "impression_count_min": 0,
            "surface": "search"
          }
        ],
        "type": "country"
      }
    ],
    "shown_country_codes": [],
    "targeting": {
      "ages_excluded": [],
      "ages_included": [],
      "categories": [
        {
          "is_excluded": false,
          "is_included": true,
          "type": "demographics"
        }
      ],
      "genders_excluded": [],
      "genders_included": [],
      "locations_excluded": [],
      "locations_included": []
    },
    "url": "https://adstransparency.google.com/advertiser/AR18378488041124659201/creative/CR03239682681637699585",
    "variant_count": 2,
    "variants": [
      {
        "content_status": "none",
        "external_urls": [],
        "height": 256,
        "image_url": "https://tpc.googlesyndication.com/archive/simgad/17414305578087070429",
        "is_variation": true,
        "preview_type": "image",
        "variant": 1,
        "width": 348
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.ad_id` | Unique identifier of the advertisement starting with CR. |
| `results.advertiser_name` | Registered name of the entity running the advertisement. |
| `results.format` | Delivery medium of the ad, such as text, image, or video. |
| `results.eea_total.impression_count_max` | Upper bound of estimated total impressions across European Economic Area countries. |
| `results.regions[].country_code` | Two-letter country code where the advertisement appeared. |
| `results.regions[].surfaces[].surface` | Google platform surface where the ad was served, such as search, maps, or shopping. |
| `results.targeting.categories[].type` | Targeting category applied to the ad, such as demographics, geography, or contextual. |
| `results.variants[].preview_url` | Direct URL to inspect or load the ad creative variant. |

### Notes

- Input ad_id must be a string starting with CR or a direct Google Ads Transparency Center ad link.
- Setting with_content to true reads headline text, destination links, and business names for up to three variants, adding 1 to 5 seconds to response times.
- Non-existent ads or ads that have passed their retention period return an empty result.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-ad-detail.json`](../../../catalog/models/google/ads-transparency-ad-detail.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-ad-detail
