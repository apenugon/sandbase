# Crypto Market Blockchain TVL Rankings API: pricing, parameters and code examples

`crypto-market/defi-chains` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdefi-chains#inspect)

**Price:** $0.010854 per run in this example (actual price may vary) · **Modes:** sync

List blockchains ranked by total value locked in decentralized finance, including network identifiers and token symbols. Filter networks by name keyword or adjust the sorting order.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010854 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010854)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-chains#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-chains#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/defi-chains"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/defi-chains', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/defi-chains", {});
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
	result, err := c.Run(ctx, "crypto-market/defi-chains", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/defi-chains` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: tvl (default, value locked) or name.  |
| `keyword` | string |  | Part of the chain's name, such as arbitrum.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns blockchains ranked by total value locked in DeFi along with chain identifiers, native tokens, and platform IDs. You can search for specific networks using a name keyword or sort results by TVL or name. Responses provide 20 records per page and include cursor tokens for navigation.

### Use cases

- Track capital concentration across major decentralized finance ecosystems.
- Look up chain IDs and native token symbols for blockchain network integrations.
- Monitor the relative market rank and total value locked of specific networks.
- Retrieve cross-platform mapping identifiers for CoinGecko and CoinMarketCap.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/defi-chains" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of the chain's name, such as arbitrum. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: tvl (default, value locked) or name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "defi_chains",
  "count": 20,
  "next_page_token": "pt1.Sdehx0DPdyUzLi6--Ns5mMpoCUu7J90AQQhoI4VVBZhscju5Z43ddbK4D_cORKI3fznWI2u1aRBMQOyQEgF6r5e6hY2mM0Bp7NN5Xy-sxAHhgMpSN1AnjJmeHjWnSpqiskHcuBwTpZvPH7ckXO27LqmtH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "chain_id": "1",
      "coingecko_id": "ethereum",
      "coinmarketcap_id": "1027",
      "collected_at": "2026-12-27T18:13:31+00:00",
      "name": "Ethereum",
      "platform": "crypto_market",
      "rank": 1,
      "token_symbol": "ETH",
      "tvl_usd": 33918201765.67128
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the blockchain network based on the selected sort order. |
| `results[].name` | Common name of the blockchain network. |
| `results[].tvl_usd` | Total value locked in DeFi protocols on the chain, measured in USD. |
| `results[].chain_id` | Numerical network identifier for the blockchain. |
| `results[].token_symbol` | Ticker symbol of the blockchain network's native token. |
| `results[].coingecko_id` | Asset identifier used for the network on CoinGecko. |
| `results[].coinmarketcap_id` | Asset identifier used for the network on CoinMarketCap. |
| `results[].collected_at` | Timestamp indicating when the metric was recorded. |
| `count` | Number of blockchain records returned in the current response. |
| `next_page_token` | Pagination token to provide in the subsequent request to fetch the next page. |

### Notes

- Leave out page_token on the initial request, then pass back next_page_token from the previous response to advance.
- The sort parameter accepts tvl as the default ordering or name for alphabetical ordering.
- Each page delivers up to 20 blockchain records, and the final page omits next_page_token.

### Pricing

$0.010854 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/defi-chains.json`](../../../catalog/models/crypto-market/defi-chains.json) · Store page: https://www.sandbase.ai/model/crypto-market/defi-chains
