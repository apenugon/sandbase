# Kalshi Event Tracked Asset Prices API: pricing, parameters and code examples

`kalshi/live-prices` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Flive-prices#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up the underlying asset price history tracked by a Kalshi event using its ticker or URL. Returns up to 300 historical price points arranged chronologically from oldest to newest.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Flive-prices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Flive-prices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/live-prices", "event_ticker": "KXBTCMAXY-26DEC31"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/live-prices', {'event_ticker': 'KXBTCMAXY-26DEC31'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/live-prices", {
  "event_ticker": "KXBTCMAXY-26DEC31"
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
	result, err := c.Run(ctx, "kalshi/live-prices", sandbase.Params{
		"event_ticker": "KXBTCMAXY-26DEC31",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/live-prices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_ticker` | string | yes | An event ticker such as KXGOLDD-26DEC2317, or the event's kalshi.com link.  |

## Details

This endpoint retrieves the historical prices of the underlying asset that a Kalshi event tracks, such as cryptocurrencies, commodities, or indices. It requires an event ticker or a direct Kalshi URL as input. The response provides up to 300 historical data points with timestamps ordered from oldest to newest.

### Use cases

- Plotting historical underlying asset movements against event contract criteria.
- Auditing how close an asset like Bitcoin or gold approached an event target value over time.
- Feeding historical underlying price series into algorithmic forecasting models.
- Visualizing asset price fluctuations leading up to market resolution.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/live-prices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_ticker": "KXBTCMAXY-26DEC31"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_ticker` | string | Yes | An event ticker such as KXGOLDD-26DEC2317, or the event's kalshi.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_prices",
  "platform": "kalshi",
  "results": {
    "event_ticker": "KXBTCMAXY-26DEC31",
    "platform": "kalshi",
    "point_count": 295,
    "points": [
      {
        "price": 67204.91,
        "time_at": "2026-03-08T05:00:00+00:00"
      }
    ],
    "type": "crypto"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier for the query action performed. |
| `platform` | Name of the target platform. |
| `results.event_ticker` | Ticker identifier for the queried event. |
| `results.point_count` | Total number of price points returned in the response. |
| `results.points[]` | List of underlying price records ordered from oldest to newest. |
| `results.points[].price` | Tracked asset price value recorded at the specified time. |
| `results.points[].time_at` | ISO 8601 UTC timestamp indicating when the price was recorded. |
| `results.type` | Classification category of the tracked asset, such as crypto. |

### Notes

- Accepts either a standard event ticker or a full kalshi.com URL.
- Returns a maximum of 300 price points arranged in chronological order.
- Time intervals between returned points vary and can range from seconds to days.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/live-prices.json`](../../../catalog/models/kalshi/live-prices.json) · Store page: https://www.sandbase.ai/model/kalshi/live-prices
