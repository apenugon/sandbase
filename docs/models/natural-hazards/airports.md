# Natural Hazards Airport Search API: pricing, parameters and code examples

`natural-hazards/airports` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairports#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

Search worldwide airports, heliports, and landing strips by name, code, country, or facility type. Returns geographic coordinates, standard identification codes, municipality details, and elevation metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairports#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairports#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/airports"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/airports', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/airports", {});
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
	result, err := c.Run(ctx, "natural-hazards/airports", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/airports` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `iata` | string |  | Three-character IATA code, such as PVG.  |
| `icao` | string |  | Four-character ICAO code, such as ZSPD.  |
| `keyword` | string |  | Airport name, city or code, such as shanghai. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `airport_type` | string |  | large_airport, medium_airport, small_airport, heliport, seaplane_base, balloonport or closed.  |
| `country_code` | string |  | Two-letter country code, such as JP.  |

## Details

This API returns global records for active and closed airfields, including large commercial hubs, small airstrips, and heliports. Users can filter entries using IATA codes, ICAO codes, country codes, facility types, or freeform text keywords. Each record includes geographic coordinates, elevation, region codes, and scheduled service status.

### Use cases

- Locate regional airports and heliports within specific hazard or disaster zones.
- Resolve three-letter IATA or four-letter ICAO codes to geographic coordinates.
- Filter airfields by country and facility type for infrastructure mapping.
- Identify available air transport facilities by municipality name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/airports" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `airport_type` | string | No | large_airport, medium_airport, small_airport, heliport, seaplane_base, balloonport or closed. |
| `country_code` | string | No | Two-letter country code, such as JP. |
| `iata` | string | No | Three-character IATA code, such as PVG. |
| `icao` | string | No | Four-character ICAO code, such as ZSPD. |
| `keyword` | string | No | Airport name, city or code, such as shanghai. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "airports",
  "count": 20,
  "next_page_token": "pt1.iuoJEgz0KeeMF1V2SbjMeCfRhJyNLbXheHpJWU-U12Er2EjYDnbu8ciGEraTW1Qke1QoxUp4p2ooNY9L8X1koxM4SlzngAsu-PTqobLxAALuGSMQAOi8G1FB8Tm9lF-BfowV6DzlOctiQQV0b9KW20fRi...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "natural_hazards",
  "results": [
    {
      "airport_id": "10309",
      "airport_type": "small_airport",
      "attribution": "Airport reference data from OurAirports (https://ourairports.com/data/) in the Public Domain.",
      "collected_at": "2026-12-27T14:53:51+00:00",
      "continent": "NA",
      "country_code": "US",
      "elevation_ft": 66,
      "has_scheduled_service": true,
      "iata": "BYW",
      "icao": "38WA",
      "ident": "38WA",
      "latitude": 48.579162,
      "license": "Public-Domain",
      "longitude": -122.823844,
      "municipality": "Blakely Island",
      "name": "Blakely Island Airport",
      "platform": "natural_hazards",
      "rank": 1,
      "region_code": "US-WA",
      "source": "ourairports",
      "total_count": 86602
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].airport_id` | Unique numerical identifier for the airfield record. |
| `results[].name` | Official or recognized name of the airport or landing site. |
| `results[].airport_type` | Classification of the facility, such as small_airport, medium_airport, large_airport, or heliport. |
| `results[].country_code` | Two-letter ISO country code where the facility resides. |
| `results[].iata` | Three-character IATA airport code, if assigned. |
| `results[].icao` | Four-character ICAO airport code, if assigned. |
| `results[].latitude` | Latitude coordinate of the airfield in decimal degrees. |
| `results[].longitude` | Longitude coordinate of the airfield in decimal degrees. |
| `results[].elevation_ft` | Field elevation measured in feet above mean sea level. |
| `next_page_token` | Pagination token required to retrieve the subsequent page of results. |

### Notes

- Responses contain up to 20 records per page.
- To view subsequent records, supply the returned next_page_token as the page_token query parameter without altering other filters.
- The airport_type filter accepts large_airport, medium_airport, small_airport, heliport, seaplane_base, balloonport, or closed.
- The final page of results omits the next_page_token field.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/airports.json`](../../../catalog/models/natural-hazards/airports.json) · Store page: https://www.sandbase.ai/model/natural-hazards/airports
