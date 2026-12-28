# Crypto Market Token Prices API: pricing, parameters and code examples

`crypto-market/token-price` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-price#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get current cryptocurrency token prices in USD using contract addresses or CoinGecko identifiers. The endpoint accepts up to 20 comma-separated token identifiers per request.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-price#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-price#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-price", "token_param": "coingecko:bitcoin,ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-price', {'token_param': 'coingecko:bitcoin,ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-price", {
  "token_param": "coingecko:bitcoin,ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7"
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
	result, err := c.Run(ctx, "crypto-market/token-price", sandbase.Params{
		"token_param": "coingecko:bitcoin,ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-price` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `token_param` | string | yes | Tokens as chain:contract-address (such as ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7) or coingecko:id (such as coingecko:bitcoin). token_price takes up to 20, comma-separated; token_chart takes exactly one.…  |

## Details

This endpoint returns current USD market prices, ticker symbols, and measurement metadata for specified cryptocurrencies. Requests require token identifiers formatted as blockchain contract pairs or CoinGecko IDs. Users can optionally restrict the number of returned records using a limit parameter.

### Use cases

- Display current token valuations inside a multi-chain portfolio tracker.
- Calculate total value locked across decentralized finance lending protocols.
- Monitor real-time exchange rates between stablecoins and native assets.
- Feed current asset prices into automated financial reporting dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-price" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"token_param": "coingecko:bitcoin,ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `token_param` | string | Yes | Tokens as chain:contract-address (such as ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7) or coingecko:id (such as coingecko:bitcoin). token_price takes up to 20, comma-separated; token_chart takes exactly one. Other formats are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_price",
  "count": 2,
  "platform": "crypto_market",
  "results": [
    {
      "confidence": 0.999,
      "platform": "crypto_market",
      "price_at": "2026-12-27T18:12:59+00:00",
      "price_usd": 50157.692908,
      "symbol": "BTC",
      "token": "coingecko:bitcoin"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the API operation executed. |
| `count` | Total number of token records returned. |
| `results[]` | List of price records for the requested tokens. |
| `results[].token` | Identifier used to query the token, including chain or platform prefix. |
| `results[].symbol` | Trading ticker symbol of the token. |
| `results[].price_usd` | Current price of the token denominated in USD. |
| `results[].price_at` | Timestamp of the price quotation, which may be absent. |
| `results[].confidence` | Reliability score of the price data point, which may be absent. |
| `results[].decimals` | Contract decimal places for the token, which may be absent. |

### Notes

- Format tokens as chain:contract-address (such as ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7) or coingecko:id (such as coingecko:bitcoin), separated by commas up to 20 total entries.
- The limit parameter accepts a positive integer of 1 or greater to cap the number of returned records.
- Attributes including price_at, decimals, and confidence may be omitted from certain token responses.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-price.json`](../../../catalog/models/crypto-market/token-price.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-price
