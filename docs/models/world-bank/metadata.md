# World Bank Metadata API: pricing, parameters and code examples

`world-bank/metadata` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/world-bank.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=world-bank%2Fmetadata#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read the definition, license or methodology notes behind a series, or an economy's statistical profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=world-bank%2Fmetadata#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=world-bank%2Fmetadata#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/metadata", "concept": "series", "id": "BM.GSR.TOTL.CD", "source_id": "6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/metadata', {'concept': 'series', 'id': 'BM.GSR.TOTL.CD', 'source_id': '6'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("world-bank/metadata", {
  "concept": "series",
  "id": "BM.GSR.TOTL.CD",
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
	result, err := c.Run(ctx, "world-bank/metadata", sandbase.Params{
		"concept": "series",
		"id": "BM.GSR.TOTL.CD",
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

Same call via the path form: `POST /v1/api/world-bank/metadata` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Series code (NY.GDP.MKTP.CD) or economy code (BRA). Pattern: ^[A-Za-z0-9._-]+$.  |
| `concept` | string | yes | Which dimension the id belongs to.  |
| `source_id` | string | yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |

## Details

This API retrieves detailed metadata attributes for a specific series or economy within a World Bank database. It requires the dimension concept name, the target entity identifier, and the numeric source database identifier. The response provides methodology notes, definitions, aggregation rules, or statistical profiles associated with that entity.

### Use cases

- Look up the statistical aggregation methodology and definition for an indicator before running analytical models.
- Check the licensing rules and citation requirements associated with a specific indicator dataset.
- Retrieve an economy's national accounts base year and census years to evaluate data coverage.
- Display indicator descriptions and dataset names alongside metrics in reporting dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/metadata" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"concept": "series", "id": "BM.GSR.TOTL.CD", "source_id": "6"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `concept` | string | Yes | Which dimension the id belongs to. |
| `id` | string | Yes | Series code (NY.GDP.MKTP.CD) or economy code (BRA). Pattern: ^[A-Za-z0-9._-]+$. |
| `source_id` | string | Yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attributes": [
    {
      "id": "Aggregationmethod",
      "value": "Gap-filled total"
    }
  ],
  "concept": "Series",
  "id": "BM.GSR.TOTL.CD",
  "observed_at_ms": 1797196889827,
  "source_id": "6",
  "source_name": "International Debt Statistics",
  "source_url": "https://api.worldbank.org/v2/sources/6/series/BM.GSR.TOTL.CD/metadata?format=json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `concept` | The dimension type of the requested entity, such as Series or Country. |
| `id` | The unique code identifying the indicator series or economy. |
| `source_id` | The numeric identifier of the World Bank source database as a string. |
| `source_name` | The official name of the World Bank database containing the entity. |
| `source_url` | The upstream World Bank API URL used to fetch the metadata record. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the metadata record was fetched. |
| `attributes[].id` | The name or key of the metadata attribute, such as Aggregationmethod or IndicatorName. |
| `attributes[].value` | The textual description, definition, or value assigned to the metadata attribute. |

### Notes

- The `source_id` must be provided as a numeric string of up to 5 digits, matching database IDs found in [world-bank/sources](/apis/world-bank/sources).
- The `id` parameter accepts alphanumeric codes including dots, underscores, and hyphens (such as `BM.GSR.TOTL.CD` or `BRA`).
- To find valid concept dimensions for a database, use [world-bank/source-concepts](/apis/world-bank/source-concepts).
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/metadata.json`](../../../catalog/models/world-bank/metadata.json) · Store page: https://www.sandbase.ai/model/world-bank/metadata
