# WIPO Brand Database Get Coverage API: pricing, parameters and code examples

`wipo/get-coverage` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wipo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wipo%2Fget-coverage#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To list the office codes accepted by search_trademarks and see how fresh each collection is.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wipo%2Fget-coverage#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wipo%2Fget-coverage#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-coverage"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/get-coverage', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wipo/get-coverage", {});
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
	result, err := c.Run(ctx, "wipo/get-coverage", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wipo/get-coverage` with the body above minus `model`.

## Details

This endpoint returns coverage statistics and data freshness metrics for every intellectual property office in the WIPO Brand Database. It reports total record counts, historical date spans, and the latest sync date for each office. The endpoint requires no request parameters.

### Use cases

- Look up valid two-letter office codes before filtering queries in trademark search endpoints.
- Inspect how recently data was synchronized for a specific country or regional office.
- Determine the historical date range available for trademark records within a target jurisdiction.
- Audit the total volume of trademark records maintained across all supported offices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/get-coverage" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797150531986,
  "office_count": 90,
  "offices": [
    {
      "earliest": "1993-02-06",
      "latest": "2026-12-01",
      "office": "AE",
      "records": 331924,
      "updated": "2026-12-01"
    }
  ],
  "total_records": 78293078
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds representing when the coverage snapshot was generated. |
| `office_count` | Total number of distinct national and regional intellectual property offices in the database. |
| `total_records` | Total count of trademark records available across all covered offices. |
| `offices[]` | List of coverage details for each participating intellectual property office. |
| `offices[].office` | Two-letter regional or country code representing the intellectual property office (for example, AE or AL). |
| `offices[].records` | Total number of trademark records present in the database for this specific office. |
| `offices[].earliest` | Date of the earliest trademark filing or registration recorded for the office, formatted as YYYY-MM-DD. |
| `offices[].latest` | Date of the latest trademark record loaded for the office, formatted as YYYY-MM-DD. |
| `offices[].updated` | Date when the data collection for this office was last refreshed, formatted as YYYY-MM-DD. |

### Notes

- The request body and query string must be empty.
- Dates are formatted as ISO 8601 calendar dates (YYYY-MM-DD).
- The two-letter office codes returned in offices[].office can be used to restrict searches in [wipo/search-trademarks](/apis/wipo/search-trademarks).
- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/get-coverage.json`](../../../catalog/models/wipo/get-coverage.json) · Store page: https://www.sandbase.ai/model/wipo/get-coverage
