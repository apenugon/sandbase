# Hyperliquid Account Ledger API: pricing, parameters and code examples

`hyperliquid/account-ledger` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hyperliquid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount-ledger#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Money movements and liquidation ledger entries for an address.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Faccount-ledger#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Faccount-ledger#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-ledger", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-ledger', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hyperliquid/account-ledger", {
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
	result, err := c.Run(ctx, "hyperliquid/account-ledger", sandbase.Params{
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

Same call via the path form: `POST /v1/api/hyperliquid/account-ledger` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

The Hyperliquid Account Ledger API retrieves chronological, non-funding ledger entries for a specified address within a time window. It records deposits, withdrawals, transfers, vault flows, and liquidation events alongside their raw state deltas. Requests require a 40-hex address and either a start timestamp or a pagination cursor.

### Use cases

- Auditing historical deposits and withdrawals for tax reporting and balance reconciliation.
- Monitoring vault participation flows including user deposits and redemptions.
- Detecting liquidation events and analyzing the balance adjustments applied to an account.
- Tracking internal transfers and capital movements between sub-accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-ledger" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303", "start_time": 1797100000000}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "count": 128,
  "end_time": null,
  "next_cursor": null,
  "observed_at_ms": 1797263059937,
  "rows": [
    {
      "delta": {
        "basis": "4.995653",
        "closingCost": "0.0",
        "commission": "0.0",
        "netWithdrawnUsd": "5.0",
        "requestedUsd": "5.0",
        "type": "vaultWithdraw",
        "user": "0xbef88898af766bb1e48c9105756681990a2b5c16",
        "vault": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
      },
      "hash": "0x08b992fb8da83ac10a33044ad2058502016900e128ab5993ac823e4e4cac14ab",
      "time": 1797102149866,
      "type": "vaultWithdraw",
      "url": "https://app.hyperliquid.xyz/explorer/tx/0x08b992fb8da83ac10a33044ad2058502016900e128ab5993ac823e4e4cac14ab"
    }
  ],
  "start_time": 1797100000000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `address` | The queried account or vault address, normalized to lowercase. |
| `count` | The total number of ledger entries returned in the current response. |
| `next_cursor` | The millisecond timestamp string to supply as the cursor parameter for the next page, or null if no further pages exist. |
| `observed_at_ms` | The unix timestamp in milliseconds when the response snapshot was generated. |
| `rows[].time` | The unix timestamp in milliseconds when the ledger transaction was processed. |
| `rows[].type` | The transaction category, such as vaultDeposit or vaultWithdraw. |
| `rows[].hash` | The unique transaction hash associated with the action. |
| `rows[].url` | A direct URL to inspect the transaction details on the Hyperliquid block explorer. |
| `rows[].delta` | An object describing the exact financial adjustments, participant addresses, and token values involved in the transaction. |

### Notes

- To paginate, pass the value of next_cursor into the cursor parameter on the subsequent request instead of start_time.
- Timestamps (start_time, end_time, and cursor) must be provided in unix milliseconds.
- This endpoint excludes periodic funding fees; use [hyperliquid/account-funding](/apis/hyperliquid/account-funding) to track funding cash flows.
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-ledger.json`](../../../catalog/models/hyperliquid/account-ledger.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-ledger
