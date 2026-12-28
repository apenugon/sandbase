# Upspring Advertisers Request API: pricing, parameters and code examples

`upspring/advertisers-request` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upspring.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-request#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then poll advertisers/brief.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fadvertisers-request#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fadvertisers-request#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-request", "id": "101077004856501"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-request', {'id': '101077004856501'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upspring/advertisers-request", {
  "id": "101077004856501"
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
	result, err := c.Run(ctx, "upspring/advertisers-request", sandbase.Params{
		"id": "101077004856501",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upspring/advertisers-request` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |

## Details

This API triggers data ingestion for an advertiser using their Facebook page ID. It returns status information indicating whether the profile is already available or currently being collected. Use this endpoint when an advertiser ID is known but brief or breakdown data is not yet found.

### Use cases

- Queueing a brand profile for ingestion after a search fails to locate an existing brief record.
- Checking if an advertiser ID is already indexed and ready for analytical queries.
- Triggering profile processing for an advertiser ID identified within an ad creative payload.
- Confirming profile availability before scheduling downstream batch retrieval workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-request" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "101077004856501"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "id": "101077004856501",
    "status": "ready"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | The root object containing the advertiser request status and metadata. |
| `data.id` | The advertiser identifier, represented as the brand's Facebook page ID string. |
| `data.status` | The fulfillment status of the advertiser, returning 'ready' if already present or 'pending' if being processed. |

### Notes

- Requires an `id` string matching an advertiser's Facebook page ID, which can be retrieved from [upspring/advertisers-search](/apis/upspring/advertisers-search) or [upspring/advertisers-by-domain](/apis/upspring/advertisers-by-domain).
- Calls are idempotent, but requesting an advertiser that has not been indexed previously consumes one unit of your daily sourcing limit.
- If the response status is 'pending', poll [upspring/advertisers-brief](/apis/upspring/advertisers-brief) until data collection completes.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-request.json`](../../../catalog/models/upspring/advertisers-request.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-request
