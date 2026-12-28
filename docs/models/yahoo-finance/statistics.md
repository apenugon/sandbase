# Yahoo Finance Key Statistics API: pricing, parameters and code examples

`yahoo-finance/statistics` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fstatistics#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Look up key financial statistics, valuation metrics, and share information for a single US-listed stock ticker.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fstatistics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fstatistics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/statistics", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/statistics', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/statistics", {
  "keyword": "AAPL"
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
	result, err := c.Run(ctx, "yahoo-finance/statistics", sandbase.Params{
		"keyword": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yahoo-finance/statistics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | One US-listed ticker, such as MSFT or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered.  |

## Details

This endpoint returns categorized financial statistics for a specified equity, including valuation metrics, operational dates, and share figures. It requires a single US-listed ticker symbol as input. Depending on the symbol, the response groups metrics into sections with display values, raw figures, and brief text summaries.

### Use cases

- Compare enterprise values and market capitalizations across US equities.
- Retrieve upcoming estimated earnings dates and ex-dividend dates for calendar alerts.
- Track year-over-year changes in shares outstanding to monitor dilution.
- Display formatted valuation ratios and key indicators on equity research dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/statistics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | One US-listed ticker, such as MSFT or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "statistics",
  "platform": "yahoo_finance",
  "results": {
    "platform": "yahoo_finance",
    "sections": [
      {
        "items": [
          {
            "key": "marketcap",
            "label": "Market Cap",
            "raw_value": "5,023,339,351,940",
            "value": "5.02T"
          }
        ],
        "section": "valuation",
        "summary": "Apple has a market cap or net worth of $5.02 trillion. The enterprise value is $4.98 trillion."
      }
    ],
    "symbol": "AAPL"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | The ticker symbol evaluated in the request. |
| `results.sections[].section` | The category name grouping related financial metrics. |
| `results.sections[].summary` | A brief text explanation summarizing the metrics within the section. |
| `results.sections[].items[].key` | The unique programmatic identifier for the statistic. |
| `results.sections[].items[].label` | The human-readable title of the metric. |
| `results.sections[].items[].value` | The formatted display string representing the statistic value. |
| `results.sections[].items[].raw_value` | The unrounded or exact numerical figure for the metric when available. |

### Notes

- Only one US-listed ticker symbol is supported per request; company names or multiple symbols are rejected.
- Any leading dollar sign ($) in the keyword input is automatically stripped.
- Some requests return a baseline of roughly 40 common metrics and omit the section summary fields.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/statistics.json`](../../../catalog/models/yahoo-finance/statistics.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/statistics
