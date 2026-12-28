# Economic Data Supported Currencies API: pricing, parameters and code examples

`economic-data/currencies` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fcurrencies#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List supported fiat currencies, cryptocurrencies, and precious metals alongside their available historical date ranges based on optional keyword and asset type filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fcurrencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fcurrencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/currencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/currencies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/currencies", {});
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
	result, err := c.Run(ctx, "economic-data/currencies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/currencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Currency code or English name, such as dollar or EUR. Optional.  |
| `currency_type` | string |  | Keep only fiat, crypto or metal. Leave it out for all.  |

## Details

This endpoint returns currency metadata including codes, names, symbols, asset types, and historical date coverage. You can filter items by asset class or query specific codes and names using keyword matching. An optional limit parameter truncates the number of returned entries.

### Use cases

- Verify whether a specific fiat or cryptocurrency is available before querying exchange rate history.
- Inspect the earliest and latest available rate dates for a given currency code.
- Populate currency selection menus filtered by fiat, crypto, or precious metal categories.
- Find standard symbols and ISO numeric codes corresponding to currency abbreviations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/currencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency_type` | string | No | Keep only fiat, crypto or metal. Leave it out for all. |
| `keyword` | string | No | Currency code or English name, such as dollar or EUR. Optional. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "currencies",
  "count": 200,
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: Frankfurter v2 composite exchange rates (https://frankfurter.dev), free for commercial use.",
      "collected_at": "2026-12-27T14:50:04+00:00",
      "currency_code": "AAVE",
      "currency_name": "Aave",
      "currency_type": "crypto",
      "end_date": "2026-12-25",
      "license": "Frankfurter-Commercial-OK",
      "platform": "economic_data",
      "rank": 1,
      "source": "frankfurter",
      "start_date": "2020-10-10",
      "symbol": "AAVE"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of currency records returned in the response. |
| `results[].currency_code` | Ticker or standard code identifying the currency. |
| `results[].currency_name` | Full English name of the currency, token, or metal. |
| `results[].currency_type` | Asset classification, such as fiat, crypto, or metal. |
| `results[].symbol` | Standard graphical symbol or sign representing the currency. |
| `results[].start_date` | Earliest date with available exchange rate data. |
| `results[].end_date` | Latest date with available exchange rate data. |
| `results[].rank` | Relative index or sorting position of the currency entry. |

### Notes

- Set currency_type to fiat, crypto, or metal to restrict results by asset category, or omit it to include all.
- The keyword parameter matches currency codes and full English names.
- The limit parameter accepts an integer of 1 or higher to restrict the maximum number of returned results.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/currencies.json`](../../../catalog/models/economic-data/currencies.json) · Store page: https://www.sandbase.ai/model/economic-data/currencies
