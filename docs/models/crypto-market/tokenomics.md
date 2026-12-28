# Crypto Market Token Unlock Schedule API: pricing, parameters and code examples

`crypto-market/tokenomics` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftokenomics#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

Get tokenomics supply metrics and token unlock schedules for cryptocurrency assets using their asset symbols.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftokenomics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftokenomics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/tokenomics", "symbol": "ARB"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/tokenomics', {'symbol': 'ARB'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/tokenomics", {
  "symbol": "ARB"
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
	result, err := c.Run(ctx, "crypto-market/tokenomics", sandbase.Params{
		"symbol": "ARB",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/tokenomics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Last date for tokenomics, YYYY-MM-DD.  |
| `from` | string |  | First date for tokenomics, YYYY-MM-DD; without from and to the current month is returned.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `symbol` | string | yes | Token symbol for tokenomics, such as ARB, OP or APT.  |

## Details

This API returns supply metrics and scheduled token release timelines for specified crypto assets. Requests require a token symbol and optionally accept a date range and result limit. Omitting date boundaries returns current month data or single-row supply summaries.

### Use cases

- Track upcoming supply inflation dates for decentralized finance tokens.
- Assess circulating versus maximum supply ratios before executing market trades.
- Feed token unlock timelines into portfolio risk management systems.
- Monitor scheduled token distributions to evaluate potential market dilution.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/tokenomics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "ARB"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `symbol` | string | Yes | Token symbol for tokenomics, such as ARB, OP or APT. |
| `from` | string | No | First date for tokenomics, YYYY-MM-DD; without from and to the current month is returned. |
| `to` | string | No | Last date for tokenomics, YYYY-MM-DD. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tokenomics",
  "count": 1,
  "platform": "crypto_market",
  "results": [
    {
      "circulating_supply": 7205169062,
      "date": "2026-12-27T00:00:00+00:00",
      "max_supply": 10000000000,
      "platform": "crypto_market",
      "symbol": "ARB",
      "total_supply": 10000000000
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of operation executed by the query. |
| `count` | The number of records returned in the results list. |
| `results[].circulating_supply` | The number of tokens currently circulating and publicly tradeable. |
| `results[].date` | The timestamp for the supply snapshot or unlock event. |
| `results[].max_supply` | The maximum theoretical limit of tokens that can exist. |
| `results[].platform` | The platform identifier associated with the token entry. |
| `results[].symbol` | The trading symbol of the queried cryptocurrency. |
| `results[].total_supply` | The total quantity of tokens currently in existence. |

### Notes

- Date parameters must use the YYYY-MM-DD format.
- Omitting from and to dates may return a single supply snapshot rather than a daily breakdown.
- The limit parameter caps the returned records to at most the specified positive integer.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/tokenomics.json`](../../../catalog/models/crypto-market/tokenomics.json) · Store page: https://www.sandbase.ai/model/crypto-market/tokenomics
