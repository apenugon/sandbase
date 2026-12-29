# Google Ads Creative Details API: pricing, parameters and code examples

`google/ads-transparency-ad-details` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-ad-details#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

Look up details for a single ad from the Google Ads Transparency Center using its URL. Returns ad formats, run dates, impression ranges, geographic distribution, and content variations.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-ad-details#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-ad-details#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-ad-details", "url": "https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-ad-details', {'url': 'https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-ad-details", {
  "url": "https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089"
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
	result, err := c.Run(ctx, "google/ads-transparency-ad-details", sandbase.Params{
		"url": "https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-ad-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Google Ads Transparency Center creative URL (e.g. "https://adstransparency.google.com/advertiser/AR.../creative/CR...").  |

## Details

This API retrieves metadata and variation assets for an advertisement listed on the Google Ads Transparency Center. It requires the direct ad URL containing the advertiser and creative identifiers. The response provides impression estimates, target regions, run timestamps, and headline and destination links.

### Use cases

- Analyze competitor ad copy and destination landing pages.
- Inspect the regional distribution and target countries of an ad campaign.
- Track active duration and estimated impression ranges for digital promotions.
- Audit different headlines and descriptions deployed within a single ad unit.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-ad-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Google Ads Transparency Center creative URL (e.g. "https://adstransparency.google.com/advertiser/AR.../creative/CR..."). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "advertiserId": "AR13309761427309854721",
    "creativeId": "CR00826878176251609089",
    "firstShown": "2026-06-17T00:00:00.000Z",
    "format": "video",
    "impressionsMax": 7000,
    "impressionsMin": 6000,
    "lastShown": "2026-12-26T16:56:02.000Z",
    "regions": [
      {
        "code": "ES",
        "name": "Spain"
      }
    ],
    "url": "https://adstransparency.google.com/advertiser/AR13309761427309854721/creative/CR00826878176251609089",
    "variations": [
      {
        "allText": "",
        "description": "Bring notes, docs, and AI together in one powerful workspace with Notion",
        "destinationUrl": "https://www.notion.com/teams?t_id=zoxmi7x",
        "headline": "Work smarter with Notion AI",
        "imageUrl": ""
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested ad was located in the transparency database. |
| `data.advertiserId` | The unique identifier assigned to the advertiser. |
| `data.creativeId` | The unique identifier for the specific ad creative. |
| `data.format` | The media format of the ad, such as video or image. |
| `data.firstShown` | ISO 8601 timestamp marking when the ad was first observed. |
| `data.lastShown` | ISO 8601 timestamp marking when the ad was most recently observed. |
| `data.impressionsMin` | The lower bound of the estimated impression range. |
| `data.impressionsMax` | The upper bound of the estimated impression range. |
| `data.regions[].code` | Two-letter country code where the ad was displayed. |
| `data.variations[].destinationUrl` | Landing page URL linked to the specific ad variation. |

### Notes

- Requires a full Google Ads Transparency Center URL containing both advertiser and creative identifiers.
- The found property returns false when the provided URL does not match an existing ad record.
- Properties like imageUrl or allText inside variations can be empty strings depending on the ad format.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0012 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-ad-details.json`](../../../catalog/models/google/ads-transparency-ad-details.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-ad-details
