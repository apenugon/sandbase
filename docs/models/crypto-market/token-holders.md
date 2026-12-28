# Crypto Market Token Holders and Concentration API: pricing, parameters and code examples

`crypto-market/token-holders` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-holders#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get token holder counts, top address holdings, and supply concentration percentages for a given cryptocurrency slug.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-holders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-holders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-holders", "slug": "chainlink"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-holders', {'slug': 'chainlink'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-holders", {
  "slug": "chainlink"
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
	result, err := c.Run(ctx, "crypto-market/token-holders", sandbase.Params{
		"slug": "chainlink",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-holders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `slug` | string | yes | Short name of the token in lower case with hyphens, such as bitcoin or near-protocol.  |

## Details

This endpoint returns ownership concentration metrics and individual wallet holdings for a specific token. It provides total holder counts, aggregate shares held by the top 10, 20, 50, and 100 addresses, and individual balances for top holders. The request requires a single token slug.

### Use cases

- Evaluate whale concentration risks before executing token trades.
- Track decentralization metrics across different crypto assets.
- Identify top wallet addresses holding substantial supply shares.
- Screen tokens for supply distribution anomalies during market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-holders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"slug": "chainlink"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `slug` | string | Yes | Short name of the token in lower case with hyphens, such as bitcoin or near-protocol. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_holders",
  "platform": "crypto_market",
  "results": {
    "collected_at": "2026-12-27T18:13:26+00:00",
    "holder_count": 935348,
    "holders": [
      {
        "address": "0xbc10f2e862ed4502144c7d632a3459f49dfcdb5e",
        "share_pct": 4.09
      }
    ],
    "name": "Chainlink",
    "platform": "crypto_market",
    "slug": "chainlink",
    "symbol": "LINK",
    "token_id": "1975",
    "top_100_pct": 60.01,
    "top_10_pct": 28.6,
    "top_20_pct": 40.22,
    "top_50_pct": 50.51
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.holder_count` | Total number of wallet addresses holding the token. |
| `results.holders[].address` | Wallet address of a top token holder. |
| `results.holders[].share_pct` | Percentage of total token supply owned by the individual wallet address. |
| `results.top_10_pct` | Combined percentage of token supply held by the top 10 addresses. |
| `results.top_20_pct` | Combined percentage of token supply held by the top 20 addresses. |
| `results.top_50_pct` | Combined percentage of token supply held by the top 50 addresses. |
| `results.top_100_pct` | Combined percentage of token supply held by the top 100 addresses. |
| `results.collected_at` | Timestamp in ISO 8601 format showing when the holder data was captured. |

### Notes

- The slug parameter must be formatted in lowercase with hyphens, such as chainlink or near-protocol.
- Tokens without public on-chain holder records return an empty result.
- The holders array contains up to the top 100 holding addresses.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-holders.json`](../../../catalog/models/crypto-market/token-holders.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-holders
