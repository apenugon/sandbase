# Crypto Market DeFi Protocol Rankings API: pricing, parameters and code examples

`crypto-market/defi-protocols` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdefi-protocols#inspect)

**Price:** $0.010854 per run in this example (actual price may vary) · **Modes:** sync

List DeFi protocols and centralized exchanges ranked by total value locked, with filters for blockchain, category, or keyword matches.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010854 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010854)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-protocols#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-protocols#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/defi-protocols"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/defi-protocols', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/defi-protocols", {});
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
	result, err := c.Run(ctx, "crypto-market/defi-protocols", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/defi-protocols` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chain` | string |  | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains.  |
| `keyword` | string |  | Part of the protocol's name, such as aave.  |
| `category` | string |  | Protocol category, such as Lending, Dexs or Bridge; leave it out for all.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns rankings of decentralized finance protocols and centralized exchanges by total value locked up to the top 500 entries. Results include percentage changes over one and seven days, total value locked in USD, and supported blockchains. Optional parameters filter protocols by category, chain, or keyword.

### Use cases

- Track changes in total value locked across major lending protocols.
- Filter decentralized exchanges operating on a specific blockchain network.
- Compare daily and weekly capital movement between centralized exchanges and liquid staking protocols.
- Search for specific protocols by keyword to check their current rank and supported chains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/defi-protocols" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Protocol category, such as Lending, Dexs or Bridge; leave it out for all. |
| `chain` | string | No | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains. |
| `keyword` | string | No | Part of the protocol's name, such as aave. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "defi_protocols",
  "count": 20,
  "next_page_token": "pt1.BXfvir7nvSc9gP0R6ljNmuvIlWWnjFdjZsjzIFHxn1sNSjuqyustuOwooneo7sGRWDW3Q0Tdh0StEvrt7hoes-TbbNrGei6EVndd1rjLIo1IL7JsoIzDNKQnFQhPSBxVsmsQpo5VnA7sl1q7ysj9sdFVs...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "category": "CEX",
      "chain": "Multi-Chain",
      "chain_count": 46,
      "chains": [
        "Ethereum"
      ],
      "change_1d_pct": 0.4229951024768468,
      "change_7d_pct": 2.8766784046454035,
      "collected_at": "2026-12-27T18:13:30+00:00",
      "name": "Binance CEX",
      "platform": "crypto_market",
      "protocol_id": "2269",
      "rank": 1,
      "slug": "binance-cex",
      "symbol": "BNB",
      "tvl_usd": 100379060277.15,
      "url": "https://www.binance.com"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Rank of the protocol based on total value locked. |
| `results[].name` | Display name of the protocol or exchange. |
| `results[].category` | Classification category, such as CEX, Lending, or Liquid Staking. |
| `results[].chains[]` | Name of a blockchain network supported by the protocol. |
| `results[].tvl_usd` | Total value locked in the protocol expressed in US dollars. |
| `results[].change_1d_pct` | Percentage change in total value locked over the past 24 hours. |
| `results[].change_7d_pct` | Percentage change in total value locked over the past seven days. |
| `next_page_token` | Token used to retrieve the next page of results. |

### Notes

- Each call returns up to 20 records, covering rankings up to the top 500.
- To retrieve the next page, provide next_page_token as page_token along with the original filter parameters.
- The final page omits next_page_token once all matching items are returned.

### Pricing

$0.010854 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/defi-protocols.json`](../../../catalog/models/crypto-market/defi-protocols.json) · Store page: https://www.sandbase.ai/model/crypto-market/defi-protocols
