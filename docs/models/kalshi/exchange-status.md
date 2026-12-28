# Kalshi Exchange Status API: pricing, parameters and code examples

`kalshi/exchange-status` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fexchange-status#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Get the operational status of the Kalshi platform, including overall trading availability and segment-specific states without passing any parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fexchange-status#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fexchange-status#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/exchange-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/exchange-status', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/exchange-status", {});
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
	result, err := c.Run(ctx, "kalshi/exchange-status", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/exchange-status` with the body above minus `model`.

## Details

This endpoint returns the current operational and trading availability status for Kalshi and its individual market segments. It details whether the exchange, intra-exchange transfers, and trading operations are active. No query parameters or request body values are required.

### Use cases

- Verify market availability before running automated trading scripts.
- Monitor uptime and maintenance across specific exchange categories like Crypto & Commodities.
- Halt execution systems immediately when trading active flags switch to false.
- Display real-time exchange health metrics on internal monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/exchange-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "exchange_status",
  "platform": "kalshi",
  "results": {
    "collected_at": "2026-12-27T18:14:39+00:00",
    "exchanges": [
      {
        "description": "Default",
        "exchange_active": true,
        "exchange_index": 0,
        "intra_exchange_transfers_active": true,
        "trading_active": true
      }
    ],
    "is_exchange_active": true,
    "is_trading_active": true,
    "platform": "kalshi"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.collected_at` | The ISO 8601 timestamp indicating when the status snapshot was retrieved. |
| `results.is_exchange_active` | A boolean indicating whether the overall exchange is currently operational. |
| `results.is_trading_active` | A boolean indicating whether trading is globally enabled on the platform. |
| `results.exchanges[].description` | The name or label of the individual exchange segment. |
| `results.exchanges[].exchange_active` | A boolean indicating whether this specific exchange segment is running. |
| `results.exchanges[].trading_active` | A boolean indicating whether order execution is active on this specific segment. |
| `results.exchanges[].intra_exchange_transfers_active` | A boolean indicating whether balance transfers are enabled within this exchange segment. |

### Notes

- The request takes an empty JSON object as no input parameters are accepted.
- Timestamps are returned in ISO 8601 format with UTC timezone offsets.
- The response groups metrics at both the global platform level and the sub-exchange level.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/exchange-status.json`](../../../catalog/models/kalshi/exchange-status.json) · Store page: https://www.sandbase.ai/model/kalshi/exchange-status
