# Particle Rankings Sources API: pricing, parameters and code examples

`particle/rankings-sources` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Frankings-sources#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to check which chart sources exist and how fresh the snapshot is.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Frankings-sources#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Frankings-sources#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-sources"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-sources', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/rankings-sources", {});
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
	result, err := c.Run(ctx, "particle/rankings-sources", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/rankings-sources` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the list of available chart sources and chart types alongside their current row counts and snapshot timestamps. It requires no mandatory parameters, though it accepts optional pagination parameters to limit results or retrieve subsequent pages.

### Use cases

- Verify which podcast chart providers and chart types are currently available in the dataset.
- Check the freshness of the latest chart data by inspecting the capture timestamp.
- Monitor total entry counts per chart source to estimate ingestion or processing workloads.
- Validate source and chart type parameters before querying specific ranking endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-sources" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "chart_type": "top_podcasts",
      "current_row_count": 1652565,
      "latest_captured_at": "2026-12-13T14:42:21.155317Z",
      "source": "apple"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of available ranking source configurations and their snapshot metrics. |
| `data[].chart_type` | The category or structure of the ranking chart, such as top_podcasts. |
| `data[].current_row_count` | The total number of ranking records present in the latest snapshot for this source and chart type. |
| `data[].latest_captured_at` | The ISO 8601 UTC timestamp indicating when the live snapshot was most recently captured. |
| `data[].source` | The platform or provider originating the ranking data, such as apple or spotify. |
| `has_more` | Boolean flag indicating whether more pages of results remain. |

### Notes

- Pagination is handled via the optional limit and cursor parameters; omit both to receive the initial set of records.
- Timestamps are formatted as ISO 8601 strings in UTC.
- Values found in source and chart_type can be passed as filter parameters into endpoints such as [particle/rankings-charts](/apis/particle/rankings-charts) and [particle/rankings-history](/apis/particle/rankings-history).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-sources.json`](../../../catalog/models/particle/rankings-sources.json) · Store page: https://www.sandbase.ai/model/particle/rankings-sources
