# Bing Maps Business Details API: pricing, parameters and code examples

`bing/maps-place-detail` · data API · Bing · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bing%2Fmaps-place-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get location profiles, contact details, operating hours, and third-party ratings from Bing Maps using a business place ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bing%2Fmaps-place-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bing%2Fmaps-place-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bing/maps-place-detail", "place_id": "YN2446CBD7116FED4E"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bing/maps-place-detail', {'place_id': 'YN2446CBD7116FED4E'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bing/maps-place-detail", {
  "place_id": "YN2446CBD7116FED4E"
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
	result, err := c.Run(ctx, "bing/maps-place-detail", sandbase.Params{
		"place_id": "YN2446CBD7116FED4E",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bing/maps-place-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `language` | string |  | A two-letter language code such as en or de for the returned listings.  |
| `place_id` | string | yes | Bing Maps business ID that starts with YN, the place_id of a search row, such as YN2446CBD7116FED4E; a Bing Maps link that contains ypid works too. A link without the ID returns 422, and an ID that does not exist…  |

## Details

This endpoint returns comprehensive profile data for a venue listed on Bing Maps, including geographic coordinates, category tags, weekly hours, and ratings aggregated from external providers. It requires a Bing Maps place identifier starting with YN or a map link containing a ypid parameter, alongside an optional language code. Review body text is not included, and fields absent on Bing Maps are omitted from the output.

### Use cases

- Display operating hours and contact numbers for local storefronts inside a directory app.
- Retrieve latitude and longitude coordinates to plot point-of-interest locations on a map.
- Track aggregated rating counts and star distributions across third-party platforms like Yelp and Tripadvisor.
- Verify official website URLs and physical addresses for business data validation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bing/maps-place-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "YN2446CBD7116FED4E"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `place_id` | string | Yes | Bing Maps business ID that starts with YN, the place_id of a search row, such as YN2446CBD7116FED4E; a Bing Maps link that contains ypid works too. A link without the ID returns 422, and an ID that does not exist returns an empty result. |
| `language` | string | No | A two-letter language code such as en or de for the returned listings. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "place_detail",
  "platform": "bing_maps",
  "results": {
    "address": "1930 2nd Ave, Seattle, WA 98101",
    "attributes": [
      "Walk-in"
    ],
    "category": "Cafe",
    "description": "We are a small family owned coffee shop in the heart of down town Seattle in Belltown.",
    "hours_text": "Open until 3 PM",
    "image_url": "https://www.bing.com/th?id=OLC.Misc9oYieB8VCg480x360&pid=Local",
    "image_urls": [
      "https://www.bing.com/th?id=OLC.Misc9oYieB8VCg480x360&pid=Local"
    ],
    "lat": 47.61164474487305,
    "lng": -122.34119415283203,
    "name": "Moore Coffee Shop",
    "open_state": "Open",
    "opening_hours": {
      "friday": "8 AM - 3:30 PM",
      "monday": "Closed",
      "saturday": "8 AM - 3:30 PM",
      "sunday": "8 AM - 3 PM",
      "thursday": "8 AM - 3:30 PM",
      "tuesday": "Closed",
      "wednesday": "Closed"
    },
    "phone": "(206) 724-5638",
    "photo_count": 7,
    "place_id": "YN2446CBD7116FED4E",
    "platform": "bing_maps",
    "provider_ratings": [
      {
        "provider": "Yelp",
        "rating": 4.5,
        "rating_count": 1385,
        "rating_max": 5,
        "url": "https://www.yelp.com/biz/moore-coffee-shop-seattle?adjust_creative=microsoft&utm_campaign=yelp_feed&utm_medium=feed_v2&utm_source=microsoft"
      }
    ],
    "provider_urls": [
      "https://www.yelp.com/biz/moore-coffee-shop-seattle?adjust_creative=microsoft&utm_campaign=yelp_feed&utm_medium=feed_v2&utm_source=microsoft"
    ],
    "rating": 4.5,
    "rating_distribution": {
      "1": 3,
      "2": 1,
      "3": 4,
      "4": 17,
      "5": 75
    },
    "rating_scale": 5,
    "rating_source": "Yelp",
    "rating_star_counts": {
      "1": 7,
      "2": 1,
      "3": 8,
      "4": 34,
      "5": 150
    },
    "rating_url": "https://www.yelp.com/biz/moore-coffee-shop-seattle?adjust_creative=microsoft&utm_campaign=yelp_feed&utm_medium=feed_v2&utm_source=microsoft",
    "review_count": 1385,
    "url": "https://www.bing.com/maps?q=Moore+Coffee+Shop&ypid=ypid%3AYN2446CBD7116FED4E",
    "website": "http://www.moorecoffeeshop.com/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The registered name of the business or place. |
| `results.address` | The complete street address of the location. |
| `results.lat` | The latitude coordinate of the venue. |
| `results.lng` | The longitude coordinate of the venue. |
| `results.opening_hours` | The daily operating hours structured by day of the week. |
| `results.attributes[]` | Service features and amenities available at the location, such as delivery or pickup. |
| `results.provider_ratings[].provider` | The name of the third-party review provider, such as Yelp or Tripadvisor. |
| `results.provider_ratings[].rating` | The average rating score assigned by the external provider. |

### Notes

- Accepts either a place ID string beginning with YN or a Bing Maps URL containing a ypid parameter.
- Submitting an ID that does not exist returns an empty result, while a URL without a valid ID returns a 422 status code.
- Fields not shown on Bing Maps for the specified venue are omitted from the response.
- Review text content is not provided in the response.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bing/maps-place-detail.json`](../../../catalog/models/bing/maps-place-detail.json) · Store page: https://www.sandbase.ai/model/bing/maps-place-detail
