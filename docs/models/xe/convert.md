# XE Currency Convert API: pricing, parameters and code examples

`xe/convert` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xe.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xe%2Fconvert#inspect)

**Price:** about $0.01 per call · **Modes:** sync

A single pair's current rate or a converted amount.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xe%2Fconvert#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xe%2Fconvert#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/convert", "from": "USD", "to": "BRL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/convert', {'from': 'USD', 'to': 'BRL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xe/convert", {
  "from": "USD",
  "to": "BRL"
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
	result, err := c.Run(ctx, "xe/convert", sandbase.Params{
		"from": "USD",
		"to": "BRL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xe/convert` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string | yes | Target currency code.  |
| `from` | string | yes | Source currency code (USD, EUR, BTC). Case-insensitive.  |
| `amount` | number |  | Amount of `from` to convert. Default 1.  |

## Details

This API converts an amount from a base currency to a target currency using XE's live mid-market exchange rate. It requires source (`from`) and target (`to`) currency codes, alongside an optional `amount` to convert. The response returns the calculated conversion total, the forward and inverse rates, timestamps, and historical pair statistics when available.

### Use cases

- Calculating localized checkout prices for international e-commerce shoppers.
- Displaying real-time conversion rates and inverses on a two-currency exchange widget.
- Revaluing foreign currency invoices into a reporting currency at current market rates.
- Evaluating short-term exchange trends for a currency pair using returned multi-day statistics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/convert" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "USD", "to": "BRL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `amount` | number | No | Amount of `from` to convert. Default 1. |
| `from` | string | Yes | Source currency code (USD, EUR, BTC). Case-insensitive. |
| `to` | string | Yes | Target currency code. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "amount": 1,
  "converted_amount": 5.7473196958,
  "from": "USD",
  "inverse_rate": 0.17399414908670827,
  "observed_at_ms": 1797197076095,
  "rate": 5.7473196958,
  "rate_timestamp": "2026-12-13T19:13:00Z",
  "rate_timestamp_ms": 1797189180000,
  "source_url": "https://www.xe.com/en-us/currencyconverter/convert/?Amount=1&From=USD&To=BRL",
  "stats": null,
  "to": "BRL"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `amount` | The input amount of the source currency to be converted. |
| `converted_amount` | The total value in the target currency after applying the exchange rate. |
| `from` | The source currency code supplied in the request. |
| `to` | The target currency code supplied in the request. |
| `rate` | The live mid-market exchange rate, defined as units of target currency per one unit of source currency. |
| `inverse_rate` | The reciprocal exchange rate, representing units of source currency per one unit of target currency. |
| `rate_timestamp` | The ISO 8601 UTC timestamp indicating when the mid-market rate was recorded. |
| `rate_timestamp_ms` | The timestamp of the mid-market rate represented in Unix epoch milliseconds. |
| `stats` | Rolling 7-, 30-, and 90-day statistics such as high, low, average, and volatility for the pair, or null if unavailable. |

### Notes

- Currency parameters accept standard ISO 4217 three-letter codes as well as XE cryptocurrency and precious metal tickers (such as BTC or XAU).
- The `amount` parameter defaults to 1 if omitted in the request.
- The `stats` property is null whenever XE does not publish rolling 7/30/90-day metrics for the requested currency pair.
- To retrieve multiple currency quotes against a single base currency simultaneously, use [xe/live-rates](/apis/xe/live-rates); for rates on a specific past date, use [xe/historical-table](/apis/xe/historical-table).
- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/convert.json`](../../../catalog/models/xe/convert.json) · Store page: https://www.sandbase.ai/model/xe/convert
