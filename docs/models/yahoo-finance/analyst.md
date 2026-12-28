# Yahoo Finance Analyst Ratings API: pricing, parameters and code examples

`yahoo-finance/analyst` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fanalyst#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get consensus analyst recommendations and recent rating changes for a specific stock ticker symbol.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fanalyst#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fanalyst#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/analyst", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/analyst', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/analyst", {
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
	result, err := c.Run(ctx, "yahoo-finance/analyst", sandbase.Params{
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

Same call via the path form: `POST /v1/api/yahoo-finance/analyst` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions…  |

## Details

This endpoint returns historical recommendation trends and recent rating actions from analyst firms for a single stock symbol. It provides breakdown counts for buy, hold, and sell recommendations across several months alongside firm-specific grade changes and price targets. Requests require a single stock ticker symbol.

### Use cases

- Track consensus buy, hold, and sell distribution trends across recent months.
- Monitor individual investment firm upgrades, downgrades, and price target adjustments.
- Display analyst sentiment breakdowns on equity research dashboards.
- Trigger alerts when an analyst firm alters its coverage grade or target price for a tracked stock.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/analyst" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions process one ticker per request to retrieve historical market data, financial statements, news items, analyst coverage, or options chains. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "analyst",
  "platform": "yahoo_finance",
  "results": {
    "platform": "yahoo_finance",
    "recommendation_trend": [
      {
        "buy": 20,
        "hold": 12,
        "period": "0m",
        "sell": 3,
        "strongBuy": 6,
        "strongSell": 3
      }
    ],
    "symbol": "AAPL",
    "upgrades_downgrades": [
      {
        "action": "up",
        "firm": "China Renaissance",
        "from_grade": "Hold",
        "posted_at": "2026-11-11T13:02:36+00:00",
        "price_target": 425,
        "prior_price_target": 0,
        "to_grade": "Buy"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | The stock ticker symbol associated with the analyst ratings. |
| `results.recommendation_trend[].period` | The time offset relative to the current month, such as '0m' or '-1m'. |
| `results.recommendation_trend[].strongBuy` | The number of analysts assigning a strong buy recommendation for the period. |
| `results.recommendation_trend[].buy` | The number of analysts assigning a buy recommendation for the period. |
| `results.recommendation_trend[].hold` | The number of analysts assigning a hold recommendation for the period. |
| `results.recommendation_trend[].sell` | The number of analysts assigning a sell recommendation for the period. |
| `results.upgrades_downgrades[].firm` | The name of the research or brokerage firm issuing the rating action. |
| `results.upgrades_downgrades[].action` | The type of action taken, such as an upgrade ('up') or maintenance ('main'). |
| `results.upgrades_downgrades[].to_grade` | The newly assigned analyst rating grade. |
| `results.upgrades_downgrades[].price_target` | The target share price established by the analyst firm. |

### Notes

- Provide an exact ticker symbol in the keyword parameter; full company name searches are not supported.
- Tickers listed on international exchanges must include their respective exchange suffix.
- Each query accepts only one ticker symbol per request.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/analyst.json`](../../../catalog/models/yahoo-finance/analyst.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/analyst
