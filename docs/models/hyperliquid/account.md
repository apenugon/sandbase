# Hyperliquid Account API: pricing, parameters and code examples

`hyperliquid/account` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hyperliquid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills or a vault).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Faccount#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Faccount#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hyperliquid/account", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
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
	result, err := c.Run(ctx, "hyperliquid/account", sandbase.Params{
		"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hyperliquid/account` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

The Hyperliquid Account API returns the current perpetual trading state for a specified on-chain address. It provides overall account equity, margin utilization, withdrawable USD balances, and active perpetual positions. Requests require a single 40-hexadecimal EVM-style address corresponding to a user, sub-account, or vault.

### Use cases

- Monitor active perpetual positions, leverage, and liquidation prices for a specific trader.
- Track account margin utilization and remaining withdrawable balances in real time.
- Assess portfolio liquidation risk across cross-margin and isolated-margin balances.
- Inspect current open positions for a vault found via the [hyperliquid/vault](/apis/hyperliquid/vault) endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "cross_maintenance_margin_used": "0.0",
  "cross_margin_summary": {
    "account_value": "2115075.5687150001",
    "total_margin_used": "0.0",
    "total_ntl_pos": "0.0",
    "total_raw_usd": "2115075.5687150001"
  },
  "margin_summary": {
    "account_value": "2115553.4361120001",
    "total_margin_used": "477.867397",
    "total_ntl_pos": "0.0",
    "total_raw_usd": "2115553.4361120001"
  },
  "observed_at_ms": 1797196930872,
  "position_count": 0,
  "positions": [],
  "time": 1797196930577,
  "url": "https://app.hyperliquid.xyz/explorer/address/0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "withdrawable": "2115075.5687150001"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `address` | The normalized lowercase 0x-prefixed 40-character hexadecimal address of the account. |
| `cross_maintenance_margin_used` | The maintenance margin requirement currently used across all cross-margin positions, formatted as a string decimal in USD. |
| `cross_margin_summary.account_value` | The total account value attributable to cross-margin collateral, expressed as a string decimal in USD. |
| `margin_summary.account_value` | The total overall account value across all collateral pools, expressed as a string decimal in USD. |
| `margin_summary.total_margin_used` | The total initial margin actively tied up by open positions, formatted as a string decimal in USD. |
| `position_count` | The integer count of currently open perpetual positions associated with the address. |
| `positions` | A list containing individual open position objects, detailing leverage, entry price, liquidation price, and cumulative funding. |
| `withdrawable` | The total amount of USD collateral eligible for immediate withdrawal, formatted as a string decimal. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when this account state snapshot was observed. |

### Notes

- The address parameter must be a valid 40-character hexadecimal string prefixed with 0x; inputs are case-insensitive and normalized to lowercase in responses.
- Addresses that have never traded or interacted with the chain return a not_found error, whereas established accounts with zero open trades return successful responses with an empty positions array.
- Historical execution records and trade details related to an account can be retrieved using [hyperliquid/account-fills](/apis/hyperliquid/account-fills).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account.json`](../../../catalog/models/hyperliquid/account.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account
