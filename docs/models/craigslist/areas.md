# Craigslist City Sites API: pricing, parameters and code examples

`craigslist/areas` · data API · Craigslist · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/craigslist.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=craigslist%2Fareas#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List Craigslist regional site locations, host subdomains, coordinates, and subarea divisions, with an optional limit parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fareas#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fareas#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "craigslist/areas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('craigslist/areas', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("craigslist/areas", {});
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
	result, err := c.Run(ctx, "craigslist/areas", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/craigslist/areas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the full directory of Craigslist city sites and local divisions in a single call. Results include host subdomains, area identifiers, geographic coordinates, timezones, and nested subareas. An optional limit parameter restricts the total number of records returned.

### Use cases

- Map Craigslist city subdomains to geographic coordinates and timezones.
- Lookup subarea codes for metropolitan areas split into distinct zones.
- Populate regional dropdown filters for localized market coverage.
- Verify available Craigslist coverage across specific states and countries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/craigslist/areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "areas",
  "count": 707,
  "platform": "craigslist",
  "results": [
    {
      "area_id": "1",
      "city": "sfbay",
      "collected_at": "2026-12-27T08:38:13+00:00",
      "country_code": "US",
      "lat": 37.5,
      "lng": -122.25,
      "name": "SF bay area",
      "platform": "craigslist",
      "rank": 1,
      "state": "CA",
      "subareas": [
        "sfc"
      ],
      "subareas_detail": [
        {
          "name": "city of san francisco",
          "subarea": "sfc"
        }
      ],
      "timezone": "America/Los_Angeles"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of regional site records returned in the response. |
| `results[].area_id` | Unique numeric identifier for the Craigslist area. |
| `results[].city` | Host name or subdomain used by the Craigslist site. |
| `results[].name` | Display name of the metropolitan area or region. |
| `results[].country_code` | Two-letter ISO country code for the site. |
| `results[].state` | Two-letter state or province code, absent for areas without one. |
| `results[].lat` | Latitude coordinate of the area center. |
| `results[].lng` | Longitude coordinate of the area center. |
| `results[].subareas_detail[].subarea` | Short code string representing a specific subarea division. |
| `results[].timezone` | IANA timezone identifier for the regional site. |

### Notes

- Omit the limit parameter to retrieve every site in a single response without pagination.
- The limit parameter must be a positive integer (1 or higher) to cap the maximum number of returned rows.
- The state field is omitted from the result object for countries that do not use state or province codes.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/craigslist/areas.json`](../../../catalog/models/craigslist/areas.json) · Store page: https://www.sandbase.ai/model/craigslist/areas
