# Kalshi Incentive Programs API: pricing, parameters and code examples

`kalshi/incentive-programs` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fincentive-programs#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List liquidity and volume reward programs on Kalshi filtered by program status and result limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fincentive-programs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fincentive-programs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/incentive-programs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/incentive-programs', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/incentive-programs", {});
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
	result, err := c.Run(ctx, "kalshi/incentive-programs", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/incentive-programs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `status` | string |  | Which programs: active (default), upcoming, closed, paid_out or all.  |

## Details

This endpoint returns Kalshi reward programs alongside their allocated reward amounts, series tickers, and statuses. Callers can filter programs by lifecycle state and restrict the number of returned entries.

### Use cases

- Identify active liquidity reward programs across Kalshi event series.
- Track historical reward allocations across different market series.
- Find upcoming volume incentive periods before market activity begins.
- Export incentive data to evaluate market maker participation opportunities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/incentive-programs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `status` | string | No | Which programs: active (default), upcoming, closed, paid_out or all. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "incentive_programs",
  "count": 100,
  "platform": "kalshi",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:41+00:00",
      "id": "fffee653-4082-486b-a18f-5e3ae878f9bf",
      "incentive_type": "liquidity",
      "platform": "kalshi",
      "rank": 1,
      "reward_usd": 90,
      "series_ticker": "KXANTHVREQ",
      "status": "active"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of incentive programs returned in the response. |
| `results[].id` | The unique identifier for the incentive program. |
| `results[].incentive_type` | The category of the reward program, such as liquidity. |
| `results[].rank` | The rank or priority position assigned to the program. |
| `results[].reward_usd` | The total reward amount allocated for the period in US dollars. |
| `results[].series_ticker` | The ticker symbol of the event series associated with the program. |
| `results[].status` | The current lifecycle state of the reward program. |
| `results[].collected_at` | The ISO timestamp indicating when the program record was recorded. |

### Notes

- The status parameter defaults to active when omitted.
- Setting limit caps the response length to the specified number of records.
- A single call returns up to 100 program records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/incentive-programs.json`](../../../catalog/models/kalshi/incentive-programs.json) · Store page: https://www.sandbase.ai/model/kalshi/incentive-programs
