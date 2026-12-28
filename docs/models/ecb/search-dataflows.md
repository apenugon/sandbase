# ECB Search Dataflows API: pricing, parameters and code examples

`ecb/search-dataflows` · data API · European Central Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/european-central-bank.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ecb%2Fsearch-dataflows#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ecb%2Fsearch-dataflows#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ecb%2Fsearch-dataflows#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/search-dataflows"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ecb/search-dataflows', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ecb/search-dataflows", {});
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
	result, err := c.Run(ctx, "ecb/search-dataflows", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ecb/search-dataflows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `key` | string |  | With flow: a partial key that narrows the description, e.g. D..EUR.SP00.A for daily euro reference rates.  |
| `flow` | string |  | Describe this dataflow instead of listing: its dimensions in key order with the codes that currently carry data, so a series key can be built.  |
| `query` | string |  | Case-insensitive words that must all appear in the dataflow id, name or description, e.g. "exchange", "interest rate", "HICP". Empty lists all ECB dataflows.  |
| `max_codes` | number |  | With flow: maximum codes listed per dimension.  |
| `code_query` | string |  | With flow: keep only codes whose id or name contains this text, e.g. "dollar".  |

## Details

This API lists and searches European Central Bank (ECB) dataflows or returns the dimension structure and valid codes for a specific dataflow. It accepts search keywords to filter datasets, or a dataflow identifier with optional partial keys and code filters to inspect dimension schemas. All input parameters are optional; sending an empty request lists all available dataflows.

### Use cases

- Locate the dataflow identifier that corresponds to a specific topic like exchange rates, interest rates, or inflation.
- Inspect dimension codes and ordering for a specific flow to construct a valid series key before requesting time series data.
- Filter allowed dimension values by text, such as finding the currency code for the US dollar within exchange rate dimensions.
- Check direct ECB portal URLs and structural metadata for all registered ECB statistical datasets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ecb/search-dataflows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code_query` | string | No | With flow: keep only codes whose id or name contains this text, e.g. "dollar". |
| `flow` | string | No | Describe this dataflow instead of listing: its dimensions in key order with the codes that currently carry data, so a series key can be built. |
| `key` | string | No | With flow: a partial key that narrows the description, e.g. D..EUR.SP00.A for daily euro reference rates. |
| `max_codes` | number | No | With flow: maximum codes listed per dimension. |
| `query` | string | No | Case-insensitive words that must all appear in the dataflow id, name or description, e.g. "exchange", "interest rate", "HICP". Empty lists all ECB dataflows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: European Central Bank (ECB Data Portal)",
  "dataflows": [
    {
      "agency": "ECB",
      "description": null,
      "id": "AGR",
      "name": "AGR",
      "portal_url": "https://data.ecb.europa.eu/data/datasets/AGR",
      "structure_id": "ECB_BCS1",
      "version": "1.0"
    }
  ],
  "match_count": 106,
  "mode": "list",
  "observed_at_ms": 1797196901479,
  "query": "",
  "source_url": "https://data-api.ecb.europa.eu/service/dataflow/ECB",
  "structure": null,
  "terms_url": "https://www.ecb.europa.eu/services/disclaimer/html/index.en.html",
  "total_dataflows": 106
}
```

### Response fields

| Field | Meaning |
|---|---|
| `attribution` | Attribution statement naming the source provider. |
| `dataflows[].id` | Identifier code for the dataflow, such as 'AGR' or 'BKN'. |
| `dataflows[].name` | Display name or title of the dataflow. |
| `dataflows[].description` | Text description explaining the scope of the dataflow, or null if unprovided. |
| `dataflows[].portal_url` | Direct URL to view the dataset on the ECB Data Portal. |
| `dataflows[].structure_id` | Underlying data structure definition identifier associated with the dataflow. |
| `match_count` | Total number of dataflows matching the search criteria. |
| `mode` | Current output mode, such as 'list' when browsing dataflows. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the catalog response was generated. |
| `total_dataflows` | Total count of all dataflows registered in the ECB catalog. |

### Notes

- Provide the `flow` parameter to switch from browsing the dataflow catalog to inspecting dimension keys and valid codes for that specific dataflow.
- When inspecting a flow, use `key` (such as `D..EUR.SP00.A`) to narrow down available codes to a specific series structure, which can then be fetched via [ecb/series](/apis/ecb/series).
- Keywords provided in `query` are case-insensitive and require all space-separated terms to match within a dataflow's ID, name, or description.
- Data comes from ECB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ecb/search-dataflows.json`](../../../catalog/models/ecb/search-dataflows.json) · Store page: https://www.sandbase.ai/model/ecb/search-dataflows
