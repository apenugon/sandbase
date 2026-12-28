# CoinGecko Coin Price by Token Addresses API: pricing, parameters and code examples

`coingecko/simple-token-price` · data API · CoinGecko · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coingecko.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coingecko%2Fsimple-token-price#inspect)

**Price:** $0.008 per call · **Modes:** sync

Get one or more token prices using their token contract addresses

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fsimple-token-price#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fsimple-token-price#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coingecko/simple-token-price", "id": "ethereum", "contract_addresses": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "vs_currencies": "usd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coingecko/simple-token-price', {'id': 'ethereum', 'contract_addresses': '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48', 'vs_currencies': 'usd'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coingecko/simple-token-price", {
  "id": "ethereum",
  "contract_addresses": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
  "vs_currencies": "usd"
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
	result, err := c.Run(ctx, "coingecko/simple-token-price", sandbase.Params{
		"id": "ethereum",
		"contract_addresses": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
		"vs_currencies": "usd",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coingecko/simple-token-price` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Asset platform's ID. *refers to [`/asset_platforms`](/reference/asset-platforms-list) default `"ethereum"` |
| `precision` | string |  | Decimal places for currency price value one of: `full`, `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10` … |
| `vs_currencies` | string | yes | Target currency of coins, comma-separated if querying more than 1 currency. *refers to [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies) default `"usd"` |
| `include_24hr_vol` | boolean |  | Include 24-hour trading volume. Default: false  |
| `contract_addresses` | string | yes | Token contract addresses, comma-separated if querying more than 1 token default `"0x2260fac5e5542a773aa44fbcfedf7c193bc2c599"` |
| `include_market_cap` | boolean |  | Include market capitalization. Default: false  |
| `include_24hr_change` | boolean |  | Include 24-hour change percentage. Default: false  |
| `include_last_updated_at` | boolean |  | Include last updated price time as a UNIX timestamp. Default: false  |

## Details

Get one or more token prices using their token contract addresses

The response is the official CoinGecko API response, unchanged.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coingecko/simple-token-price" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ethereum", "contract_addresses": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "vs_currencies": "usd"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Asset platform's ID. *refers to [`/asset_platforms`](/reference/asset-platforms-list) |
| `contract_addresses` | string | Yes | Token contract addresses, comma-separated if querying more than 1 token |
| `include_24hr_change` | boolean | No | Include 24-hour change percentage. Default: false |
| `include_24hr_vol` | boolean | No | Include 24-hour trading volume. Default: false |
| `include_last_updated_at` | boolean | No | Include last updated price time as a UNIX timestamp. Default: false |
| `include_market_cap` | boolean | No | Include market capitalization. Default: false |
| `precision` | string | No | Decimal places for currency price value |
| `vs_currencies` | string | Yes | Target currency of coins, comma-separated if querying more than 1 currency. *refers to [`/simple/supported_vs_currencies`](/reference/simple-supported-currencie |

### Pricing

Flat price per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coingecko/simple-token-price.json`](../../../catalog/models/coingecko/simple-token-price.json) · Store page: https://www.sandbase.ai/model/coingecko/simple-token-price
