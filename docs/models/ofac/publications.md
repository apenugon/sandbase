# OFAC Sanctions Publications API: pricing, parameters and code examples

`ofac/publications` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ofac.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ofac%2Fpublications#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Track when OFAC published list changes, or find the publication id of a change to fetch its delta.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Fpublications#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Fpublications#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/publications", "year": 1994}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/publications', {'year': 1994})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ofac/publications", {
  "year": 1994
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
	result, err := c.Run(ctx, "ofac/publications", sandbase.Params{
		"year": 1994,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ofac/publications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number | yes | Year.  |

## Details

The OFAC Sanctions Publications API retrieves the publication history of OFAC sanctions list updates for a designated calendar year. It returns a chronological list of publication IDs, publication timestamps, and delta file URLs. The only required input parameter is a numeric year.

### Use cases

- Audit the frequency and historical timing of OFAC sanctions list updates over a given calendar year.
- Obtain specific publication IDs needed to fetch change delta files from the source service.
- Verify whether any sanctions list updates were issued during a specific year.
- Monitor upstream publishing cadence to synchronize internal compliance pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/publications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"year": 1994}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `year` | number | Yes | Year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797196988430,
  "publications": [],
  "source_url": "https://sanctionslistservice.ofac.treas.gov/changes/history/1994",
  "year": 1994
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the service fetched this publication data. |
| `publications` | Array of publication records published during the requested year, ordered newest first. |
| `source_url` | Direct URL of the upstream Sanctions List Service endpoint queried for this year's history. |
| `year` | The four-digit calendar year requested in the query. |

### Notes

- Years with no sanctions list releases return a successful 200 response with an empty `publications` array.
- Publication delta URLs point to temporary presigned S3 objects that expire after one hour and must be fetched immediately rather than stored.
- Timestamps reported within publications are naive US Eastern time strings without explicit timezone offsets.
- To look up the current operational status of the upstream registry, refer to [ofac/source-status](/apis/ofac/source-status).
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/publications.json`](../../../catalog/models/ofac/publications.json) · Store page: https://www.sandbase.ai/model/ofac/publications
