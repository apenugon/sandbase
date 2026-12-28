# Economic Data Country Snapshot API: pricing, parameters and code examples

`economic-data/country-snapshot` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fcountry-snapshot#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up national economic indicators including GDP, CPI inflation, unemployment rates, and USD exchange rates for a specific country code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fcountry-snapshot#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fcountry-snapshot#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/country-snapshot", "country": "CN"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/country-snapshot', {'country': 'CN'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/country-snapshot", {
  "country": "CN"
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
	result, err := c.Run(ctx, "economic-data/country-snapshot", sandbase.Params{
		"country": "CN",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/country-snapshot` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string | yes | Two- or three-letter country code, such as JP or JPN. A place the World Bank does not cover returns an empty result.  |

## Details

This endpoint provides recent macroeconomic figures such as GDP in USD, inflation, and unemployment percentages alongside the reporting year for each metric. It also supplies current currency conversion rates against the US dollar for supported economies. Users query the endpoint by submitting a single two- or three-letter country identifier.

### Use cases

- Display national economic profiles on regional financial dashboards.
- Compare macroeconomic indicators across different international markets.
- Convert local economic values into US dollars using recent exchange benchmarks.
- Track historical reporting years for inflation and labor market metrics by country.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/country-snapshot" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country": "CN"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | Yes | Two- or three-letter country code, such as JP or JPN. A place the World Bank does not cover returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "country_snapshot",
  "platform": "economic_data",
  "results": {
    "attribution": "Source: World Bank Open Data (https://data.worldbank.org), licensed under CC BY 4.0. Data formatted by this API. Source: Frankfurter v2 composite exchange ra...",
    "collected_at": "2026-12-27T14:50:05+00:00",
    "country": "CN",
    "country_iso3": "CHN",
    "country_name": "China",
    "cpi_inflation_pct": 0.0595646916565402,
    "cpi_year": "2025",
    "gdp_current_usd": 19498039388042.6,
    "gdp_year": "2025",
    "license": "CC-BY-4.0",
    "local_currency": "CNY",
    "platform": "economic_data",
    "source": "world_bank",
    "unemployment_pct": 4.615,
    "unemployment_year": "2025",
    "usd_exchange_date": "2026-12-27",
    "usd_exchange_rate": 6.6864
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.country_name` | The full common name of the queried nation. |
| `results.country_iso3` | The three-letter ISO country code corresponding to the query. |
| `results.gdp_current_usd` | Total gross domestic product measured in current US dollars. |
| `results.gdp_year` | The calendar year for which the GDP figure was recorded. |
| `results.cpi_inflation_pct` | The consumer price index inflation rate represented as a percentage. |
| `results.unemployment_pct` | The percentage of the national labor force that is unemployed. |
| `results.local_currency` | The three-letter currency code used within the queried nation. |
| `results.usd_exchange_rate` | The currency exchange value relative to one US dollar. |

### Notes

- Accepts either two-letter (ISO 3166-1 alpha-2) or three-letter (ISO 3166-1 alpha-3) country codes in the country parameter.
- Queries for territories or countries outside data coverage return an empty result set.
- Each reported economic figure specifies its own data year, which may vary across different indicators.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/country-snapshot.json`](../../../catalog/models/economic-data/country-snapshot.json) · Store page: https://www.sandbase.ai/model/economic-data/country-snapshot
