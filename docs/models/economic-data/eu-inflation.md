# Economic Data EU Harmonised Inflation API: pricing, parameters and code examples

`economic-data/eu-inflation` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Feu-inflation#inspect)

**Price:** $0.027583 per run in this example (actual price may vary) · **Modes:** sync

Retrieve monthly Harmonised Index of Consumer Prices (HICP) inflation rates across European countries and aggregates by country code, category, and date.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.027583 |
| limit=500 | 0.027583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027583 * Math.ceil(Math.min(500.0, Math.max(1.0, (params.limit ?? 500) * 1.0)) / 500.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Feu-inflation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Feu-inflation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/eu-inflation"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/eu-inflation', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/eu-inflation", {});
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
	result, err := c.Run(ctx, "economic-data/eu-inflation", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/eu-inflation` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Eurostat area codes separated by commas, such as DE,FR,EA20: EU, EFTA and candidate countries and aggregates such as EU27_2020. Greece is EL. Without it you get Germany, France, Italy, Spain and EA20.  |
| `unit` | string |  | Which figure: RCH_A change on a year earlier in percent (default), RCH_M change on the previous month, RCH_MV12MAVR 12-month average rate, I15 index with 2015 = 100 or I25 index with 2025 = 100.  |
| `limit` | integer |  | Rows to return, 1 to 500 (default 500). Billed per block of 500 rows. default `500`; range 1–500 |
| `coicop18` | string |  | Category of goods and services: TOTAL (default), CP01 food and non-alcoholic drinks, NRG energy, FOOD food, alcohol and tobacco, SERV services, or TOT_X_NRG_FOOD for core inflation.  |
| `start_month` | string |  | First month, such as 2025-01, from 1996-01 on. The default is 2025-01. A call returns the latest 500 rows at most.  |

## Details

This endpoint delivers monthly harmonised consumer price inflation records for European Union members, candidate nations, and regional aggregates. Users can filter results by country codes, goods and services categories, starting months, and calculation units. Each entry provides the numerical rate or index value, reporting period, territory name, and source citation.

### Use cases

- Track annual headline inflation rates across Eurozone member states.
- Compare food and energy price changes against core inflation metrics.
- Feed historical consumer price index series into macroeconomic forecasting models.
- Monitor month-on-month percentage shifts in national consumer price levels across Europe.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/eu-inflation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coicop18` | string | No | Category of goods and services: TOTAL (default), CP01 food and non-alcoholic drinks, NRG energy, FOOD food, alcohol and tobacco, SERV services, or TOT_X_NRG_FOOD for core inflation. |
| `geo` | string | No | Eurostat area codes separated by commas, such as DE,FR,EA20: EU, EFTA and candidate countries and aggregates such as EU27_2020. Greece is EL. Without it you get Germany, France, Italy, Spain and EA20. |
| `start_month` | string | No | First month, such as 2025-01, from 1996-01 on. The default is 2025-01. A call returns the latest 500 rows at most. |
| `unit` | string | No | Which figure: RCH_A change on a year earlier in percent (default), RCH_M change on the previous month, RCH_MV12MAVR 12-month average rate, I15 index with 2015 = 100 or I25 index with 2025 = 100. |
| `limit` | integer | No | Rows to return, 1 to 500 (default 500). Billed per block of 500 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_inflation",
  "count": 115,
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: Eurostat (https://ec.europa.eu/eurostat). Filtered to EU-27/EFTA/candidate countries per Eurostat copyright notice.",
      "coicop18": "TOTAL",
      "collected_at": "2026-12-27T14:49:48+00:00",
      "dataset_code": "prc_hicp_minr",
      "geo": "IT",
      "geo_name": "Italy",
      "license": "Eurostat-Commercial-Reuse",
      "period": "2026-11",
      "platform": "economic_data",
      "rank": 1,
      "source": "eurostat",
      "unit": "RCH_A",
      "updated_at": "2026-12-17T11:00:00+01:00",
      "value": 5.6
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of data points returned in the response. |
| `results[].geo` | Geographic area code for the country or regional aggregate. |
| `results[].geo_name` | Full name of the geographic territory or country. |
| `results[].period` | Reporting month in YYYY-MM format. |
| `results[].value` | Numerical inflation rate or index measurement for the period. |
| `results[].unit` | Unit identifier indicating the calculation method or index baseline. |
| `results[].coicop18` | Consumption category code defining the goods and services basket. |
| `results[].attribution` | Source reference statement required when displaying or redistributing data. |

### Notes

- The limit parameter accepts an integer from 1 to 500, with a default of 500 rows per request.
- Omitting the geo parameter defaults to records for Germany, France, Italy, Spain, and the Euro area (EA20).
- The start_month parameter accepts dates from 1996-01 onward in YYYY-MM format, defaulting to 2025-01.

### Pricing

$0.027583 per block of 500 rows: the default 500 rows cost $0.027583, up to 500 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/eu-inflation.json`](../../../catalog/models/economic-data/eu-inflation.json) · Store page: https://www.sandbase.ai/model/economic-data/eu-inflation
