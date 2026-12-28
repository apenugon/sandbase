# Eventbrite Popular Cities API: pricing, parameters and code examples

`eventbrite/popular-cities` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fpopular-cities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List featured Eventbrite cities along with their location slugs and rankings. Accepts an optional limit parameter to restrict the count of returned locations.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=18 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(18.0, Math.max(1.0, (params.limit ?? 18) * 1.0)) / 18.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fpopular-cities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fpopular-cities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/popular-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/popular-cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/popular-cities", {});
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
	result, err := c.Run(ctx, "eventbrite/popular-cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/popular-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 18 (default 18). Billed per block of 18 rows. default `18`; range 1–18 |

## Details

This endpoint returns the top featured cities and locations listed on Eventbrite, including online event hubs. It outputs location slugs, rankings, regions, and directory URLs. The only request parameter is an optional limit specifying the number of cities to return.

### Use cases

- Obtain valid location slugs to query city-specific events in related endpoints.
- Populate location selection menus in an event discovery application.
- Monitor top-ranked metropolitan event hubs featured on the platform.
- Extract direct URLs for regional Eventbrite event landing pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/popular-cities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Rows to return, 1 to 18 (default 18). Billed per block of 18 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "popular_cities",
  "count": 18,
  "platform": "eventbrite",
  "results": [
    {
      "city": "New York",
      "country": "US",
      "location_slug": "ny--new-york",
      "platform": "eventbrite",
      "rank": 1,
      "region": "NY",
      "url": "https://www.eventbrite.com/d/ny--new-york/all-events/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of locations returned in the response. |
| `results[]` | List of featured city and location objects. |
| `results[].city` | Name of the featured city. |
| `results[].country` | Two-letter country code for the city. |
| `results[].location_slug` | Identifier used to target this location in other city-based endpoints. |
| `results[].rank` | Numerical rank of the city based on featured placement. |
| `results[].region` | State, province, or region code for the city. |
| `results[].url` | Direct URL to the city event index page on Eventbrite. |

### Notes

- The limit parameter accepts an integer between 1 and 18, defaulting to 18.
- Use the returned location_slug values to query other location-specific endpoints.
- Results are ordered by the rank field in ascending order.

### Pricing

$0.0045 per block of 18 rows: the default 18 rows cost $0.0045, up to 18 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/popular-cities.json`](../../../catalog/models/eventbrite/popular-cities.json) · Store page: https://www.sandbase.ai/model/eventbrite/popular-cities
