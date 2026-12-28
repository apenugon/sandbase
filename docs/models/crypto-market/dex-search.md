# Crypto Market DEX Trading Pair Search API: pricing, parameters and code examples

`crypto-market/dex-search` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdex-search#inspect)

**Price:** $0.007209 per run in this example (actual price may vary) · **Modes:** sync

Search decentralized exchange trading pairs across blockchains by token name, symbol, or contract address. Returns pricing, liquidity, volume, and trade counts for up to 20 matching pairs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdex-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdex-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/dex-search", "keyword": "PEPE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/dex-search', {'keyword': 'PEPE'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/dex-search", {
  "keyword": "PEPE"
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
	result, err := c.Run(ctx, "crypto-market/dex-search", sandbase.Params{
		"keyword": "PEPE",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/dex-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chain` | string |  | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains.  |
| `keyword` | string | yes | Token name, symbol or contract address, such as PEPE.  |

## Details

This endpoint returns decentralized exchange trading pairs matching a given keyword, with optional filtering by blockchain. Each result includes token contract details, decentralized exchange identifiers, liquidity, and 24-hour transaction metrics. Queries require a keyword such as a token name, ticker symbol, or contract address.

### Use cases

- Locate decentralized exchange pools for a specific token contract address across networks.
- Compare pool liquidity and 24-hour trading volume across different exchanges.
- Track real-time USD and native asset valuations for specific token pairs.
- Inspect 24-hour buy and sell trade counts to gauge pool activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/dex-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "PEPE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Token name, symbol or contract address, such as PEPE. |
| `chain` | string | No | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "dex_search",
  "count": 20,
  "platform": "crypto_market",
  "results": [
    {
      "base_address": "B5WTLaRwaUQpKk7ir1wniNB6m5o8GgMrimhKMYan2R6B",
      "base_name": "Pepe",
      "base_symbol": "Pepe",
      "buy_count_24h": 12,
      "chain_id": "solana",
      "change_1h_pct": 0.61,
      "change_24h_pct": 1.76,
      "collected_at": "2026-12-27T18:13:34+00:00",
      "dex_id": "raydium",
      "fdv_usd": 206649,
      "liquidity_usd": 110443.17,
      "market_cap_usd": 206756,
      "pair_address": "FCEnSxyJfRSKsz6tASUENCsfGwKgkH6YuRn1AMmyHhZn",
      "pair_created_at": "2024-05-25T17:38:29+00:00",
      "platform": "crypto_market",
      "price_native": 3.392e-06,
      "price_usd": 0.0002067,
      "quote_address": "So11111111111111111111111111111111111111112",
      "quote_symbol": "SOL",
      "rank": 1,
      "sell_count_24h": 4348,
      "url": "https://dexscreener.com/solana/fcensxyjfrsksz6tasuencsfgwkgkh6yurn1ammyhhzn",
      "volume_1h_usd": 1.05,
      "volume_24h_usd": 763.83
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of results returned in the response. |
| `results[].base_address` | The contract address of the base token in the trading pair. |
| `results[].chain_id` | The identifier of the blockchain network hosting the pair. |
| `results[].dex_id` | The identifier of the decentralized exchange protocol. |
| `results[].price_usd` | The current price of the base token denominated in US dollars. |
| `results[].liquidity_usd` | The total liquidity held in the trading pair pool in US dollars. |
| `results[].volume_24h_usd` | The total trading volume in US dollars over the trailing 24 hours. |
| `results[].buy_count_24h` | The number of buy trades executed over the trailing 24 hours. |
| `results[].sell_count_24h` | The number of sell trades executed over the trailing 24 hours. |

### Notes

- Each query returns up to 20 matching trading pairs.
- The chain parameter is optional; omitting it searches across all supported blockchains.
- The keyword parameter accepts token names, ticker symbols, or token contract addresses.

### Pricing

$0.007209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/dex-search.json`](../../../catalog/models/crypto-market/dex-search.json) · Store page: https://www.sandbase.ai/model/crypto-market/dex-search
