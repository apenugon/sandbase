# Crypto Market Whale Transfers API: pricing, parameters and code examples

`crypto-market/whale-transfers` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fwhale-transfers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent high-value cryptocurrency transactions across blockchains without requiring request parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fwhale-transfers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fwhale-transfers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/whale-transfers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/whale-transfers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/whale-transfers", {});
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
	result, err := c.Run(ctx, "crypto-market/whale-transfers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/whale-transfers` with the body above minus `model`.

## Details

This endpoint provides recent high-volume on-chain cryptocurrency movements across multiple networks. Each entry supplies token quantities, estimated valuations in US dollars, movement descriptions, and external transaction links. No query parameters or configuration options are needed.

### Use cases

- Monitor substantial movements of stablecoins between centralized exchanges and treasury reserves.
- Identify sudden high-value token shifts that indicate institutional liquidity changes.
- Display recent major transaction alerts on market surveillance dashboards.
- Inspect token burn events and exchange deposits across supported blockchain networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/whale-transfers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "whale_transfers",
  "count": 9,
  "platform": "crypto_market",
  "results": [
    {
      "amount_label": "432 #CBBTC",
      "amount_usd": 21739266,
      "chain": "ethereum",
      "collected_at": "2026-12-27T18:13:45+00:00",
      "description": "burned at unknown wallet",
      "occurred_at": "2026-12-25T11:43:10+00:00",
      "platform": "crypto_market",
      "rank": 1,
      "symbol": "CBBTC",
      "transaction_url": "https://whale-alert.io/transaction/ethereum/0xc62645acc8bd1092432a3d7bf93213d336bb98f2ab5dd8591134ff25244fe50d"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of transaction records returned in the response. |
| `results[].amount_label` | Human-readable token quantity and symbol. |
| `results[].amount_usd` | Estimated total value of the transaction in US dollars. |
| `results[].chain` | Blockchain network where the transaction was executed. |
| `results[].description` | Summary explaining the movement between participating wallets or contracts. |
| `results[].occurred_at` | Timestamp indicating when the transaction took place on the blockchain. |
| `results[].symbol` | Ticker symbol of the cryptocurrency asset. |
| `results[].transaction_url` | Direct link to the transaction record on a blockchain explorer. |

### Notes

- Requests require an empty JSON object as the payload.
- Timestamps are provided in ISO 8601 format with UTC offsets.
- Results return a fixed list of the most recent high-value transactions without pagination controls.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/whale-transfers.json`](../../../catalog/models/crypto-market/whale-transfers.json) · Store page: https://www.sandbase.ai/model/crypto-market/whale-transfers
