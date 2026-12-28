# Kalshi Series Fee Changes API: pricing, parameters and code examples

`kalshi/fee-changes` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Ffee-changes#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List historical and scheduled fee adjustments across Kalshi market series, ordered from newest to oldest, with an optional result limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Ffee-changes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Ffee-changes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/fee-changes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/fee-changes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/fee-changes", {});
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
	result, err := c.Run(ctx, "kalshi/fee-changes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/fee-changes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Retrieve historical and planned fee modifications applied to Kalshi market series. Each entry includes the fee structure type, multiplier value, effective schedule time, and associated ticker symbol. You can optionally specify a limit to restrict the total records returned.

### Use cases

- Track upcoming fee modifications to adjust automated execution models before new rates take effect.
- Audit historical fee structures across specific market series to calculate trading overhead.
- Monitor changes in quadratic fee multipliers to identify shifts in series cost structures.
- Verify effective dates for scheduled fee adjustments on active series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/fee-changes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "fee_changes",
  "count": 125,
  "platform": "kalshi",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:42+00:00",
      "fee_multiplier": 1,
      "fee_type": "quadratic",
      "id": "d1331578-b4a2-46a1-95c8-c30a740fc9af",
      "platform": "kalshi",
      "rank": 1,
      "scheduled_at": "2026-12-14T01:19:20+00:00",
      "series_ticker": "KXMLBTOTAL"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of fee change records returned in the response. |
| `results[]` | List of fee change records ordered from newest to oldest. |
| `results[].id` | Unique identifier for the fee change event. |
| `results[].series_ticker` | Ticker symbol of the market series affected by the fee change. |
| `results[].fee_type` | Calculation structure applied to the fee, such as quadratic. |
| `results[].fee_multiplier` | Numeric factor applied to the base fee calculation. |
| `results[].scheduled_at` | ISO 8601 timestamp indicating when the fee change takes effect. |
| `results[].collected_at` | ISO 8601 timestamp showing when the record was recorded. |
| `results[].rank` | Sequence order of the fee change entry. |

### Notes

- The limit parameter accepts a positive integer of 1 or greater to restrict the number of results.
- Omitting the limit parameter outputs all matching records in one response.
- Records are sorted in descending order by the schedule timestamp.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/fee-changes.json`](../../../catalog/models/kalshi/fee-changes.json) · Store page: https://www.sandbase.ai/model/kalshi/fee-changes
