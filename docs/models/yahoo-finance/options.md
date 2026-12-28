# Yahoo Finance Options Chains API: pricing, parameters and code examples

`yahoo-finance/options` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Foptions#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Fetch options chain data, including call and put contracts, strike prices, and expiration dates, for a specified stock ticker.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Foptions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Foptions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/options", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/options', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/options", {
  "keyword": "AAPL"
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
	result, err := c.Run(ctx, "yahoo-finance/options", sandbase.Params{
		"keyword": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yahoo-finance/options` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions…  |

## Details

This endpoint returns current options contracts for a given ticker symbol. It provides market quotes, implied volatility, strike prices, and open interest for both calls and puts across available expirations. Requests require a single stock ticker symbol.

### Use cases

- Evaluate implied volatility and contract prices for specific strike targets.
- Identify open interest and trading volume distributions across call and put contracts.
- Monitor in-the-money status and bid-ask spreads for risk management models.
- Retrieve available expiration dates to plan options trading strategies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/options" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions process one ticker per request to retrieve historical market data, financial statements, news items, analyst coverage, or options chains. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "options",
  "platform": "yahoo_finance",
  "results": {
    "calls": [
      {
        "ask": 81.9,
        "bid": 78.8,
        "contract_symbol": "AAPL261228C00265000",
        "expiration": "2026-12-28T00:00:00+00:00",
        "implied_volatility": 2.269535576171875,
        "in_the_money": true,
        "last_price": 80.01,
        "open_interest": 0,
        "strike": 265,
        "volume": 22
      }
    ],
    "expiration_dates": [
      "2026-12-28T00:00:00+00:00"
    ],
    "platform": "yahoo_finance",
    "puts": [
      {
        "ask": 0.01,
        "bid": 0,
        "contract_symbol": "AAPL261228P00265000",
        "expiration": "2026-12-28T00:00:00+00:00",
        "implied_volatility": 1.125004375,
        "in_the_money": false,
        "last_price": 0.1,
        "open_interest": 6,
        "strike": 265,
        "volume": 3
      }
    ],
    "strikes": [
      265
    ],
    "symbol": "AAPL"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | The equity ticker symbol associated with the options chain. |
| `results.expiration_dates[]` | List of available contract expiration timestamps formatted as ISO 8601 strings. |
| `results.strikes[]` | List of available strike prices across the options chain. |
| `results.calls[].contract_symbol` | Unique identifier code for the call option contract. |
| `results.calls[].strike` | Strike price of the call option contract. |
| `results.calls[].last_price` | The most recent trading price recorded for the call contract. |
| `results.calls[].implied_volatility` | Calculated implied volatility for the call option contract. |
| `results.calls[].in_the_money` | Boolean indicator showing whether the call option is currently in the money. |
| `results.puts[].contract_symbol` | Unique identifier code for the put option contract. |
| `results.puts[].open_interest` | Total number of outstanding put contracts that remain open. |

### Notes

- Input requires an exact ticker symbol string, including any required exchange suffixes.
- Full-text company name searches are not supported.
- Trading volume fields may be omitted for contracts with no recorded activity.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/options.json`](../../../catalog/models/yahoo-finance/options.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/options
