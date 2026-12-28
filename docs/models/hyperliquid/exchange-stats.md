# Hyperliquid Exchange Stats API: pricing, parameters and code examples

`hyperliquid/exchange-stats` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hyperliquid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fexchange-stats#inspect)

**Price:** about $0.01 per call · **Modes:** sync

A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right now.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fexchange-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fexchange-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/exchange-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/exchange-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hyperliquid/exchange-stats", {});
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
	result, err := c.Run(ctx, "hyperliquid/exchange-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hyperliquid/exchange-stats` with the body above minus `model`.

## Details

The Hyperliquid Exchange Stats API returns platform-wide metrics including cumulative and 24-hour trading volumes, total open interest, registered user counts, and markets that have reached their open interest limit. It requires an empty request body and takes no query parameters.

### Use cases

- Check whether an asset is restricted from taking on new open interest before routing trade orders.
- Monitor aggregate exchange volume and user growth metrics for macro trading analytics.
- Display top-level platform statistics on dashboards and exchange health monitors.
- Track exchange-wide leverage exposure using total open interest figures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/exchange-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "at_open_interest_cap": [
    "CANTO"
  ],
  "daily_volume": 3528583918.3754587,
  "observed_at_ms": 1797196932427,
  "open_interest": "9996363130.1637115479",
  "total_volume": 6443681461084.842,
  "user_count": 3581447
}
```

### Response fields

| Field | Meaning |
|---|---|
| `at_open_interest_cap` | List of asset ticker symbols currently at their maximum open-interest limit and unable to accept new open interest. |
| `at_open_interest_cap[]` | Ticker symbol of a specific market currently operating at its open interest cap. |
| `daily_volume` | Exchange-wide trading volume over the last 24 hours as a USD floating-point number. |
| `observed_at_ms` | Unix timestamp in milliseconds when the exchange snapshot was captured. |
| `open_interest` | Total exchange-wide open interest formatted as a decimal string in USD. |
| `total_volume` | All-time cumulative trading volume across the exchange as a USD floating-point number. |
| `user_count` | Total number of unique user accounts created on the platform. |

### Notes

- The request body must be an empty JSON object `{}`.
- The `at_open_interest_cap` field returns an empty list if no markets are restricted by position caps.
- For detailed per-asset metadata and individual market states, refer to [hyperliquid/markets](/apis/hyperliquid/markets) or [hyperliquid/order-book](/apis/hyperliquid/order-book).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/exchange-stats.json`](../../../catalog/models/hyperliquid/exchange-stats.json) · Store page: https://www.sandbase.ai/model/hyperliquid/exchange-stats
