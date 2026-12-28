# Kalshi Recurring Trading Incentives API: pricing, parameters and code examples

`kalshi/incentive-schedules` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fincentive-schedules#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List active recurring trading reward schedules on Kalshi, including eligible market series, reward amounts, and evaluation window durations.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fincentive-schedules#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fincentive-schedules#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/incentive-schedules"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/incentive-schedules', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/incentive-schedules", {});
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
	result, err := c.Run(ctx, "kalshi/incentive-schedules", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/incentive-schedules` with the body above minus `model`.

## Details

This endpoint returns current recurring liquidity and trading incentive schedules across Kalshi prediction markets. It provides details on eligible event and series tickers, reward values in USD, schedule rankings, and duration windows. No input parameters are required to run the query.

### Use cases

- Identify prediction markets with active liquidity incentives for automated trading systems.
- Track reward amounts and qualifying window lengths across different Kalshi market series.
- Compare scheduled incentives to determine priority markets for liquidity provision.
- Monitor upcoming program end dates to anticipate changes in market activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/incentive-schedules" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "incentive_schedules",
  "count": 200,
  "platform": "kalshi",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:40+00:00",
      "end_at": "2027-01-01T05:00:00+00:00",
      "event_ticker": "CONTROLH-2028",
      "event_title": "2028 U.S. House winner?",
      "incentive_type": "liquidity",
      "platform": "kalshi",
      "rank": 1,
      "reward_usd": 100,
      "series_ticker": "CONTROLH",
      "window_days": 7
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of incentive schedule records returned. |
| `results[].series_ticker` | Ticker symbol of the market series tied to the incentive. |
| `results[].event_ticker` | Ticker symbol of the specific event qualifying for the incentive. |
| `results[].event_title` | Headline title of the qualifying market event. |
| `results[].incentive_type` | Category of the trading incentive program, such as liquidity. |
| `results[].reward_usd` | Value of the reward allocated for the evaluation window in US dollars. |
| `results[].window_days` | Length of each evaluation window measured in days. |
| `results[].rank` | Relative priority or display rank of the incentive schedule. |
| `results[].end_at` | Timestamp marking when the incentive schedule terminates. |

### Notes

- Requests require an empty JSON body and accept no parameters.
- Responses contain up to 200 incentive records per call.
- Event fields such as event_ticker and event_title are absent when the schedule applies to an entire series.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/incentive-schedules.json`](../../../catalog/models/kalshi/incentive-schedules.json) · Store page: https://www.sandbase.ai/model/kalshi/incentive-schedules
