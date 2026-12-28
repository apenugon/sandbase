# Crypto Market Active Option Contracts API: pricing, parameters and code examples

`crypto-market/options-summary` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Foptions-summary#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List the top 100 active cryptocurrency option contracts ranked by open interest, trading volume, or implied volatility for a specified settlement currency.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Foptions-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Foptions-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/options-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/options-summary', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/options-summary", {});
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
	result, err := c.Run(ctx, "crypto-market/options-summary", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/options-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: open_interest (default), volume_usd or mark_iv (implied volatility).  |
| `currency` | string |  | Coin the options are settled in: btc (default), eth or usdc.  |

## Details

Retrieve market data for the 100 most active crypto options contracts across supported settlement currencies. Sort results by open interest, 24-hour USD volume, or mark implied volatility to evaluate active derivatives positions. Each contract record provides strike prices, expiration codes, bid and ask quotes, and underlying index levels.

### Use cases

- Track open interest distribution across strikes to identify key market concentration levels.
- Scan implied volatility values across expirations to evaluate option pricing anomalies.
- Monitor 24-hour trading volumes to detect liquidity shifts across contracts.
- Assess put-and-call open interest balances to gauge directional market sentiment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/options-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Coin the options are settled in: btc (default), eth or usdc. |
| `sort` | string | No | Order: open_interest (default), volume_usd or mark_iv (implied volatility). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "options_summary",
  "count": 100,
  "platform": "crypto_market",
  "results": [
    {
      "ask_price": 0.0845,
      "bid_price": 0.0825,
      "collected_at": "2026-12-27T18:13:43+00:00",
      "currency": "BTC",
      "expiry_code": "24SEP27",
      "instrument_name": "BTC-24SEP27-70000-C",
      "last_price": 0.08,
      "mark_iv": 54.3,
      "mark_price": 0.08325249,
      "open_interest": 7335.1,
      "option_type": "call",
      "platform": "crypto_market",
      "rank": 1,
      "strike_price": 70000,
      "underlying_index": "BTC-24SEP27",
      "underlying_price": 51652.71,
      "updated_at": "2026-12-27T18:13:41+00:00",
      "volume_24h": 0,
      "volume_usd": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of option contracts returned in the response. |
| `results[].instrument_name` | Standard contract identifier detailing the underlying asset, expiration date, strike price, and contract type. |
| `results[].option_type` | Contract category indicating whether the instrument is a call or a put. |
| `results[].strike_price` | Execution price of the option contract in USD. |
| `results[].mark_price` | Calculated mark price of the contract denominated in the settlement currency. |
| `results[].mark_iv` | Annualized implied volatility derived from the mark price, expressed as a percentage. |
| `results[].open_interest` | Total quantity of outstanding open contracts. |
| `results[].volume_usd` | Aggregated 24-hour trading turnover valued in USD. |
| `results[].underlying_price` | Current index price of the underlying cryptocurrency. |

### Notes

- The response returns a fixed maximum of 100 records.
- The currency parameter defaults to btc, with eth and usdc available as alternative options.
- Sorting defaults to open_interest, with volume_usd and mark_iv supported as alternative sorting fields.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/options-summary.json`](../../../catalog/models/crypto-market/options-summary.json) · Store page: https://www.sandbase.ai/model/crypto-market/options-summary
