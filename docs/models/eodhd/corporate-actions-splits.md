# EODHD Corporate Actions Splits API: pricing, parameters and code examples

`eodhd/corporate-actions-splits` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eodhd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eodhd%2Fcorporate-actions-splits#inspect)

**Price:** about $0.2 per call · **Modes:** sync

List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fcorporate-actions-splits#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fcorporate-actions-splits#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/corporate-actions-splits", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/corporate-actions-splits', {'ticker': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eodhd/corporate-actions-splits", {
  "ticker": "AAPL"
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
	result, err := c.Run(ctx, "eodhd/corporate-actions-splits", sandbase.Params{
		"ticker": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eodhd/corporate-actions-splits` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Window end, YYYY-MM-DD, inclusive.  |
| `from` | string |  | Split-date window start, YYYY-MM-DD, inclusive. Omit for the full history.  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

This API returns historical stock splits, reverse splits, and share reorganisations for a single instrument. Requests require a ticker formatted as SYMBOL.EXCHANGE and accept optional inclusive start and end dates to filter the record window. The response provides a chronological list of split execution dates alongside exact share multiplication ratios.

### Use cases

- Adjusting historical share prices and trading volumes to produce continuous split-adjusted market data for backtesting.
- Updating portfolio position quantities and cost bases following forward or reverse stock split executions.
- Reconciling broker corporate action notices against official split dates and conversion ratios.
- Normalising historical per-share metrics such as earnings per share and dividends per share across split events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/corporate-actions-splits" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `from` | string | No | Split-date window start, YYYY-MM-DD, inclusive. Omit for the full history. |
| `to` | string | No | Window end, YYYY-MM-DD, inclusive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "date": "1987-06-16",
    "split": "2.000000/1.000000"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Array containing historical stock split and share reorganisation records for the requested instrument. |
| `[].date` | Effective execution date of the stock split in YYYY-MM-DD format. |
| `[].split` | Ratio of new shares to old shares expressed as two fixed-point numbers separated by a slash (such as 2.000000/1.000000), where a smaller first number denotes a reverse split. |

### Notes

- Tickers must be supplied as a single instrument in SYMBOL.EXCHANGE format (such as AAPL.US); comma-separated ticker lists are not supported.
- Date filtering parameters 'from' and 'to' expect inclusive YYYY-MM-DD strings; omitting 'from' returns the complete historical record.
- If an instrument has no recorded split events within the selected timeframe, the API returns an empty array.
- For cash dividend distributions, use [eodhd/corporate-actions-dividends](/apis/eodhd/corporate-actions-dividends), or use [eodhd/prices-eod](/apis/eodhd/prices-eod) for historical daily pricing data.
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/corporate-actions-splits.json`](../../../catalog/models/eodhd/corporate-actions-splits.json) · Store page: https://www.sandbase.ai/model/eodhd/corporate-actions-splits
