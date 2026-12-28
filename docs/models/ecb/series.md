# ECB Series API: pricing, parameters and code examples

`ecb/series` · data API · European Central Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/european-central-bank.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ecb%2Fseries#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Euro area statistics from the ECB: €STR (EST B.EU000A2X2A25.WT), key ECB interest rates (FM B.U2.EUR.4F.KR.MRR_FR.LEV, DFR, MLFR), HICP inflation (ICP M.U2.N.000000.4.ANR), M3 (BSI M.U2.Y.V.M30.X.1.U2.2300.Z01.E), bank…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ecb%2Fseries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ecb%2Fseries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/series", "flow": "FM", "key": "B.U2.EUR.4F.KR.MRR_FR.LEV"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ecb/series', {'flow': 'FM', 'key': 'B.U2.EUR.4F.KR.MRR_FR.LEV'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ecb/series", {
  "flow": "FM",
  "key": "B.U2.EUR.4F.KR.MRR_FR.LEV"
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
	result, err := c.Run(ctx, "ecb/series", sandbase.Params{
		"flow": "FM",
		"key": "B.U2.EUR.4F.KR.MRR_FR.LEV",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ecb/series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `key` | string | yes | SDMX series key: one code per dimension in order, separated by '.'; join alternatives with '+'; leave a position empty for any code. Examples: EST B.EU000A2X2A25.WT (€STR), FM B.U2.EUR.4F.KR.MRR_FR.LEV (main…  |
| `flow` | string | yes | ECB dataflow id, e.g. EXR (exchange rates), EST (euro short-term rate), FM (financial markets incl. key policy rates), ICP (HICP inflation), BSI (monetary aggregates such as M3), MIR, YC. search_dataflows lists them.  |
| `last_n` | number |  | Only the last N observations of each series (within the range, when given). Without a range or last_n the full history is returned.  |
| `end_period` | string |  | End of the period range, inclusive. SDMX period: 2025, 2025-03, 2025-03-31, 2025-Q1, 2025-S1 or 2025-W09.  |
| `max_series` | number |  | Maximum series returned for a wildcard key; more is reported as partial with total_series.  |
| `start_period` | string |  | Start of the period range, inclusive. SDMX period: 2025, 2025-03, 2025-03-31, 2025-Q1, 2025-S1 or 2025-W09.  |

## Details

The ECB Series API retrieves official macroeconomic and financial time series directly from the European Central Bank. Requests require an ECB dataflow identifier and an SDMX series key, with optional filters for date ranges or observation counts. Responses include normalized time series observations alongside decoded dimensions, measurement units, and metadata attributes.

### Use cases

- Track historical changes in ECB key policy interest rates such as the main refinancing or deposit facility rates.
- Monitor official euro short-term rate (€STR) benchmarks and daily money market fixings.
- Analyze euro area macroeconomic indicators including Harmonised Index of Consumer Prices (HICP) inflation and M3 monetary aggregates.
- Extract sovereign yield curves and financial market benchmark time series for quantitative risk modeling.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ecb/series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"flow": "FM", "key": "B.U2.EUR.4F.KR.MRR_FR.LEV"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_period` | string | No | End of the period range, inclusive. SDMX period: 2025, 2025-03, 2025-03-31, 2025-Q1, 2025-S1 or 2025-W09. |
| `flow` | string | Yes | ECB dataflow id, e.g. EXR (exchange rates), EST (euro short-term rate), FM (financial markets incl. key policy rates), ICP (HICP inflation), BSI (monetary aggregates such as M3), MIR, YC. search_dataflows lists them. |
| `key` | string | Yes | SDMX series key: one code per dimension in order, separated by '.'; join alternatives with '+'; leave a position empty for any code. Examples: EST B.EU000A2X2A25.WT (€STR), FM B.U2.EUR.4F.KR.MRR_FR.LEV (main refinancing rate), FM B.U2.EUR.4F.KR.DFR.LEV (deposit facility rate), ICP M.U2.N.000000.4.ANR (euro area HICP annual rate), BSI M.U2.Y.V.M30.X.1.U2.2300.Z01.E (M3). search_dataflows with `flow` lists each dimension's codes. |
| `last_n` | number | No | Only the last N observations of each series (within the range, when given). Without a range or last_n the full history is returned. |
| `max_series` | number | No | Maximum series returned for a wildcard key; more is reported as partial with total_series. |
| `start_period` | string | No | Start of the period range, inclusive. SDMX period: 2025, 2025-03, 2025-03-31, 2025-Q1, 2025-S1 or 2025-W09. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: European Central Bank (ECB Data Portal)",
  "end_period": null,
  "flow": "FM",
  "flow_name": "Financial market data",
  "key": "B.U2.EUR.4F.KR.MRR_FR.LEV",
  "last_n": null,
  "observed_at_ms": 1797196903103,
  "series": [
    {
      "attributes": [
        {
          "code": null,
          "id": "TIME_FORMAT",
          "name": "Time format code",
          "value": "P1D"
        }
      ],
      "decimals": 7,
      "dimensions": [
        {
          "code": "B",
          "id": "FREQ",
          "label": "Daily - businessweek",
          "name": "Frequency"
        }
      ],
      "frequency": {
        "code": "B",
        "name": "Daily - businessweek"
      },
      "observation_count": 48,
      "observations": [
        {
          "date": "1999-01-01",
          "status": "A",
          "value": 3
        }
      ],
      "portal_url": "https://data.ecb.europa.eu/data/datasets/FM/FM.B.U2.EUR.4F.KR.MRR_FR.LEV",
      "series_key": "B.U2.EUR.4F.KR.MRR_FR.LEV",
      "title": "Main refinancing operations - fixed rate tenders (fixed rate) (date of changes) - Level",
      "title_complement": "Euro area (changing composition) - Key interest rate - Main refinancing operations - fixed rate tenders (fixed rate) (date of changes) - Level - Euro, provid...",
      "unit": {
        "code": "PCPA",
        "name": "Percent per annum"
      },
      "unit_multiplier": {
        "code": "0",
        "name": "Units"
      }
    }
  ],
  "series_count": 1,
  "source_url": "https://data-api.ecb.europa.eu/service/data/FM/B.U2.EUR.4F.KR.MRR_FR.LEV?format=jsondata",
  "start_period": null,
  "terms_url": "https://www.ecb.europa.eu/services/disclaimer/html/index.en.html",
  "total_series": 1,
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `flow` | The ECB dataflow identifier queried, such as 'FM' for financial market data. |
| `series[].series_key` | The full dot-delimited SDMX key identifying the specific time series. |
| `series[].title` | The human-readable description of the time series. |
| `series[].unit.name` | The unit of measurement for the observations, such as 'Percent per annum'. |
| `series[].dimensions[].label` | The decoded label for an individual series dimension, such as reference area or currency. |
| `series[].observations[].date` | The observation timestamp formatted as an SDMX date string (for example, YYYY-MM-DD). |
| `series[].observations[].value` | The recorded numeric value for the period, which may be null if missing. |
| `series[].observations[].status` | The observation status flag, such as 'A' for normal, verified values. |
| `truncated` | A boolean indicating if the returned series list was capped by the max_series limit. |

### Notes

- Series keys use dot-separated dimension codes where positions can be left blank as wildcards or joined with '+' for alternatives; valid codes can be discovered using [ecb/search-dataflows](/apis/ecb/search-dataflows).
- Date range parameters `start_period` and `end_period` accept SDMX periods including years (2025), months (2025-03), days (2025-03-31), quarters (2025-Q1), half-years (2025-S1), or weeks (2025-W09).
- When querying wildcards that match multiple series, use `max_series` to cap results and check `truncated` and `total_series` to detect partial responses.
- For dedicated euro currency conversions without building custom SDMX keys, consider using [ecb/fx-rates](/apis/ecb/fx-rates).
- Data comes from ECB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ecb/series.json`](../../../catalog/models/ecb/series.json) · Store page: https://www.sandbase.ai/model/ecb/series
