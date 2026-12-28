# Pinterest Seasonal Moment Trends API: pricing, parameters and code examples

`pinterest/seasonal-moment-trends` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fseasonal-moment-trends#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up seasonal engagement timelines and trend metrics for specific holidays or events on Pinterest by moment name and geographic region.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fseasonal-moment-trends#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fseasonal-moment-trends#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/seasonal-moment-trends", "moment": "christmas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/seasonal-moment-trends', {'moment': 'christmas'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/seasonal-moment-trends", {
  "moment": "christmas"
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
	result, err := c.Run(ctx, "pinterest/seasonal-moment-trends", sandbase.Params{
		"moment": "christmas",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/seasonal-moment-trends` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `moment` | string | yes | The holiday or season, by its English name as in the name of a seasonal_moments row, such as christmas or summer. A name Pinterest has no trend for in that region returns an empty result.  |
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, MX, AR, CO, MX+AR+CO+CL, BR, AU+NZ.  |

## Details

This endpoint retrieves trend timelines, takeoff dates, and peak engagement windows for seasonal events on Pinterest. It accepts an English event name such as christmas or summer alongside an optional region code. Responses include historical and predicted weekly search index values.

### Use cases

- Identify the takeoff date when interest in a holiday or season begins to climb.
- Forecast peak engagement windows for seasonal campaigns across specific regional markets.
- Compare seasonal trend durations between single-country and multi-country regional groupings.
- Track weekly engagement index values to analyze search momentum over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/seasonal-moment-trends" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"moment": "christmas"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `moment` | string | Yes | The holiday or season, by its English name as in the name of a seasonal_moments row, such as christmas or summer. A name Pinterest has no trend for in that region returns an empty result. |
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, MX, AR, CO, MX+AR+CO+CL, BR, AU+NZ. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seasonal_moment_trends",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:16:23+00:00",
    "has_prediction": true,
    "name": "christmas",
    "peak_date": "2026-12-07",
    "peak_length_days": 60,
    "platform": "pinterest",
    "region": "US",
    "takeoff_date": "2026-11-01",
    "weekly_values": [
      {
        "date": "2026-10-01",
        "is_predicted": false,
        "value": 11
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The English name of the seasonal event or holiday. |
| `results.region` | The country or multi-country region code for the trend data. |
| `results.takeoff_date` | The calendar date when engagement with the moment begins accelerating. |
| `results.peak_date` | The estimated or observed date of maximum engagement for the moment. |
| `results.peak_length_days` | The length of the peak engagement window measured in days. |
| `results.has_prediction` | Indicates whether the trend includes forward-looking forecast data. |
| `results.weekly_values[].date` | The starting calendar date for a specific weekly observation period. |
| `results.weekly_values[].value` | The engagement score or search volume index for that week. |
| `results.weekly_values[].is_predicted` | Indicates whether the weekly value represents a projection rather than historical data. |

### Notes

- Querying an event name that Pinterest does not track in the specified region returns an empty result.
- The region defaults to US when left unspecified in the request.
- Region values must match supported country codes or regional groupings such as GB+IE, DE+AT+CH, and SE+DK+FI+NO.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/seasonal-moment-trends.json`](../../../catalog/models/pinterest/seasonal-moment-trends.json) · Store page: https://www.sandbase.ai/model/pinterest/seasonal-moment-trends
