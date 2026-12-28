# Influencers.club Dictionary Locations API: pricing, parameters and code examples

`influencers-club/dictionary-locations` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-locations#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Platform Locations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-locations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-locations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-locations", "platform": "instagram"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-locations', {'platform': 'instagram'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-locations", {
  "platform": "instagram"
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
	result, err := c.Run(ctx, "influencers-club/dictionary-locations", sandbase.Params{
		"platform": "instagram",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |
| `platform` | string | yes | Platform.  |

## Details

The Influencers.club Dictionary Locations API returns a list of supported geographical location names available for creator discovery and filtering on a given social platform. It requires the platform identifier as an input parameter and accepts optional text search and pagination arguments.

### Use cases

- Populating location selector menus and dropdowns in influencer discovery interfaces.
- Validating country and territory names prior to submitting creator search requests.
- Powering autocomplete suggestions for location-based search inputs.
- Aligning creator location filters alongside audience demographic filters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `search` | string | No | Search. |
| `offset` | number | No | Offset. |
| `limit` | number | No | Limit. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  "United States"
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | List of supported location strings available for creator filtering on the selected platform. |

### Notes

- Requests require the platform parameter (for example, instagram) and accept optional search, offset, and limit parameters.
- Pagination is explicit and must be controlled manually using offset and limit parameters.
- To look up locations applicable to follower demographics rather than creator profiles, query [influencers-club/dictionary-audience-locations](/apis/influencers-club/dictionary-audience-locations).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-locations.json`](../../../catalog/models/influencers-club/dictionary-locations.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-locations
