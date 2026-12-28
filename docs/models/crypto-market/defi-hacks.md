# Crypto Market Exploits and Hacks API: pricing, parameters and code examples

`crypto-market/defi-hacks` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdefi-hacks#inspect)

**Price:** $0.060063 per run in this example (actual price may vary) · **Modes:** sync

List crypto project security exploits and hacks ordered from newest to oldest. Filter records by blockchain network name or text keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.060063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.060063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-hacks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-hacks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/defi-hacks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/defi-hacks', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/defi-hacks", {});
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
	result, err := c.Run(ctx, "crypto-market/defi-hacks", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/defi-hacks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chain` | string |  | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains.  |
| `keyword` | string |  | Word to look for in the project name or the description, such as bridge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns security incidents, exploits, and hacks targeting crypto projects and protocols. Callers can inspect details such as financial losses, attack techniques, and affected blockchains. Results return 20 entries per page and support filtering by chain or keyword.

### Use cases

- Track recent vulnerabilities and exploits affecting specific blockchains such as Ethereum.
- Analyze common attack techniques across decentralized finance protocols and centralized exchanges.
- Calculate cumulative financial losses linked to cross-chain bridge exploits.
- Review historical incidents involving specific smart contract languages such as Vyper or Solidity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/defi-hacks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chain` | string | No | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains. |
| `keyword` | string | No | Word to look for in the project name or the description, such as bridge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "defi_hacks",
  "count": 20,
  "next_page_token": "pt1.3boA0mteX0RJajgvTO6FHLtfZgu30tdQZOo2mvCdLm7ho3Q3Mguc6ZhBLzSpw5rwkLv22PQX2-EiYsd_aXOlgg8LvQhXF8lzdhPLo0SjhuH39OfdKcypizlWR4wedLEX67wUCzoJsUzzgI8sOpNt6Z0N_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "amount_usd": 55000,
      "chains": [
        "Ethereum"
      ],
      "collected_at": "2026-12-27T18:13:33+00:00",
      "contract_language": "Vyper",
      "date": "2026-12-26",
      "description": "A vulnerability affecting legacy Curve Finance cryptopools using pre-2023 code allowed an attacker to drain approximately $55,000 from the FPI/FRAX pool befo...",
      "is_bridge_hack": false,
      "name": "Curve DEX",
      "occurred_at": "2026-12-26T00:00:00+00:00",
      "platform": "crypto_market",
      "rank": 1,
      "target_type": "DeFi Protocol"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Name of the targeted crypto project or organization. |
| `results[].amount_usd` | Estimated total value lost in US dollars during the exploit. |
| `results[].chains[]` | Blockchain networks affected by the incident. |
| `results[].technique` | Method or vulnerability exploited during the incident. |
| `results[].description` | Detailed summary explaining how the exploit occurred. |
| `results[].target_type` | Category of the targeted entity, such as DeFi Protocol or CEX. |
| `results[].is_bridge_hack` | Flag indicating whether the exploit targeted a cross-chain bridge. |
| `next_page_token` | Token used to fetch the subsequent page of records. |

### Notes

- Results return up to 20 items per page sorted from newest to oldest.
- To access subsequent pages, provide the next_page_token value as the page_token input using the same filter parameters.
- Leaving the chain and keyword parameters empty returns incidents across all networks and categories.

### Pricing

$0.060063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/defi-hacks.json`](../../../catalog/models/crypto-market/defi-hacks.json) · Store page: https://www.sandbase.ai/model/crypto-market/defi-hacks
