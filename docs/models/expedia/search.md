# Expedia Hotel Search API: pricing, parameters and code examples

`expedia/search` · data API · Expedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/expedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=expedia%2Fsearch#inspect)

**Price:** $0.002084–$0.018756 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for hotels and accommodation listings on Expedia by destination keyword. Returns property details, nightly rates, total rates, review scores, and direct listing links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=24 | 0.002084 |
| limit=200 | 0.018756 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 24) * 1.0)) / 24.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/search", "keyword": "Paris"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('expedia/search', {'keyword': 'Paris'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("expedia/search", {
  "keyword": "Paris"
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
	result, err := c.Run(ctx, "expedia/search", sandbase.Params{
		"keyword": "Paris",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/expedia/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Hotel result order for search: distance, price_asc, price_desc, or top_rated. Without it, results follow Expedia's recommended order.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 24). Billed per block of 24 rows. default `24`; range 1–200 |
| `keyword` | string | yes | Specifies the hotel destination for search actions or the pick-up location or full Expedia carsearch URL for car_rental. When a full URL is provided for car_rental, its embedded parameters override standalone date…  |
| `currency` | string |  | Sets the display currency for hotel search pricing, defaulting to USD without modifying API billing currencies. It does not change the currency of car_rental results.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves hotel and accommodation listings matching a target location keyword. Each entry contains pricing details, customer review ratings, neighborhood names, and direct Expedia URLs. Optional parameters allow filtering by currency, sorting by price or rating, and paginating through results.

### Use cases

- Compare nightly lodging rates across different neighborhoods in a destination city.
- Collect review ratings and guest counts to identify top-ranked accommodations.
- Track discount percentages on hotel listings over time.
- Generate direct booking reference links for travel itinerary planners.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/expedia/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Paris"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the hotel destination for search actions or the pick-up location or full Expedia carsearch URL for car_rental. When a full URL is provided for car_rental, its embedded parameters override standalone date inputs. It does not query flight availability. |
| `currency` | string | No | Sets the display currency for hotel search pricing, defaulting to USD without modifying API billing currencies. It does not change the currency of car_rental results. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Hotel result order for search: distance, price_asc, price_desc, or top_rated. Without it, results follow Expedia's recommended order. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 24). Billed per block of 24 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 24,
  "next_page_token": "pt1.9SywrhkUxLuQaAr2lyV4vx3KM0-VQlbR8T-vPXgLKNDqTW5G8HfwXkHgdQ1X7QkM6Lf952JONetf-9vvQm94FkNNBXNMXyvKcgH3pnkrLVPy4ibj_lTWeGoCUUxJnm7suAwJc7bNhwu3K3e3EhcdOv4Zz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "expedia",
  "results": [
    {
      "discount_percent": 9,
      "hotel_id": "565298",
      "image_url": "https://images.trvl-media.com/lodging/1000000/570000/565300/565298/v2/a5f20703.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "name": "Hotel Des Arts Paris Montmartre",
      "neighborhood": "Montmartre",
      "platform": "expedia",
      "price_per_night": 184,
      "price_total": 221,
      "provider": "expedia",
      "rating": 9.8,
      "rating_label": "Exceptional",
      "rating_scale": 10,
      "region": "Paris, France",
      "review_count": 1063,
      "url": "https://www.expedia.com/Paris-Hotels-Hotel-Des-Arts-Paris-Montmartre.h565298.Hotel-Information?chkin=2027-01-26&chkout=2027-01-27&x_pwa=1&rfrr=HSR&pwa_ts=179...",
      "vip_access": false
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].hotel_id` | Unique identifier for the hotel listing on Expedia. |
| `results[].name` | Name of the hotel or property. |
| `results[].neighborhood` | Specific district or neighborhood where the property is located. |
| `results[].price_per_night` | Cost per night for the accommodation in the chosen currency. |
| `results[].price_total` | Total cost for the stay duration. |
| `results[].rating` | Average guest review rating on a scale up to ten. |
| `results[].review_count` | Total number of reviews submitted by guests. |
| `results[].discount_percent` | Percentage discount applied to the listing. |
| `next_page_token` | Opaque token passed to fetch the subsequent page of search results. |

### Notes

- Pass page_token using the next_page_token value from the previous response to retrieve the next page of results.
- Tokens remain valid for 24 hours, and the final page omits next_page_token.
- The limit parameter accepts integers between 1 and 200, defaulting to 24.
- Supported sort options include distance, price_asc, price_desc, and top_rated.

### Pricing

$0.002084 per block of 24 rows: the default 24 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/expedia/search.json`](../../../catalog/models/expedia/search.json) · Store page: https://www.sandbase.ai/model/expedia/search
