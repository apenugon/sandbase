# Crypto Market Trending DEX Pools API: pricing, parameters and code examples

`crypto-market/dex-trending` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdex-trending#inspect)

**Price:** $0.007791 per run in this example (actual price may vary) · **Modes:** sync

List trending pools, boosted tokens, or new token profiles across decentralized exchanges. Filter by a specific blockchain network or retrieve data across all supported chains.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdex-trending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdex-trending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/dex-trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/dex-trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/dex-trending", {});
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
	result, err := c.Run(ctx, "crypto-market/dex-trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/dex-trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chain` | string |  | Only one chain, such as solana, ethereum, base or bsc; all chains when left out.  |
| `list_type` | string |  | Which list: pools (default, trending pools), boosts (tokens with paid promotion) or profiles (tokens that just published a profile).  |

## Details

This endpoint returns ranking metrics for active decentralized exchange pools, boosted tokens, and recent token profiles up to 30 items per request. Users specify a list category and can optionally filter by a single blockchain network. Omitting the chain parameter returns activity across all supported networks.

### Use cases

- Track top-ranking liquidity pools on networks like Solana, Ethereum, or Base by 24-hour trading volume.
- Identify recently added token profiles across decentralized exchanges.
- Monitor price changes and trade counts for heavily boosted tokens.
- Screen decentralized markets for sudden spikes in buy and sell activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/dex-trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chain` | string | No | Only one chain, such as solana, ethereum, base or bsc; all chains when left out. |
| `list_type` | string | No | Which list: pools (default, trending pools), boosts (tokens with paid promotion) or profiles (tokens that just published a profile). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "dex_trending",
  "count": 22,
  "platform": "crypto_market",
  "results": [
    {
      "address": "7HYeEa8BZoKKjSrUXFVMRcLTStfoVPEJHZBByqAJu1tg",
      "boost_amount": 100,
      "buy_count_24h": 60483,
      "chain_id": "solana",
      "change_24h_pct": -97.64,
      "collected_at": "2026-12-27T18:13:36+00:00",
      "description": "bro i've been pointing at this for 3 hours and my arm is numb. just buy 1 sol worth 👆 $1SOL",
      "fdv_usd": 1609,
      "liquidity_usd": 1722.19,
      "name": "1SOL / SOL",
      "platform": "crypto_market",
      "pool_created_at": "2026-12-26T22:29:38+00:00",
      "pool_id": "solana_7HYeEa8BZoKKjSrUXFVMRcLTStfoVPEJHZBByqAJu1tg",
      "price_usd": 1.609e-06,
      "rank": 1,
      "sell_count_24h": 36848,
      "url": "https://dexscreener.com/solana/7hyeea8bzokkjsruxfvmrcltstfovpejhzbbyqaju1tg",
      "volume_24h_usd": 1470478.51
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of items returned in the response. |
| `results[].rank` | The current ranking position of the pool or token within the selected list. |
| `results[].name` | The name of the trading pair or token. |
| `results[].chain_id` | The blockchain network identifier where the pool operates. |
| `results[].price_usd` | The current unit price denominated in US dollars. |
| `results[].volume_24h_usd` | The total trading volume in US dollars over the trailing 24 hours. |
| `results[].liquidity_usd` | The total value of pooled assets denominated in US dollars. |
| `results[].buy_count_24h` | The total count of buy transactions recorded in the last 24 hours. |
| `results[].sell_count_24h` | The total count of sell transactions recorded in the last 24 hours. |

### Notes

- The list_type parameter accepts pools, boosts, or profiles, defaulting to pools when omitted.
- Supply a single chain name such as solana, ethereum, base, or bsc to restrict results, or leave it blank for all chains.
- Each call returns a maximum of 30 results sorted by rank.

### Pricing

$0.007791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/dex-trending.json`](../../../catalog/models/crypto-market/dex-trending.json) · Store page: https://www.sandbase.ai/model/crypto-market/dex-trending
