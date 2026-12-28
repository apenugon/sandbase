# Influencers.club Dictionary Audience Brand Categories API: pricing, parameters and code examples

`influencers-club/dictionary-audience-brand-categories` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-audience-brand-categories#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Audience Brand Categories.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-brand-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-brand-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-brand-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-brand-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-audience-brand-categories", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-audience-brand-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-brand-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

This API returns a dictionary list of audience brand category names used for influencer audience segmentation. It accepts an optional string parameter to filter categories by name and an offset parameter to paginate through results. When called without parameters, it returns the default list of available category objects.

### Use cases

- Populate category selection filters in influencer discovery platforms.
- Map audience brand affinity classifications to internal marketing taxonomies.
- Provide autocomplete suggestions for audience category search inputs.
- Validate brand category parameters before submitting audience search queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-brand-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `search` | string | No | Search. |
| `offset` | number | No | Offset. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "name": "Electronics & Computers"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | The root JSON array containing audience brand category objects. |
| `[].name` | The audience brand category label, returned as a string. |

### Notes

- Pagination is controlled manually using the numeric `offset` parameter to skip a designated number of records.
- Search filtering is supported via the `search` string parameter to match category names.
- If no categories match the search criteria or the offset exceeds available results, the API returns an empty array.
- For individual brand lookups rather than broad categories, refer to [influencers-club/dictionary-audience-brand-names](/apis/influencers-club/dictionary-audience-brand-names).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-brand-categories.json`](../../../catalog/models/influencers-club/dictionary-audience-brand-categories.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-brand-categories
