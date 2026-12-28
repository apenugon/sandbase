# Crypto Market Token Security Check API: pricing, parameters and code examples

`crypto-market/token-security` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-security#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up token contract security metrics, trading taxes, contract permissions, and top holder allocations by contract address and network.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-security#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-security#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-security", "contract_address": "0xdAC17F958D2ee523a2206206994597C13D831ec7"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-security', {'contract_address': '0xdAC17F958D2ee523a2206206994597C13D831ec7'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-security", {
  "contract_address": "0xdAC17F958D2ee523a2206206994597C13D831ec7"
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
	result, err := c.Run(ctx, "crypto-market/token-security", sandbase.Params{
		"contract_address": "0xdAC17F958D2ee523a2206206994597C13D831ec7",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-security` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chain` | string |  | Chain the contract is on: ethereum (default), bsc, base, arbitrum or polygon.  |
| `contract_address` | string | yes | Contract address of the token: 0x and 40 hex digits.  |

## Details

This endpoint returns security attributes, tax rates, operational permissions, and ownership concentration for a specified token contract. It requires a token contract address and accepts an optional chain name covering Ethereum, BNB Smart Chain, Base, Arbitrum, or Polygon.

### Use cases

- Screen tokens for honeypot traps and trading restrictions prior to executing trades.
- Audit buy and sell tax percentages across decentralized trading pairs.
- Inspect token supply concentration among top holder wallets and smart contracts.
- Verify contract administrative privileges such as minting, pausing transfers, and address blacklisting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-security" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contract_address": "0xdAC17F958D2ee523a2206206994597C13D831ec7"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `contract_address` | string | Yes | Contract address of the token: 0x and 40 hex digits. |
| `chain` | string | No | Chain the contract is on: ethereum (default), bsc, base, arbitrum or polygon. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_security",
  "platform": "crypto_market",
  "results": {
    "buy_tax_pct": 0,
    "chain_id": "1",
    "collected_at": "2026-12-27T18:13:47+00:00",
    "contract_address": "0xdac17f958d2ee523a2206206994597c13d831ec7",
    "creator_address": "0x36928500bc1dcd7af6a2b4008875cc336b927d57",
    "creator_share_pct": 0,
    "has_blacklist": true,
    "holder_count": 16005794,
    "is_buying_blocked": false,
    "is_honeypot": false,
    "is_listed_on_dex": true,
    "is_mintable": true,
    "is_on_trust_list": true,
    "is_open_source": true,
    "is_proxy": false,
    "is_transfer_pausable": true,
    "name": "Tether USD",
    "owner_address": "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828",
    "owner_share_pct": 0.0001,
    "platform": "crypto_market",
    "sell_tax_pct": 0,
    "symbol": "USDT",
    "top_holders": [
      {
        "address": "0xf977814e90da44bfa03b6295a0616a897441acec",
        "balance": 15163048323.842981,
        "is_contract": false,
        "percent": 18.8879
      }
    ],
    "total_supply": 80279376348.6282
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.is_honeypot` | Indicates whether the token contract restricts selling or operates as a honeypot. |
| `results.buy_tax_pct` | Percentage tax deducted on token buy transactions. |
| `results.sell_tax_pct` | Percentage tax deducted on token sell transactions. |
| `results.is_mintable` | Indicates whether the contract allows additional tokens to be minted. |
| `results.has_blacklist` | Indicates whether the contract contains logic to blacklist specific addresses. |
| `results.is_transfer_pausable` | Indicates whether the contract owner can pause token transfers. |
| `results.owner_address` | Wallet address holding administrative ownership of the token contract. |
| `results.top_holders[].address` | Wallet or contract address of a top token holder. |
| `results.top_holders[].percent` | Share of total token supply held by the address, expressed as a percentage. |

### Notes

- The contract_address parameter requires a 42-character hexadecimal string starting with 0x.
- Supported chain parameter values are ethereum, bsc, base, arbitrum, and polygon, defaulting to ethereum when omitted.
- The top_holders list contains the largest token holders and identifies whether each holder address is a smart contract.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-security.json`](../../../catalog/models/crypto-market/token-security.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-security
