# US Congress Stock Trades API: pricing, parameters and code examples

`congress/trades` · data API · US Congress · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-congress.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=congress%2Ftrades#inspect)

**Price:** variable (reference: $0.00905) · **Modes:** sync

Get US Congress members' financial disclosures and stock trades (member, ticker, transaction type, amount range, and dates), filterable by member, ticker, or date range. Results come newest filing first (by reportedUtc, not tradedUtc), so a recent filing can list trades made years earlier.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00905**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=congress%2Ftrades#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=congress%2Ftrades#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "congress/trades", "limit": 5}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('congress/trades', {'limit': 5})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("congress/trades", {
  "limit": 5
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
	result, err := c.Run(ctx, "congress/trades", sandbase.Params{
		"limit": 5,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/congress/trades` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Maximum number of results to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. range 1–25 |
| `ticker` | string |  | Filter to transactions involving this stock ticker symbol (e.g. NVDA).  |
| `endDate` | string |  | Latest transaction date to include, inclusive, in YYYY-MM-DD format (e.g. 2026-06-01).  |
| `lastName` | string |  | Filter by the congressional member's last name, case-insensitive partial match (e.g. Pelosi).  |
| `firstName` | string |  | Filter by the congressional member's first name, case-insensitive partial match (e.g. Nancy).  |
| `startDate` | string |  | Earliest transaction date to include, inclusive, in YYYY-MM-DD format (e.g. 2026-01-01).  |

## Details

Get US Congress members' financial disclosures and stock trades (member, ticker, transaction type, amount range, and dates), filterable by member, ticker, or date range. Results come newest filing first (by reportedUtc, not tradedUtc), so a recent filing can list trades made years earlier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "congress/trades", "limit": 5}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `endDate` | string | No | Latest transaction date to include, inclusive, in YYYY-MM-DD format (e.g. 2026-06-01). |
| `firstName` | string | No | Filter by the congressional member's first name, case-insensitive partial match (e.g. Nancy). |
| `lastName` | string | No | Filter by the congressional member's last name, case-insensitive partial match (e.g. Pelosi). |
| `limit` | integer | No | Maximum number of results to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. |
| `startDate` | string | No | Earliest transaction date to include, inclusive, in YYYY-MM-DD format (e.g. 2026-01-01). |
| `ticker` | string | No | Filter to transactions involving this stock ticker symbol (e.g. NVDA). |

### Pricing

Billed at the actual cost of each call: about $0.00181 per result returned, up to $0.0462 per request (about $0.00905 for the request above). A call can cost more when the first data source fails and another one answers. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/congress/trades.json`](../../../catalog/models/congress/trades.json) · Store page: https://www.sandbase.ai/model/congress/trades
