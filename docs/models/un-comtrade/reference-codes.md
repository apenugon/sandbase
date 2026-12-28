# UN Comtrade Reference Codes API: pricing, parameters and code examples

`un-comtrade/reference-codes` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/un-comtrade.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=un-comtrade%2Freference-codes#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Resolve a country or product name to the numeric/HS code the other functions need (China -> 156, 'static converters' -> 850440), or list the valid flow, customs or transport codes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=un-comtrade%2Freference-codes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=un-comtrade%2Freference-codes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/reference-codes", "table": "Reporters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/reference-codes', {'table': 'Reporters'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("un-comtrade/reference-codes", {
  "table": "Reporters"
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
	result, err := c.Run(ctx, "un-comtrade/reference-codes", sandbase.Params{
		"table": "Reporters",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/un-comtrade/reference-codes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum rows returned after filtering (HS has 8262 rows).  |
| `query` | string |  | Keep rows whose id or text contains this (case-insensitive).  |
| `table` | string | yes | Table name as listed above (case-sensitive, as the file is named). Pattern: ^[A-Za-z0-9]{1,32}$.  |

## Details

This API retrieves reference code tables from UN Comtrade, covering entities such as reporting countries, partner areas, Harmonized System (HS) product classifications, trade flows, and transport modes. It requires a specific table name and supports optional text filtering and row limits. The returned records provide the standardized numeric and string identifiers needed to query trade data endpoints.

### Use cases

- Look up standard UN country codes (such as mapping China to 156) before querying [Trade Data](/apis/un-comtrade/trade-data).
- Search for specific commodity keywords to find corresponding 6-digit Harmonized System (HS) classification codes.
- Retrieve the full list of valid trade flow and regime codes used in trade reporting.
- Validate custom or mode-of-transport reference codes against official UN standards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/reference-codes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"table": "Reporters"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum rows returned after filtering (HS has 8262 rows). |
| `query` | string | No | Keep rows whose id or text contains this (case-insensitive). |
| `table` | string | Yes | Table name as listed above (case-sensitive, as the file is named). Pattern: ^[A-Za-z0-9]{1,32}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "codes": [
    {
      "entryEffectiveDate": "1900-01-01T00:00:00",
      "id": "4",
      "isGroup": false,
      "reporterCode": 4,
      "reporterCodeIsoAlpha2": "AF",
      "reporterCodeIsoAlpha3": "AFG",
      "reporterDesc": "Afghanistan",
      "reporterNote": "Afghanistan",
      "text": "Afghanistan"
    }
  ],
  "count": 200,
  "matched": 256,
  "observed_at_ms": 1797167779147,
  "query": null,
  "source_url": "https://comtradeapi.un.org/files/v1/app/reference/Reporters.json",
  "table": "Reporters",
  "total": 256
}
```

### Response fields

| Field | Meaning |
|---|---|
| `codes[]` | An array of reference code objects matching the requested table and query filter. |
| `codes[].id` | The unique reference identifier for the entry as a string. |
| `codes[].text` | The standard label or descriptive name for the reference item. |
| `codes[].reporterCode` | The numeric country or area identifier used by UN Comtrade. |
| `codes[].reporterCodeIsoAlpha2` | The two-letter ISO 3166-1 alpha-2 country code. |
| `codes[].reporterCodeIsoAlpha3` | The three-letter ISO 3166-1 alpha-3 country code. |
| `count` | The number of records returned in the current response after applying limits. |
| `matched` | The total number of records matching the query filter before applying the limit. |
| `total` | The total number of entries available in the specified reference table. |

### Notes

- Table names are case-sensitive and must match standard table identifiers such as `Reporters`, `partnerAreas`, or `HS`.
- The optional `query` parameter performs a case-insensitive substring search across the `id` and `text` fields.
- Use the identifiers obtained from these tables to supply valid parameters to [Trade Data](/apis/un-comtrade/trade-data) and [Tariffline Data](/apis/un-comtrade/tariffline-data).
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/reference-codes.json`](../../../catalog/models/un-comtrade/reference-codes.json) · Store page: https://www.sandbase.ai/model/un-comtrade/reference-codes
