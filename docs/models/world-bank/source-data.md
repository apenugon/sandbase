# World Bank Source Data API: pricing, parameters and code examples

`world-bank/source-data` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/world-bank.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=world-bank%2Fsource-data#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=world-bank%2Fsource-data#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=world-bank%2Fsource-data#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/source-data", "series_ids": ["DT.DOD.DECT.CD"], "source_id": "6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/source-data', {'series_ids': ['DT.DOD.DECT.CD'], 'source_id': '6'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("world-bank/source-data", {
  "series_ids": [
    "DT.DOD.DECT.CD"
  ],
  "source_id": "6"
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
	result, err := c.Run(ctx, "world-bank/source-data", sandbase.Params{
		"series_ids": []any{"DT.DOD.DECT.CD"},
		"source_id": "6",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/world-bank/source-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; pass `next_page` from the previous output to continue.  |
| `per_page` | number |  | Rows per page (upstream `per_page`).  |
| `time_ids` | array |  | Time dimension ids (YR2022) or `all`.  |
| `source_id` | string | yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |
| `series_ids` | array | yes | Series (indicator) codes within the source.  |
| `country_codes` | array |  | ISO3 or aggregate codes, or `all`.  |
| `counterpart_area` | string |  | Counterpart-Area dimension value for IDS (source 6): WLD for all creditors, or a creditor code from `concept_values` (concept counterpart-area). Pattern: ^[A-Za-z0-9]{2,3}$.  |

## Details

This API retrieves dimension-keyed observation data across World Bank databases, including datasets with multi-dimensional structures such as International Debt Statistics. Requests require a database source identifier, series codes, country codes, and time dimension identifiers. For database source 6, a counterpart area parameter is also supported to specify creditor breakdowns.

### Use cases

- Query external debt indicators by creditor area from the International Debt Statistics database.
- Retrieve historical multi-year time series for specific macroeconomic indicators by country.
- Fetch dimension-structured indicator data using exact upstream dimension identifiers.
- Pull observation values along with their dimension names and human-readable labels in a single response.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/source-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"counterpart_area": "WLD", "country_codes": ["BRA"], "series_ids": ["DT.DOD.DECT.CD"], "source_id": "6", "time_ids": ["YR2022"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `counterpart_area` | string | No | Counterpart-Area dimension value for IDS (source 6): WLD for all creditors, or a creditor code from `concept_values` (concept counterpart-area). Pattern: ^[A-Za-z0-9]{2,3}$. |
| `country_codes` | array<string> | No | ISO3 or aggregate codes, or `all`. |
| `page` | number | No | 1-based page number; pass `next_page` from the previous output to continue. |
| `per_page` | number | No | Rows per page (upstream `per_page`). |
| `series_ids` | array<string> | Yes | Series (indicator) codes within the source. |
| `source_id` | string | Yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |
| `time_ids` | array<string> | No | Time dimension ids (YR2022) or `all`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "last_updated": "2026-11-05",
  "next_page": null,
  "observed_at_ms": 1797263085899,
  "page": 1,
  "pages": 1,
  "per_page": 50,
  "records": [
    {
      "counterpart_area_id": "WLD",
      "country_id": "BRA",
      "dimensions": [
        {
          "concept": "Country",
          "id": "BRA",
          "name": "Brazil"
        }
      ],
      "series_id": "DT.DOD.DECT.CD",
      "time_id": "YR2022",
      "value": 583389998249
    }
  ],
  "source_id": "6",
  "source_name": "International Debt Statistics",
  "source_url": "https://api.worldbank.org/v2/sources/6/country/BRA/series/DT.DOD.DECT.CD/counterpart-area/WLD/time/YR2022/data?format=json&per_page=50&page=1",
  "total": 1,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `source_id` | Identifier code of the World Bank source database, such as "6" for International Debt Statistics. |
| `source_name` | Human-readable name of the World Bank source database. |
| `total` | Total number of observation records matching the query. |
| `records[].country_id` | Three-letter ISO code or regional aggregate code representing the reporting entity. |
| `records[].series_id` | Indicator or series code identifying the specific metric measured. |
| `records[].counterpart_area_id` | Creditor or counterpart region code for debt series, such as "WLD" for all creditors combined. |
| `records[].time_id` | Time dimension code in upstream format, typically prefixed with YR followed by the four-digit year. |
| `records[].value` | Numeric measurement value for the observation, or null if no data was reported. |
| `records[].dimensions[].concept` | Name of the classification dimension category, such as Country, Time, or Series. |
| `records[].dimensions[].name` | Human-readable description or title of the specific dimension value. |

### Notes

- Time identifiers must use the upstream format like `YR2022` or the literal string `all`.
- When querying International Debt Statistics (`source_id` 6), supply `counterpart_area` using `WLD` for aggregate totals or codes obtained via [world-bank/concept-values](/apis/world-bank/concept-values).
- Pagination is 1-based and controlled via `page` and `per_page`; when additional results remain, `next_page` contains the integer for the next request.
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/source-data.json`](../../../catalog/models/world-bank/source-data.json) · Store page: https://www.sandbase.ai/model/world-bank/source-data
