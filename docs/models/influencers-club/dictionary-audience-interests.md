# Influencers.club Dictionary Audience Interests API: pricing, parameters and code examples

`influencers-club/dictionary-audience-interests` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-audience-interests#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Audience Interests.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-interests#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-interests#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-interests"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-interests', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-audience-interests", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-audience-interests", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-interests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

This API returns a list of standardized audience interest categories available for creator and audience filtering. It accepts optional search and offset query parameters to find specific interest categories and handle pagination. Callers receive an array of interest objects without nested metadata.

### Use cases

- Populate audience interest filter dropdowns in influencer discovery platforms.
- Validate user-entered interest keywords against standardized taxonomy terms before searching.
- Search for specific interest niches like photography or fashion using keyword queries.
- Map third-party audience interest categories to the platform's recognized interest definitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-interests" \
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
    "name": "Camera & Photography"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].name` | The standardized display name of the audience interest category. |

### Notes

- The search parameter performs text matching on interest names.
- Pagination is controlled using the numeric offset parameter.
- When no parameters are provided, the API returns the initial list of audience interest categories.
- To look up brand-specific category classifications instead, see [influencers-club/dictionary-audience-brand-categories](/apis/influencers-club/dictionary-audience-brand-categories).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-interests.json`](../../../catalog/models/influencers-club/dictionary-audience-interests.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-interests
