# XE Currency Profile API: pricing, parameters and code examples

`xe/currency-profile` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xe.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xe%2Fcurrency-profile#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Reference facts about a currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xe%2Fcurrency-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xe%2Fcurrency-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/currency-profile", "currency": "JPY"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/currency-profile', {'currency': 'JPY'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xe/currency-profile", {
  "currency": "JPY"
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
	result, err := c.Run(ctx, "xe/currency-profile", sandbase.Params{
		"currency": "JPY",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xe/currency-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string | yes | Currency code (EUR) or encyclopedia slug (eur-euro) as in list_currencies or historical_table rows.  |

## Details

This endpoint returns reference facts and encyclopedia metadata for a specific currency, including central bank details, denomination breakdowns, formatting symbols, and baseline rates. Requests require a single currency identifier passed as an ISO code or an encyclopedia slug.

### Use cases

- Displaying currency symbols, minor units, and formatting rules in international checkout interfaces.
- Showing central bank names, official websites, and benchmark policy rates in macroeconomic dashboards.
- Verifying valid banknote and coin denominations in physical cash handling or point-of-sale applications.
- Presenting currency background articles and country usage lists in travel and foreign exchange portals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/currency-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"currency": "JPY"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | Yes | Currency code (EUR) or encyclopedia slug (eur-euro) as in list_currencies or historical_table rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "banknotes": [
    {
      "frequency": "freq",
      "unit": "major",
      "value": "1000"
    }
  ],
  "central_bank": {
    "name": "Bank of Japan",
    "url": "https://www.boj.or.jp"
  },
  "central_bank_rate": 0.0125,
  "code": "JPY",
  "coins": [
    {
      "frequency": "freq",
      "unit": "major",
      "value": "1"
    }
  ],
  "country": "Japan",
  "description_html": "<p><strong>Importance of the Japanese Yen</strong>\r\n<br />\r\nThe Japanese Yen is the third most traded currency in the world, and the most heavily traded curr...",
  "inflation_rate": 0.005,
  "is_crypto": false,
  "is_tradable": true,
  "minor_unit": {
    "label": "1/100 = Sen",
    "symbol": "sen",
    "symbol_on_right": true
  },
  "name": "Japanese Yen",
  "nicknames": [],
  "observed_at_ms": 1797197075766,
  "plural_name": "Yen",
  "popular_rates": [
    {
      "from": "EUR",
      "percentage_change": -0.00045864878289106185,
      "rate": 1.0782767342714366,
      "rate_change": -0.0004947772407726259,
      "to": "USD",
      "trend": "down"
    }
  ],
  "slug": "jpy-japanese-yen",
  "source_url": "https://www.xe.com/en-us/currency/jpy-japanese-yen/",
  "symbol": "¥",
  "symbol_on_right": false,
  "top_conversion": {
    "from": "JPY",
    "to": "USD"
  },
  "users": [
    "Japan"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | Three-letter ISO currency code, such as JPY. |
| `central_bank.name` | Full name of the monetary authority or central bank issuing the currency. |
| `central_bank_rate` | Current benchmark policy interest rate set by the central bank, represented as a decimal fraction. |
| `inflation_rate` | Most recent reported inflation rate for the issuing country, represented as a decimal fraction. |
| `banknotes[].value` | Denomination face value for a banknote currently in circulation, expressed as a string. |
| `coins[].value` | Denomination face value for a coin currently in circulation, expressed as a string. |
| `minor_unit.label` | Fractional breakdown explaining the relationship between the main currency unit and its sub-unit. |
| `popular_rates[].rate` | Current exchange rate relative to the base currency specified in the corresponding popular pair. |
| `is_tradable` | Boolean flag indicating whether the currency can be openly traded in foreign exchange markets. |

### Notes

- The `currency` parameter accepts either standard 3-letter codes (e.g., JPY) or encyclopedia slugs (e.g., eur-euro), which can be retrieved via [xe/list-currencies](/apis/xe/list-currencies).
- Percentage and policy figures like `central_bank_rate` and `inflation_rate` are expressed as decimals (e.g., 0.0125 equals 1.25%).
- This endpoint provides profile reference facts; use [xe/convert](/apis/xe/convert) or [xe/live-rates](/apis/xe/live-rates) for dedicated rate calculations.
- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/currency-profile.json`](../../../catalog/models/xe/currency-profile.json) · Store page: https://www.sandbase.ai/model/xe/currency-profile
