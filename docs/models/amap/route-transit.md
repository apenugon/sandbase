# AMap Route Transit API: pricing, parameters and code examples

`amap/route-transit` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Froute-transit#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Bus and metro routing inside mainland China, within one city or between nearby cities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-transit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-transit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/route-transit", "destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/route-transit', {'destination': '116.481488,39.990464', 'origin': '116.397428,39.90923'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/route-transit", {
  "destination": "116.481488,39.990464",
  "origin": "116.397428,39.90923"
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
	result, err := c.Run(ctx, "amap/route-transit", sandbase.Params{
		"destination": "116.481488,39.990464",
		"origin": "116.397428,39.90923",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/route-transit` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `origin` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |
| `strategy` | number |  | AMap transit strategy (type): 0 recommended, 1 cheapest, 2 fewest transfers, 3 least walking, 4 most comfortable, 5 no subway, ... as the site's planner exposes them.  |
| `destination` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |
| `origin_adcode` | string |  | City adcode of the origin; resolved from the coordinates when omitted. Pattern: ^[0-9]{6}$.  |
| `destination_adcode` | string |  | City adcode of the destination; resolved from the coordinates when omitted. Pattern: ^[0-9]{6}$.  |

## Details

This API calculates public transit itineraries between two points in mainland China, including bus and metro connections, walking segments, estimated durations, and fares. It requires origin and destination coordinates formatted in the GCJ-02 spatial reference system, with optional city administrative codes and routing preferences.

### Use cases

- Displaying step-by-step bus and subway travel directions within Chinese cities.
- Comparing transit travel times and transit fares against driving or cycling options.
- Finding public transit routes that minimize transfers or eliminate subway segments.
- Calculating estimated carbon footprints and walking distances for eco-friendly urban journeys.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/route-transit" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `destination` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |
| `destination_adcode` | string | No | City adcode of the destination; resolved from the coordinates when omitted. Pattern: ^[0-9]{6}$. |
| `origin` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |
| `origin_adcode` | string | No | City adcode of the origin; resolved from the coordinates when omitted. Pattern: ^[0-9]{6}$. |
| `strategy` | number | No | AMap transit strategy (type): 0 recommended, 1 cheapest, 2 fewest transfers, 3 least walking, 4 most comfortable, 5 no subway, ... as the site's planner exposes them. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "destination": "116.481488,39.990464",
  "destination_adcode": "110000",
  "mode": "transit",
  "observed_at_ms": 1798333243427,
  "origin": "116.397428,39.90923",
  "origin_adcode": "110000",
  "routes": [
    {
      "carbon_g": 5852,
      "currency": "元",
      "distance_m": 20012,
      "duration_s": 5559,
      "fare_cny": 5,
      "final_walk_m": 1009,
      "final_walk_s": 903,
      "index": 0,
      "night": false,
      "ride_distance_m": 0,
      "route_type": "2",
      "segments": [
        {
          "color": "CC0000",
          "direction": "环球度假区",
          "first_departure": "05:09",
          "from_station": "天安门西",
          "from_station_id": "110100023110015",
          "from_station_poiid": "BS10012438",
          "interval": "首站发车约6分钟/趟",
          "last_departure": "22:47",
          "line_id": "110100023110",
          "line_name": "地铁1号线八通线(苹果园--环球度假区)",
          "line_short_name": "地铁1号线八通线",
          "price_cny": 5,
          "ride_distance_m": 7210,
          "ride_duration_s": 1080,
          "stops_between": 6,
          "to_station": "大望路",
          "to_station_id": "110100023110022",
          "to_station_poiid": "BS10026474",
          "vehicle_type": "2",
          "via_stations": [
            "天安门东"
          ],
          "wait_s": 180,
          "walk_to_station_m": 2033,
          "walk_to_station_s": 2057
        }
      ],
      "tags": [
        "无堵车风险"
      ],
      "walk_distance_m": 3345
    }
  ],
  "routing_date": "2026-12-27",
  "same_city": true,
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getBusRoutePlan?x1=116.397428&y1=39.90923&x2=116.481488&y2=39.990464&ad1=110000&ad2=110000&type=0&dateTime=",
  "straight_distance_m": 16198,
  "strategy": 0,
  "taxi_cost_cny": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of suggested transit routes returned in the response. |
| `same_city` | A boolean indicating whether the origin and destination coordinates reside within the same municipal administrative boundary. |
| `routes[].distance_m` | Total traveling distance for the route in meters, combining transit rides and walking. |
| `routes[].duration_s` | Total estimated trip duration in seconds, including wait times and transfers. |
| `routes[].fare_cny` | Total estimated public transit ticket fare for the entire itinerary in Chinese Yuan (CNY). |
| `routes[].carbon_g` | Estimated carbon emissions saved or generated by the trip in grams. |
| `routes[].segments[].line_name` | The full display name and terminus direction of the transit service or metro line. |
| `routes[].segments[].stops_between` | The count of intermediary stations or bus stops passed along this segment between boarding and alighting. |
| `routes[].segments[].walk_to_station_m` | Walking distance in meters needed to reach the segment's boarding station from the prior point. |
| `routes[].segments[].vehicle_type` | A numeric code indicating the vehicle category, such as bus or subway line. |

### Notes

- Coordinates must be supplied as GCJ-02 `longitude,latitude` strings rather than standard WGS-84 coordinates.
- If `origin_adcode` or `destination_adcode` are omitted, six-digit city codes are automatically resolved from coordinates via [amap/reverse-geocode](/apis/amap/reverse-geocode).
- The `strategy` parameter accepts integer codes from 0 to 5 to prioritize criteria like least transfers, lowest fare, or avoiding subways.
- Alternative door-to-door ground options can be compared using [amap/route-driving](/apis/amap/route-driving) or [amap/route-walking](/apis/amap/route-walking).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/route-transit.json`](../../../catalog/models/amap/route-transit.json) · Store page: https://www.sandbase.ai/model/amap/route-transit
