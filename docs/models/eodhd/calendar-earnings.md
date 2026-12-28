# EODHD Calendar Earnings API: pricing, parameters and code examples

`eodhd/calendar-earnings` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eodhd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eodhd%2Fcalendar-earnings#inspect)

**Price:** about $0.2 per call · **Modes:** sync

Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate, and surprise.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fcalendar-earnings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fcalendar-earnings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-earnings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/calendar-earnings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eodhd/calendar-earnings", {});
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
	result, err := c.Run(ctx, "eodhd/calendar-earnings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eodhd/calendar-earnings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Report-date window end, YYYY-MM-DD. Default from plus 7 days. Without symbols, to is at most 31 days after from and needs from.  |
| `from` | string |  | Report-date window start, YYYY-MM-DD. Default today.  |
| `symbols` | string |  | Up to 10 tickers, comma-separated without spaces, such as AAPL.US,MSFT.US. Narrows the date window, so set from and to as well.  |

## Details

Returns upcoming and historical corporate earnings calendar records, including consensus estimates, actual reported earnings per share, and announcement timing. The API accepts optional date bounds and an optional list of ticker symbols to filter the query.

### Use cases

- Monitoring upcoming earnings release dates across an exchange for the next trading week.
- Evaluating earnings surprise by comparing reported actual EPS against consensus estimates for specific stocks.
- Determining whether earnings will be released before market open or after market close.
- Building calendar feeds that alert portfolio managers to earnings events for targeted watchlist tickers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/calendar-earnings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | Report-date window start, YYYY-MM-DD. Default today. |
| `to` | string | No | Report-date window end, YYYY-MM-DD. Default from plus 7 days. Without symbols, to is at most 31 days after from and needs from. |
| `symbols` | string | No | Up to 10 tickers, comma-separated without spaces, such as AAPL.US,MSFT.US. Narrows the date window, so set from and to as well. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Historical and upcoming Earnings",
  "earnings": [
    {
      "actual": -70.1631,
      "before_after_market": "BeforeMarket",
      "code": "092040.KQ",
      "currency": null,
      "date": "2026-09-30",
      "difference": null,
      "estimate": null,
      "percent": null,
      "report_date": "2026-12-14"
    }
  ],
  "from": "2026-12-13",
  "to": "2026-12-20",
  "type": "Earnings"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `from` | Start date of the earnings search window in YYYY-MM-DD format. |
| `to` | End date of the earnings search window in YYYY-MM-DD format. |
| `earnings[].code` | Ticker symbol including exchange code, such as 092040.KQ or BGF.V. |
| `earnings[].report_date` | Date the earnings announcement occurs or is scheduled to occur, in YYYY-MM-DD format. |
| `earnings[].date` | Fiscal period end date corresponding to the earnings report, in YYYY-MM-DD format. |
| `earnings[].before_after_market` | Timing of the announcement relative to trading hours, such as BeforeMarket or AfterMarket. |
| `earnings[].actual` | Reported earnings per share, or null if the report has not yet been filed. |
| `earnings[].estimate` | Consensus earnings per share estimate, or null if no consensus estimate is available. |
| `earnings[].difference` | Absolute difference between actual EPS and estimated EPS, or 0/null when an estimate is unavailable. |

### Notes

- When querying without the symbols parameter, the date range between from and to cannot exceed 31 days.
- The symbols parameter accepts up to 10 comma-separated tickers without spaces; specify both from and to when querying specific symbols.
- For multi-year historical earnings trends and detailed financial statements, query [eodhd/fundamentals-company](/apis/eodhd/fundamentals-company).
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/calendar-earnings.json`](../../../catalog/models/eodhd/calendar-earnings.json) · Store page: https://www.sandbase.ai/model/eodhd/calendar-earnings
