# Customs Trade Importers API: pricing, parameters and code examples

`tendata/trade/importers` · data API · Tendata · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tendata.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fimporters#inspect)

**Price:** variable (reference: $0.019) · **Modes:** async

Rank importers that match a customs trade query (HS code, product, countries, ports, date window), with aggregated weight, USD value and shipment count per importer.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.019**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tendata%2Ftrade%2Fimporters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tendata%2Ftrade%2Fimporters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tendata/trade/importers", "catalog": "imports", "endDate": "2025-12-31", "pageNo": 1, "pageSize": 3, "startDate": "2025-01-01"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tendata/trade/importers', {'catalog': 'imports', 'endDate': '2025-12-31', 'pageNo': 1, 'pageSize': 3, 'startDate': '2025-01-01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tendata/trade/importers", {
  "catalog": "imports",
  "endDate": "2025-12-31",
  "pageNo": 1,
  "pageSize": 3,
  "startDate": "2025-01-01"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tendata/trade/importers", sandbase.Params{
		"catalog": "imports",
		"endDate": "2025-12-31",
		"pageNo": 1,
		"pageSize": 3,
		"startDate": "2025-01-01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/tendata/trade/importers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `hsCode` | string |  | Customs HS code, 4+ digits (e.g. '630492'). A 2-digit chapter code works only combined with productDesc or a company name.  |
| `pageNo` | integer | yes | Page number, starting at 1. range 1–9007199254740991 |
| `weight` | array |  | Weight range in kilograms, as [min, max].  |
| `catalog` | string | yes | Data-source side: customs import records or export records. one of: `imports`, `exports` |
| `endDate` | string | yes | Query window end, YYYY-MM-DD.  |
| `exporter` | string |  | Exporter company name (min 2 chars). Drop company suffixes and special characters for better matching.  |
| `importer` | string |  | Importer company name (min 2 chars). Drop company suffixes and special characters for better matching.  |
| `pageSize` | integer | yes | Rows per page (1-20). Each returned row is billed, so this caps the cost of one call. range 1–20 |
| `quantity` | array |  | Quantity range, as [min, max].  |
| `sumOfUSD` | array |  | Total USD value range, as [min, max].  |
| `sortField` | string |  | Ranking key; defaults to the vendor's relevance order. one of: `weight`, `sumOfUSD`, `tradeCount` |
| `sortOrder` | string |  | Ranking direction. one of: `ASC`, `DESC` |
| `startDate` | string | yes | Query window start, YYYY-MM-DD. The window may span at most three years.  |
| `searchMode` | string |  | Set to FUZZY_SINGLE for single-keyword fuzzy matching; omit for the default smart search.  |
| `productDesc` | string |  | Product description keywords; separate multiple keywords with semicolons (e.g. 'electronics; home appliance').  |
| `quantityUnit` | string |  | Quantity unit filter (e.g. 'PCS', 'PKG').  |
| `portOfArrival` | string |  | Arrival port name.  |
| `transportType` | string |  | Transport mode (e.g. sea, air, road).  |
| `containProducer` | boolean |  | Include producer companies (available on Russia/Kazakhstan sources).  |
| `portOfDeparture` | string |  | Departure port name.  |
| `filterBlankFields` | array |  | Drop records whose named party is blank (e.g. ["importer"]).  |
| `optimizationModel` | boolean |  | Prefer the vendor's optimized data sources.  |
| `weightUnitPriceUSD` | array |  | USD unit price per kilogram range, as [min, max].  |
| `countryOfOriginCode` | string |  | Origin country ISO3 code(s), semicolon-separated (e.g. 'CHN;USA').  |
| `filterLogisticFields` | array |  | Drop records whose named party is a logistics company (e.g. ["exporter"]). Buyers have reported forwarders still being returned, so screen party names yourself.  |
| `quantityUnitPriceUSD` | array |  | USD unit price per quantity range, as [min, max].  |
| `countryOfDestinationCode` | string |  | Destination country ISO3 code(s), semicolon-separated (e.g. 'USA;CHN').  |

## Details

Rank importers that match a customs trade query (HS code, product, countries, ports, date window), with aggregated weight, USD value and shipment count per importer.

### Pricing

- Inspect reference unit price: $0.019 USD per result.
- Final settlement uses the provider-reported actual cost after strict validation; the reference price is not used to infer the final charge.

---
Machine-readable: [`catalog/models/tendata/trade/importers.json`](../../../../catalog/models/tendata/trade/importers.json) · Store page: https://www.sandbase.ai/model/tendata/trade/importers
