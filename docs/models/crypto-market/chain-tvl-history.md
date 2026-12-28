# Crypto Market Total Value Locked History API: pricing, parameters and code examples

`crypto-market/chain-tvl-history` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fchain-tvl-history#inspect)

**Price:** $0.015647 per run in this example (actual price may vary) · **Modes:** sync

Get daily historical total value locked metrics in USD for specific blockchains or across all chains combined. Provide an optional chain name and select a lookback duration between 1 and 90 days.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015647 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015647)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fchain-tvl-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fchain-tvl-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/chain-tvl-history"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/chain-tvl-history', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/chain-tvl-history", {});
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
	result, err := c.Run(ctx, "crypto-market/chain-tvl-history", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/chain-tvl-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | How many days to go back from today, 1 to 90; the default is 30.  |
| `chain` | string |  | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns day-by-day total value locked metrics in USD for individual blockchain networks or the broader decentralized finance market. Callers can supply a chain identifier and configure the lookback duration between 1 and 90 days. An optional limit parameter caps the total number of records returned.

### Use cases

- Track historical liquidity growth across decentralized finance ecosystems over time.
- Compare daily capital retention trends on specific networks like Ethereum or Solana.
- Plot total value locked trendlines on market analytics dashboards.
- Assess macro shifts in aggregate on-chain collateral across multi-week windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/chain-tvl-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chain` | string | No | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains. |
| `days` | integer | No | How many days to go back from today, 1 to 90; the default is 30. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "chain_tvl_history",
  "count": 30,
  "platform": "crypto_market",
  "results": [
    {
      "collected_at": "2026-12-27T18:13:31+00:00",
      "date": "2026-11-28",
      "platform": "crypto_market",
      "recorded_at": "2026-11-28T00:00:00+00:00",
      "tvl_usd": 67652000516
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The internal action name executed for this query. |
| `count` | The total number of day records included in the results list. |
| `platform` | The platform identifier associated with the request. |
| `results[]` | A list of daily valuation records ordered chronologically. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the data point was captured. |
| `results[].date` | The calendar date for the valuation entry in YYYY-MM-DD format. |
| `results[].platform` | The platform source associated with the specific daily entry. |
| `results[].recorded_at` | The ISO 8601 timestamp marking the start of the measured daily interval. |
| `results[].tvl_usd` | The total value locked measured in US dollars on that date. |

### Notes

- Omit the chain parameter to retrieve aggregated total value locked across all tracked chains.
- The days parameter accepts integer values from 1 to 90 and defaults to 30.
- Setting the limit parameter restricts the output array to the requested count without expanding the underlying date query.

### Pricing

$0.015647 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/chain-tvl-history.json`](../../../catalog/models/crypto-market/chain-tvl-history.json) · Store page: https://www.sandbase.ai/model/crypto-market/chain-tvl-history
