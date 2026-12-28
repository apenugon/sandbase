# Bing Maps Local Business Search API: pricing, parameters and code examples

`bing/maps-search` · data API · Bing · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bing%2Fmaps-search#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Search for local businesses and venues on Bing Maps using a query keyword and optional coordinates. Returns location details including street address, geographical coordinates, ratings, and contact info.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=30 | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(30.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bing%2Fmaps-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bing%2Fmaps-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bing/maps-search", "keyword": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bing/maps-search', {'keyword': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bing/maps-search", {
  "keyword": "coffee"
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
	result, err := c.Run(ctx, "bing/maps-search", sandbase.Params{
		"keyword": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bing/maps-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Which page of listings to return, starting at 1; each page holds up to 30 businesses and is billed once (up to 20 pages).  |
| `limit` | integer |  | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. default `30`; range 1–30 |
| `keyword` | string | yes | What to look for on the map, a business name or category such as coffee or pizza.  |
| `language` | string |  | A two-letter language code such as en or de for the returned listings.  |
| `latitude` | string |  | The latitude of the map center, from -90 to 90, given together with longitude. Without a center Bing chooses the location, which may not be the city you want.  |
| `longitude` | string |  | The longitude of the map center, from -180 to 180, given together with latitude.  |

## Details

This endpoint returns points of interest and local businesses from Bing Maps matching a search term. Requests require a keyword and accept optional latitude and longitude coordinates to pin the search area. Results include addresses, phone numbers, external website links, review scores, and operating status.

### Use cases

- Locating restaurants or service providers near specific geographic coordinates.
- Collecting business phone numbers, street addresses, and websites for local directories.
- Evaluating review counts and rating scores for competitors within a target city.
- Checking whether venues in an area are open or closed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bing/maps-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | What to look for on the map, a business name or category such as coffee or pizza. |
| `language` | string | No | A two-letter language code such as en or de for the returned listings. |
| `latitude` | string | No | The latitude of the map center, from -90 to 90, given together with longitude. Without a center Bing chooses the location, which may not be the city you want. |
| `longitude` | string | No | The longitude of the map center, from -180 to 180, given together with latitude. |
| `page` | integer | No | Which page of listings to return, starting at 1; each page holds up to 30 businesses and is billed once (up to 20 pages). |
| `limit` | integer | No | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 25,
  "platform": "bing_maps",
  "results": [
    {
      "address": "459 S Hewitt St, Los Angeles, CA 90013",
      "category": "Cafe",
      "image_url": "https://www.bing.com/th?id=OLC.4cScBWpbA+pOaA480x360&pid=Local",
      "lat": 34.0419921875,
      "lng": -118.23543548583984,
      "name": "Urth Caffé",
      "open_state": "Opens in 13 mins",
      "phone": "(213) 797-4534",
      "place_id": "YNB8A6FB4DBE029AE5",
      "platform": "bing_maps",
      "rank": 1,
      "rating": 4,
      "rating_scale": 5,
      "rating_source": "Yelp",
      "review_count": 6215,
      "website": "https://www.urthcaffe.com/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of results returned in the response. |
| `results[].place_id` | The unique identifier for the place. |
| `results[].name` | The name of the business or place. |
| `results[].category` | The primary category describing the business type. |
| `results[].address` | The full street address of the location. |
| `results[].lat` | The latitude coordinate of the place. |
| `results[].lng` | The longitude coordinate of the place. |
| `results[].rating` | The average rating score for the business. |
| `results[].review_count` | The total number of user reviews recorded for the venue. |
| `results[].open_state` | The current operating status or time until opening. |

### Notes

- Provide latitude and longitude together to center results around a specific coordinate pair.
- The limit parameter accepts an integer between 1 and 30, with 30 as the default.
- Results can be paginated using the page parameter up to a maximum of 20 pages.
- Certain fields such as phone, website, hours_text, and place URL may be omitted if data is unavailable.

### Pricing

$0.001 per block of 30 rows: the default 30 rows cost $0.001, up to 30 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bing/maps-search.json`](../../../catalog/models/bing/maps-search.json) · Store page: https://www.sandbase.ai/model/bing/maps-search
