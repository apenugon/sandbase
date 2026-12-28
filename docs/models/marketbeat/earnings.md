# MarketBeat Earnings API: pricing, parameters and code examples

`marketbeat/earnings` · data API · MarketBeat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/marketbeat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=marketbeat%2Fearnings#inspect)

**Price:** $0.01 per call · **Modes:** async

Get earnings estimates and historical earnings data including EPS estimates (low, high, average), number of analyst estimates, revenue estimates, and company revenue guidance. Covers both quarterly and fiscal year.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=marketbeat%2Fearnings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=marketbeat%2Fearnings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "marketbeat/earnings", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('marketbeat/earnings', {'ticker': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("marketbeat/earnings", {
  "ticker": "AAPL"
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
	result, err := c.Run(ctx, "marketbeat/earnings", sandbase.Params{
		"ticker": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/marketbeat/earnings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ticker` | string | yes | Stock ticker symbol (e.g. 'AAPL').  |
| `exchange` | string |  | Stock exchange (e.g. 'NYSE', '').  |

## Details

Returns analyst earnings estimates per fiscal quarter for a stock, including low, high and average EPS, the number of estimates, and company revenue guidance. It needs a stock `ticker` such as `AAPL`, with an optional `exchange`.

### Use cases

- Compare the low and high EPS estimates for the next quarter to see how far analysts disagree.
- Track the revenue guidance range a company gave for upcoming quarters.
- Build an earnings calendar view that lists each upcoming quarter with its consensus EPS.
- Check how many analysts cover a stock before relying on its average estimate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/marketbeat/earnings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | Stock ticker symbol (e.g. 'AAPL'). |
| `exchange` | string | No | Stock exchange (e.g. 'NYSE', ''). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "history": [
      {
        "Average Estimate": "$2.53",
        "Company Revenue Guidance": "",
        "High Estimate": "$2.64",
        "Low Estimate": "$2.28",
        "Number of Estimates": "4",
        "Quarter": "Q1 2026",
        "Revenue Estimate at Guidance": ""
      }
    ]
  },
  "status": "success"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.history[]` | One object per fiscal quarter. Each object holds the keys `Average Estimate`, `High Estimate` and `Low Estimate` (EPS as dollar strings such as `$2.53`), and `Number of Estimates` (the count of analyst estimates). |
| `data.history[].Quarter` | The fiscal quarter the estimates apply to, for example `Q1 2026`. |
| `data` | Wraps the `history` list of quarterly estimate objects. Each object also holds `Company Revenue Guidance` (a range such as `$107.8 B - $110.6 B`) and `Revenue Estimate at Guidance` (such as `$105.1 B`). Both are empty strings when no guidance exists. |
| `status` | Shows `success` when the call worked. |

### Notes

- Every value inside `data.history[]` is a string, including numbers and dollar amounts. Parse them before doing math.
- Empty strings in the revenue guidance keys mean no value was returned for that quarter.
- Use [MarketBeat Search Stocks](/apis/marketbeat/search-stocks) to find a ticker, and [MarketBeat Analyst Ratings](/apis/marketbeat/analyst-ratings) for rating changes on the same stock.

### Pricing

$0.01 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/marketbeat/earnings.json`](../../../catalog/models/marketbeat/earnings.json) · Store page: https://www.sandbase.ai/model/marketbeat/earnings
