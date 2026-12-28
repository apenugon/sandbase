# EODHD Exchanges List API: pricing, parameters and code examples

`eodhd/exchanges-list` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eodhd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eodhd%2Fexchanges-list#inspect)

**Price:** about $0.2 per call · **Modes:** sync

List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fexchanges-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fexchanges-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/exchanges-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/exchanges-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eodhd/exchanges-list", {});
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
	result, err := c.Run(ctx, "eodhd/exchanges-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eodhd/exchanges-list` with the body above minus `model`.

## Details

Returns a comprehensive list of all supported global exchanges and asset categories along with their identifiers. Each entry includes the exchange ticker suffix, full name, country codes, operating MICs, and native trading currency. The endpoint requires no input parameters.

### Use cases

- Look up exchange suffix codes required for requesting ticker-specific market data.
- Map international Market Identifier Codes (MIC) to platform-specific exchange codes.
- Identify default trading currencies and country codes across international equity markets.
- Populate market and exchange selection menus in financial dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/exchanges-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "US",
    "Country": "USA",
    "CountryISO2": "US",
    "CountryISO3": "USA",
    "Currency": "USD",
    "Name": "USA Stocks",
    "OperatingMIC": "XNAS, XNYS, OTCM, XCBO"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].Code` | The exchange identifier string used as a suffix in ticker queries (e.g., 'US', 'LSE'). |
| `[].Country` | The common name of the country where the exchange is located, or 'Unknown' for virtual categories. |
| `[].CountryISO2` | The two-letter ISO 3166-1 alpha-2 country code. |
| `[].CountryISO3` | The three-letter ISO 3166-1 alpha-3 country code. |
| `[].Currency` | The primary ISO 4217 three-letter currency code used for trading on the exchange. |
| `[].Name` | The full descriptive name of the exchange or market. |
| `[].OperatingMIC` | One or more comma-separated ISO 10383 Market Identifier Codes corresponding to the exchange. |

### Notes

- Virtual market categories like CC (crypto), FOREX, MONEY, GBOND, and EUFUND have empty or 'Unknown' country fields.
- This endpoint does not paginate and returns all supported exchanges in a single array.
- To retrieve all securities listed on an individual exchange, pass the exchange's Code to [eodhd/exchanges-symbols](/apis/eodhd/exchanges-symbols).
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/exchanges-list.json`](../../../catalog/models/eodhd/exchanges-list.json) · Store page: https://www.sandbase.ai/model/eodhd/exchanges-list
