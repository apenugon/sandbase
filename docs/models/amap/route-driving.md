# AMap Route Driving API: pricing, parameters and code examples

`amap/route-driving` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Froute-driving#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Car routing inside mainland China with live traffic.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-driving#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Froute-driving#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/route-driving", "destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/route-driving', {'destination': '116.481488,39.990464', 'origin': '116.397428,39.90923'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/route-driving", {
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
	result, err := c.Run(ctx, "amap/route-driving", sandbase.Params{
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

Same call via the path form: `POST /v1/api/amap/route-driving` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `origin` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |
| `strategy` | number |  | AMap driving strategy (policy2): 0 fastest, 1 cheapest, 2 shortest, 3 no highway, 4 avoid congestion, ... as the site's route planner exposes them.  |
| `destination` | string | yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$.  |

## Details

The AMap Route Driving API calculates driving directions between two points in mainland China based on real-time traffic. It requires an origin and a destination coordinate pair specified in the GCJ-02 datum, along with an optional routing strategy preference. The API returns total distance, travel duration, toll fees, traffic light counts, estimated taxi fares, and step-by-step turn instructions with coordinate polylines.

### Use cases

- Calculating road travel times and toll expenses for intercity freight and logistics dispatch.
- Estimating trip durations and passenger taxi fares for ride-hailing and travel applications.
- Rendering turn-by-turn navigation lines and road instructions on mapping interfaces.
- Planning alternative driving routes to avoid highway tolls or high-congestion corridors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/route-driving" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "116.481488,39.990464", "origin": "116.397428,39.90923"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `destination` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |
| `origin` | string | Yes | GCJ-02 coordinate as `longitude,latitude` (the datum AMap uses; not WGS-84), e.g. `116.397428,39.90923`. Pattern: ^-?[0-9]{1,3}(\.[0-9]+)?,-?[0-9]{1,2}(\.[0-9]+)?$. |
| `strategy` | number | No | AMap driving strategy (policy2): 0 fastest, 1 cheapest, 2 shortest, 3 no highway, 4 avoid congestion, ... as the site's route planner exposes them. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "destination": "116.481488,39.990464",
  "mode": "driving",
  "observed_at_ms": 1798333239853,
  "origin": "116.397428,39.90923",
  "routes": [
    {
      "distance_m": 16914,
      "duration_s": 1909,
      "restriction": "0",
      "steps": [
        {
          "action": "右转",
          "assistant_action": null,
          "distance_m": 391,
          "duration_s": 73,
          "instruction": "向北行驶391米右转",
          "orientation": "北",
          "polyline": "116.397437,39.90923;116.397383,39.910373;116.397346,39.911211;116.397281,39.912605;116.397276,39.912766",
          "road_name": "内部道路",
          "toll_distance_m": 0,
          "tolls_cny": 0
        }
      ],
      "strategy": "速度最快",
      "toll_distance_m": 0,
      "tolls_cny": 0,
      "traffic_lights": 12
    }
  ],
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getCarRoutePlan?fromX=116.397428&fromY=39.90923&toX=116.481488&toY=39.990464&policy2=0&dataTime=now",
  "strategy": 0,
  "taxi_cost_cny": 47
}
```

### Response fields

| Field | Meaning |
|---|---|
| `routes[].distance_m` | Total driving distance for the route in meters. |
| `routes[].duration_s` | Estimated travel duration in seconds based on current traffic conditions. |
| `routes[].tolls_cny` | Total toll fees incurred along the route in Chinese Yuan (CNY). |
| `routes[].traffic_lights` | Total number of traffic lights along the route. |
| `routes[].steps[].instruction` | Turn-by-turn driving instruction text for this step. |
| `routes[].steps[].polyline` | Semicolon-separated GCJ-02 longitude and latitude coordinates defining the path of this step. |
| `routes[].steps[].road_name` | Name of the road or street segment for this step. |
| `taxi_cost_cny` | Estimated standard taxi fare for the trip in Chinese Yuan (CNY). |
| `observed_at_ms` | Epoch timestamp in milliseconds when the route plan and traffic conditions were recorded. |

### Notes

- Coordinates must be formatted as `longitude,latitude` using China's GCJ-02 coordinate system, not standard WGS-84.
- The `strategy` parameter accepts numeric codes to balance routing tradeoffs: 0 for fastest, 1 for cheapest, 2 for shortest, 3 for avoiding highways, and 4 for avoiding congestion.
- For alternative transportation modes over the same coordinates, see [amap/route-transit](/apis/amap/route-transit), [amap/route-cycling](/apis/amap/route-cycling), and [amap/route-walking](/apis/amap/route-walking).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/route-driving.json`](../../../catalog/models/amap/route-driving.json) · Store page: https://www.sandbase.ai/model/amap/route-driving
