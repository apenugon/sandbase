# Natural Hazards Space Weather Alerts API: pricing, parameters and code examples

`natural-hazards/space-weather` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fspace-weather#inspect)

**Price:** $0.020897 per run in this example (actual price may vary) · **Modes:** sync

Retrieve recent space weather alert messages or storm scales from yesterday to three days ahead.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.020897 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.020897)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fspace-weather#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fspace-weather#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/space-weather"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/space-weather', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/space-weather", {});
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
	result, err := c.Run(ctx, "natural-hazards/space-weather", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/space-weather` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `metric` | string |  | alerts for alert texts (default) or scales for the storm scales from yesterday to three days ahead.  |

## Details

This endpoint provides space weather notification texts or radio, solar radiation, and geomagnetic storm scales. Callers select between alert messages and storm scales using the metric parameter. It returns up to 20 items in a single response.

### Use cases

- Track ongoing geomagnetic and radiation storm alerts for satellite operations.
- Display multi-day space weather scale forecasts on scientific dashboards.
- Archive high-energy electron flux notifications for atmospheric research.
- Feed solar activity warnings into high-frequency radio monitoring systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/space-weather" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | alerts for alert texts (default) or scales for the storm scales from yesterday to three days ahead. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "space_weather",
  "count": 20,
  "platform": "natural_hazards",
  "results": [
    {
      "attribution": "Space weather data from NOAA Space Weather Prediction Center (https://www.swpc.noaa.gov); not an official NOAA endorsement.",
      "collected_at": "2026-12-27T14:53:58+00:00",
      "label": "EF3A",
      "license": "US-Public-Domain",
      "message": "Space Weather Message Code: ALTEF3\r\nSerial Number: 3794\r\nIssue Time: 2026 Dec 27 0723 UTC\r\n\r\nCONTINUED ALERT: Electron 2MeV Integral Flux exceeded 1,000pfu\nC...",
      "metric": "alerts",
      "platform": "natural_hazards",
      "product_id": "EF3A",
      "rank": 1,
      "recorded_at": "2026-12-27T07:23:42+00:00",
      "source": "noaa_swpc"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of records returned in the response. |
| `results[].message` | The full text description and metadata of the space weather alert. |
| `results[].label` | The short code identifying the specific alert classification. |
| `results[].product_id` | The product identifier assigned to the notification type. |
| `results[].rank` | The numerical order of the record in the returned list. |
| `results[].recorded_at` | The timestamp when the alert was issued in UTC. |
| `results[].collected_at` | The timestamp when the alert record was gathered in UTC. |

### Notes

- The metric parameter accepts 'alerts' for text notifications or 'scales' for storm scale forecasts.
- Responses contain up to 20 results and do not support pagination.
- The limit parameter caps the number of returned results without changing the underlying dataset.

### Pricing

$0.020897 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/space-weather.json`](../../../catalog/models/natural-hazards/space-weather.json) · Store page: https://www.sandbase.ai/model/natural-hazards/space-weather
