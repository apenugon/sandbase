# Economic Data Eurostat Table Observations API: pricing, parameters and code examples

`economic-data/eu-dataset` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Feu-dataset#inspect)

**Price:** $0.12 per run in this example (actual price may vary) · **Modes:** sync

Retrieve country-level statistical figures from a Eurostat dataset table across specified countries and time periods. Filter observations by table dimensions such as age, sex, or measurement unit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.12 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.12)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Feu-dataset#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Feu-dataset#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/eu-dataset", "dataset_code": "une_rt_m", "geo": "FR,ES", "start_period": "2025-01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/eu-dataset', {'dataset_code': 'une_rt_m', 'geo': 'FR,ES', 'start_period': '2025-01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/eu-dataset", {
  "dataset_code": "une_rt_m",
  "geo": "FR,ES",
  "start_period": "2025-01"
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
	result, err := c.Run(ctx, "economic-data/eu-dataset", sandbase.Params{
		"dataset_code": "une_rt_m",
		"geo": "FR,ES",
		"start_period": "2025-01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/eu-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string | yes | Eurostat area codes separated by commas, such as DE,FR: EU, EFTA and candidate countries and aggregates such as EU27_2020. Greece is EL. Country level only, no regions within a country.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `filters` | string |  | Extra filters on the table's dimensions as dimension=value pairs joined with &, such as sex=T&age=TOTAL. The dimensions on returned rows show the names and values. Optional.  |
| `dataset_code` | string | yes | Eurostat table code, such as une_rt_m for unemployment or nama_10_pc for GDP per person: the dataset_code on eu_dataset_search rows. A table that does not exist returns an empty result.  |
| `start_period` | string | yes | First period, written the way the table counts time: 2024, 2025-Q1, 2025-S1 or 2025-01.  |

## Details

This endpoint returns up to 100 observations from a designated Eurostat dataset, ordered newest period first. It requires a dataset code, one or more comma-separated country codes, and a starting period. You can narrow the output using key-value dimension filters.

### Use cases

- Track monthly national unemployment rates across multiple European economies.
- Retrieve annual gross domestic product figures per person for cross-country benchmarking.
- Feed demographic and labor indicators into automated macroeconomic dashboards.
- Extract historical inflation and consumer price indices for quantitative risk models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/eu-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset_code": "une_rt_m", "geo": "FR,ES", "start_period": "2025-01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataset_code` | string | Yes | Eurostat table code, such as une_rt_m for unemployment or nama_10_pc for GDP per person: the dataset_code on eu_dataset_search rows. A table that does not exist returns an empty result. |
| `geo` | string | Yes | Eurostat area codes separated by commas, such as DE,FR: EU, EFTA and candidate countries and aggregates such as EU27_2020. Greece is EL. Country level only, no regions within a country. |
| `start_period` | string | Yes | First period, written the way the table counts time: 2024, 2025-Q1, 2025-S1 or 2025-01. |
| `filters` | string | No | Extra filters on the table's dimensions as dimension=value pairs joined with &, such as sex=T&age=TOTAL. The dimensions on returned rows show the names and values. Optional. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_dataset",
  "count": 100,
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: Eurostat (https://ec.europa.eu/eurostat). Filtered to EU-27/EFTA/candidate countries per Eurostat copyright notice.",
      "collected_at": "2026-12-27T14:49:51+00:00",
      "dataset_code": "une_rt_m",
      "dimensions": {
        "age": "TOTAL",
        "freq": "M",
        "geo": "FR",
        "s_adj": "NSA",
        "sex": "F",
        "time": "2026-10",
        "unit": "PC_ACT"
      },
      "geo": "FR",
      "geo_name": "France",
      "license": "Eurostat-Commercial-Reuse",
      "period": "2026-10",
      "platform": "economic_data",
      "rank": 1,
      "source": "eurostat",
      "title": "Unemployment by sex and age - monthly data",
      "updated_at": "2026-12-22T11:00:00+01:00",
      "value": 7.9
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of statistical observations returned in the response. |
| `results[].dataset_code` | Eurostat table identifier code corresponding to the requested dataset. |
| `results[].geo` | Eurostat area code representing the country or regional aggregate. |
| `results[].geo_name` | Full name of the country or territory. |
| `results[].period` | Reporting time period for the recorded metric. |
| `results[].value` | Numeric data value recorded for the specified dimensions and period. |
| `results[].dimensions` | Key-value mapping of categorical breakdown attributes such as sex, age, frequency, or unit. |
| `results[].title` | Descriptive title of the Eurostat dataset. |

### Notes

- Area codes must use country-level designations such as DE, FR, or EL for Greece, as regional subdivisions are unsupported.
- The start_period parameter must follow the time format of the target table, such as 2024, 2025-Q1, 2025-S1, or 2025-01.
- Results return at most 100 rows per call, sorted with the newest time period first.
- Requests that span excessively broad portions of very large tables return an empty result.

### Pricing

$0.12 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/eu-dataset.json`](../../../catalog/models/economic-data/eu-dataset.json) · Store page: https://www.sandbase.ai/model/economic-data/eu-dataset
