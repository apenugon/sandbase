# Kalshi Exchange Schedule and Trading Hours API: pricing, parameters and code examples

`kalshi/exchange-schedule` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fexchange-schedule#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the weekly operating schedule, standard trading sessions, and planned maintenance windows for the Kalshi exchange.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fexchange-schedule#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fexchange-schedule#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/exchange-schedule"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/exchange-schedule', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/exchange-schedule", {});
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
	result, err := c.Run(ctx, "kalshi/exchange-schedule", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/exchange-schedule` with the body above minus `model`.

## Details

This endpoint provides Kalshi's standard daily operating hours alongside any scheduled maintenance windows. It returns session opening and closing intervals for each day of the week in US Eastern Time. The endpoint requires no input parameters.

### Use cases

- Verify whether the exchange is currently active before triggering automated orders.
- Pause trading algorithms during scheduled exchange maintenance intervals.
- Display daily session opening and closing times on a market dashboard.
- Detect intraday schedule breaks such as maintenance pauses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/exchange-schedule" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "exchange_schedule",
  "platform": "kalshi",
  "results": {
    "collected_at": "2026-12-27T18:14:38+00:00",
    "maintenance_windows": [],
    "platform": "kalshi",
    "standard_hours": [
      {
        "end_time": "2200-12-01T00:00:00Z",
        "friday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ],
        "monday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ],
        "saturday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ],
        "start_time": "2024-12-01T00:00:00Z",
        "sunday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ],
        "thursday": [
          {
            "close_time": "03:00",
            "open_time": "00:00"
          }
        ],
        "tuesday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ],
        "wednesday": [
          {
            "close_time": "00:00",
            "open_time": "00:00"
          }
        ]
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier for the returned schedule action. |
| `platform` | Name of the target exchange platform. |
| `results.collected_at` | Timestamp indicating when the schedule information was retrieved. |
| `results.maintenance_windows` | List of planned exchange maintenance periods during which trading is suspended. |
| `results.standard_hours[].start_time` | Timestamp marking the start of the validity period for the schedule. |
| `results.standard_hours[].end_time` | Timestamp marking the end of the validity period for the schedule. |
| `results.standard_hours[].thursday[].open_time` | Session start time for Thursday intervals in US Eastern Time. |
| `results.standard_hours[].thursday[].close_time` | Session end time for Thursday intervals in US Eastern Time. |

### Notes

- No request parameters or body inputs are required.
- Daily operating times within standard hours are reported in US Eastern Time.
- The maintenance windows array returns empty when no downtime is scheduled.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/exchange-schedule.json`](../../../catalog/models/kalshi/exchange-schedule.json) · Store page: https://www.sandbase.ai/model/kalshi/exchange-schedule
