# AMap Route Cycling API: pricing, parameters and code examples

`amap/route-cycling` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Froute-cycling#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Bicycle or e-bike routing inside mainland China.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-cycling#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-cycling#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/route-cycling", "destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/route-cycling', {'destination': '116.481488,39.990464', 'origin': '116.397428,39.90923'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/route-cycling", {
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
	result, err := c.Run(ctx, "amap/route-cycling", sandbase.Params{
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

Same call via the path form: `POST /v1/api/amap/route-cycling` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `origin` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |
| `electric` | boolean |  | true plans for an electric bike (rideType=1) instead of a bicycle (rideType=0).  |
| `destination` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |

## Details

This API calculates cycling and electric bike routes between two points in mainland China. It requires origin and destination coordinates in the GCJ-02 datum, with an optional flag to switch from standard bicycle to electric bike routing. The response includes route candidates with total distances, travel durations, and turn-by-turn navigation steps.

### Use cases

- Calculating bike courier delivery times and travel distances across urban areas.
- Displaying turn-by-turn navigation overlays for micromobility and bike-share applications.
- Estimating battery usage and route duration for electric bikes on city roads.
- Evaluating non-motorized transport accessibility between specific origin and destination coordinates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/route-cycling" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `destination` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |
| `electric` | boolean | No | true plans for an electric bike (rideType=1) instead of a bicycle (rideType=0). |
| `origin` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "destination": "116.481488,39.990464",
  "electric": false,
  "mode": "cycling",
  "observed_at_ms": 1798333240551,
  "origin": "116.397428,39.90923",
  "routes": [
    {
      "distance_m": 14222,
      "duration_s": 5162,
      "steps": [
        {
          "action": "向左前方行驶",
          "assistant_action": null,
          "distance_m": 215,
          "duration_s": 78,
          "instruction": "向东骑行215米向左前方行驶",
          "orientation": "东",
          "polyline": "116.398641,39.90947;116.398746,39.909397;116.398811,39.909249;116.398832,39.909188;116.398832,39.909188;116.398859,39.90911;116.398928,39.909054;116.399054,3...",
          "road_name": null
        }
      ]
    }
  ],
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getRideRoutePlan?fromX=116.397428&fromY=39.90923&toX=116.481488&toY=39.990464&rideType=0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of alternative route options returned in the routes array. |
| `electric` | Boolean flag indicating whether the plan was calculated for an electric bike (true) or a standard bicycle (false). |
| `routes[].distance_m` | Total travel distance for the route option, in meters. |
| `routes[].duration_s` | Estimated travel time for the route option, in seconds. |
| `routes[].steps[].action` | Maneuver action required at the step, such as turning direction. |
| `routes[].steps[].distance_m` | Distance covered by the individual step, in meters. |
| `routes[].steps[].duration_s` | Estimated travel duration for the individual step, in seconds. |
| `routes[].steps[].instruction` | Natural-language navigation guidance text for the step. |
| `routes[].steps[].polyline` | Semicolon-delimited list of GCJ-02 longitude,latitude coordinate pairs mapping the step geometry. |

### Notes

- Coordinates for origin and destination must be formatted as longitude,latitude strings using the GCJ-02 coordinate reference system rather than WGS-84.
- Set the electric parameter to true to adjust routing assumptions and speeds for e-bikes instead of traditional pedal bicycles.
- For pedestrian navigation or vehicular paths instead of cycling, consider [amap/route-walking](/apis/amap/route-walking) or [amap/route-driving](/apis/amap/route-driving).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/route-cycling.json`](../../../catalog/models/amap/route-cycling.json) · Store page: https://www.sandbase.ai/model/amap/route-cycling
