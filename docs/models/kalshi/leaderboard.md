# Kalshi Trader Leaderboard API: pricing, parameters and code examples

`kalshi/leaderboard` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fleaderboard#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get rankings for top Kalshi traders sorted by projected profit and loss, trading volume, or count of markets traded.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=100 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fleaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fleaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/leaderboard", {});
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
	result, err := c.Run(ctx, "kalshi/leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `metric` | string |  | What to rank by: projected_pnl (default), volume or num_markets_traded.  |

## Details

This endpoint returns a ranked list of top traders on Kalshi according to a specified performance metric. Callers can select rankings by projected profit and loss, trading volume, or total markets traded, and adjust the result count up to 100 rows. Each record provides the trader's position, metric score, and username if not hidden.

### Use cases

- Identify high-volume traders active on the platform.
- Track the most profitable accounts ranked by projected profit and loss.
- Evaluate user participation by reviewing accounts with the highest count of traded markets.
- Benchmark trader standings across different ranking categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | What to rank by: projected_pnl (default), volume or num_markets_traded. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "leaderboard",
  "count": 100,
  "platform": "kalshi",
  "results": [
    {
      "is_anonymous": false,
      "metric": "projected_pnl",
      "platform": "kalshi",
      "rank": 1,
      "username": "OneBox",
      "value": 7939473.5
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of ranking entries returned in the response. |
| `platform` | The exchange platform name associated with the leaderboard. |
| `results[].rank` | The leaderboard standing position of the trader. |
| `results[].username` | The display handle of the trader, which is absent or blank when hidden by the user. |
| `results[].is_anonymous` | True if the trader hides their account name, otherwise false. |
| `results[].metric` | The evaluation criteria used to order the leaderboard. |
| `results[].value` | The numeric score achieved by the trader for the requested metric. |

### Notes

- The metric parameter accepts projected_pnl, volume, or num_markets_traded, defaulting to projected_pnl.
- The limit parameter accepts an integer between 1 and 100, with a default of 100 rows.
- Traders who hide their identity have is_anonymous set to true.

### Pricing

$0.045 per block of 100 rows: the default 100 rows cost $0.045, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/leaderboard.json`](../../../catalog/models/kalshi/leaderboard.json) · Store page: https://www.sandbase.ai/model/kalshi/leaderboard
