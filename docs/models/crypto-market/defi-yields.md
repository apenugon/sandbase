# Crypto Market DeFi Yield Pools API: pricing, parameters and code examples

`crypto-market/defi-yields` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdefi-yields#inspect)

**Price:** $0.010854 per run in this example (actual price may vary) · **Modes:** sync

List DeFi yield pools sorted by total value locked or APY, with options to filter by chain, project, or stablecoin assets.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010854 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010854)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-yields#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-yields#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/defi-yields"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/defi-yields', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/defi-yields", {});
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
	result, err := c.Run(ctx, "crypto-market/defi-yields", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/defi-yields` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: tvl (default, value locked) or apy.  |
| `chain` | string |  | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains.  |
| `project` | string |  | Short name of the DeFi project, such as aave-v3 or lido.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |
| `stablecoin_only` | string |  | true for stablecoin pools only; the default is false.  |

## Details

This endpoint retrieves DeFi yield pool metrics including total value locked, base APY, reward APY, and impermanent loss risk. Queries accept optional filters for blockchain network, protocol name, and stablecoin-only assets. Results return in batches of 20 pools ordered by value locked or annual yield.

### Use cases

- Compare APY rates across liquidity and staking pools on different blockchains.
- Filter for high-yield stablecoin pools with zero impermanent loss risk.
- Track total value locked distribution across major DeFi protocols.
- Monitor short-term and weekly APY changes for specific pool tokens.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/defi-yields" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chain` | string | No | Name of the blockchain, such as Ethereum or Solana; leave it out for all chains. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `project` | string | No | Short name of the DeFi project, such as aave-v3 or lido. |
| `sort` | string | No | Order: tvl (default, value locked) or apy. |
| `stablecoin_only` | string | No | true for stablecoin pools only; the default is false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "defi_yields",
  "count": 20,
  "next_page_token": "pt1.kP3B_3Kfi-txQNMYUGkGyPZW4xqPUwXRVMtdUOkQ6NriPszpMcuvgTmTGn4MRWyW8zNla2Yb_z3QgqjrvR_3YhoaeSFvRTdHC03IMmkKqie3moMHfVtYuDntXV8WIyA0PqVqNOYqpN_D7nd4U2Rll1mxK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "apy_base_pct": 2.17934,
      "apy_change_1d_pct": -0.0917,
      "apy_change_7d_pct": -0.15607,
      "apy_pct": 2.17934,
      "chain": "Ethereum",
      "collected_at": "2026-12-27T18:13:34+00:00",
      "exposure": "single",
      "impermanent_loss_risk": "no",
      "is_stablecoin": false,
      "platform": "crypto_market",
      "pool_id": "747c1d2a-c668-4682-b9f9-296708a3dd90",
      "project": "lido",
      "rank": 1,
      "symbol": "STETH",
      "tvl_usd": 15356315341
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].pool_id` | Unique identifier assigned to the yield pool. |
| `results[].project` | Short name identifier of the DeFi protocol hosting the pool. |
| `results[].chain` | Blockchain network where the pool operates. |
| `results[].symbol` | Token symbol or asset ticker associated with the pool. |
| `results[].tvl_usd` | Total value locked in the pool measured in US dollars. |
| `results[].apy_pct` | Total annual percentage yield including base and reward rates. |
| `results[].apy_base_pct` | Base annual percentage yield earned without supplementary rewards. |
| `results[].impermanent_loss_risk` | Assessment indicating whether the pool exposes deposits to impermanent loss. |
| `next_page_token` | Token to supply as page_token in the subsequent call to fetch the next page. |

### Notes

- Supply next_page_token as the page_token query value alongside identical filters to fetch the next page.
- Each page yields 20 pool entries, with access capped at 600 total pools across all pages.
- Sorting defaults to total value locked (tvl) unless explicitly set to apy.
- Set stablecoin_only to true to exclude non-stablecoin pools from results.

### Pricing

$0.010854 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/defi-yields.json`](../../../catalog/models/crypto-market/defi-yields.json) · Store page: https://www.sandbase.ai/model/crypto-market/defi-yields
