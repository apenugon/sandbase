# AMap Reverse Geocode API: pricing, parameters and code examples

`amap/reverse-geocode` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Freverse-geocode#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Find the administrative area and city adcode of a coordinate (needed by `weather` and `route_transit`), or the nearest named place.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Freverse-geocode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Freverse-geocode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/reverse-geocode", "location": "116.397428,39.90923"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/reverse-geocode', {'location': '116.397428,39.90923'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/reverse-geocode", {
  "location": "116.397428,39.90923"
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
	result, err := c.Run(ctx, "amap/reverse-geocode", sandbase.Params{
		"location": "116.397428,39.90923",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/reverse-geocode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `location` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |

## Details

The AMap Reverse Geocode API converts geographic coordinates into administrative location data, street addresses, and nearby landmarks. It requires a single input string containing longitude and latitude in the GCJ-02 coordinate system. The response includes administrative divisions with adcodes, nearby road details, and the closest point of interest.

### Use cases

- Retrieve the city administrative code (city_adcode) from a device's coordinates to query regional transit routes or forecasts.
- Resolve a user's current GPS location into a human-readable street address and house number.
- Identify the nearest landmark or point of interest for location tagging in check-in features.
- Determine the closest road and its directional offset for vehicle positioning applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/reverse-geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "116.397428,39.90923"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "adcode": "110101",
  "city": "北京市",
  "city_adcode": "110000",
  "city_code": "010",
  "country": "中国",
  "country_code": "CN",
  "description": "北京市,北京市,东城区",
  "district": "东城区",
  "district_adcode": "110101",
  "house_number": "69号",
  "location": "116.397428,39.90923",
  "nearest_poi": {
    "adcode": "110101",
    "address": "长安街北侧",
    "latitude": 39.909187,
    "longitude": 116.397463,
    "name": "天安门",
    "poiid": "B000A60DA1",
    "url": "https://www.amap.com/detail/B000A60DA1"
  },
  "observed_at_ms": 1798333236295,
  "position": "在天安门附近, 在广场西路旁边, 靠近西长安街--广场西侧路路口",
  "province": "北京市",
  "province_adcode": "110000",
  "roads": [
    {
      "direction": "East",
      "distance_m": 152,
      "latitude": 39.9091,
      "level": "7",
      "longitude": 116.396,
      "name": "广场西路",
      "road_id": "010J50F00202065684",
      "width_m": 4
    }
  ],
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/regeo"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `city_adcode` | Six-digit administrative division code for the city level, used by query APIs like weather and transit. |
| `district` | Name of the district or county corresponding to the coordinate location. |
| `position` | Natural-language descriptive text detailing the coordinate's proximity to landmarks and intersections. |
| `nearest_poi.name` | Name of the closest point of interest (POI) to the requested coordinate. |
| `nearest_poi.poiid` | Unique AMap identifier for the nearest point of interest. |
| `roads[].name` | Name of a nearby road identified in relation to the coordinate. |
| `roads[].distance_m` | Distance from the input coordinate to the road in meters. |
| `roads[].direction` | Compass direction from the input coordinate to the nearby road. |

### Notes

- The input `location` must be formatted as `longitude,latitude` using China's GCJ-02 coordinate system rather than standard WGS-84 coordinates.
- Administrative codes such as `city_adcode` returned in the response can be directly passed into [amap/weather](/apis/amap/weather) or [amap/route-transit](/apis/amap/route-transit).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/reverse-geocode.json`](../../../catalog/models/amap/reverse-geocode.json) · Store page: https://www.sandbase.ai/model/amap/reverse-geocode
