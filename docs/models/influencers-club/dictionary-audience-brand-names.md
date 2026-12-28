# Influencers.club Dictionary Audience Brand Names API: pricing, parameters and code examples

`influencers-club/dictionary-audience-brand-names` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-audience-brand-names#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Audience Brand Names.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-brand-names#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-brand-names#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-brand-names"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-brand-names', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-audience-brand-names", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-audience-brand-names", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-brand-names` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

This API returns a list of brand names recognized by the platform for audience affinity and demographic targeting. It accepts an optional search string to filter brand names by keyword and an optional numeric offset for pagination. When called with an empty request body, it returns the default set of audience brand entries.

### Use cases

- Populate brand name autocomplete suggestions in audience demographic filter interfaces.
- Normalize user-submitted brand keywords against supported platform audience brand names.
- Look up supported brand targets before configuring creator discovery queries.
- Page through the complete directory of audience brand names using offset increments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-brand-names" \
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
    "name": "Apple"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Root array containing matching audience brand objects. |
| `[].name` | The recognized name of the brand represented as a string. |

### Notes

- The search parameter accepts a string query to filter brands by keyword, and offset accepts a number for explicit pagination.
- The endpoint returns an empty array when no brand names match the search query or when the offset exceeds total available records.
- For related brand taxonomies, see [influencers-club/dictionary-audience-brand-categories](/apis/influencers-club/dictionary-audience-brand-categories) or general creator brand references via [influencers-club/dictionary-brands](/apis/influencers-club/dictionary-brands).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-brand-names.json`](../../../catalog/models/influencers-club/dictionary-audience-brand-names.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-brand-names
