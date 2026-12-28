# Pinterest Advertiser Search API: pricing, parameters and code examples

`pinterest/advertiser-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fadvertiser-search#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Search for Pinterest advertisers by name prefix and retrieve matching account names with their search ranks.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fadvertiser-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fadvertiser-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/advertiser-search", "keyword": "nike"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/advertiser-search', {'keyword': 'nike'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/advertiser-search", {
  "keyword": "nike"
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
	result, err := c.Run(ctx, "pinterest/advertiser-search", sandbase.Params{
		"keyword": "nike",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/advertiser-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | The first letters of an advertiser's name (case-insensitive, up to 100 characters). Pass a returned name as the advertiser of ads.  |

## Details

This API returns a list of Pinterest advertisers matching a query keyword. It requires the beginning characters of an advertiser's name to match active profiles. The returned names can be used to locate specific brand advertisements on Pinterest.

### Use cases

- Auto-complete brand names when querying Pinterest advertising data.
- Identify exact advertiser account names prior to retrieving ad campaign details.
- Discover competing brands actively advertising on Pinterest.
- Validate advertiser presence and ranking for brand monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/advertiser-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "nike"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The first letters of an advertiser's name (case-insensitive, up to 100 characters). Pass a returned name as the advertiser of ads. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "advertiser_search",
  "count": 18,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:33+00:00",
      "name": "Nike",
      "platform": "pinterest",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific search action executed by the endpoint. |
| `count` | The total number of matching advertiser records returned. |
| `platform` | The target social media platform for the query. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the result was captured. |
| `results[].name` | The verified name of the advertiser account. |
| `results[].platform` | The platform where the advertiser account exists. |
| `results[].rank` | The numerical order of relevance for the advertiser result. |

### Notes

- The keyword parameter is case-insensitive and supports up to 100 characters.
- The results list is empty if no advertisers match the provided prefix.
- Advertiser names returned in the response can be passed into ads query endpoints.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/advertiser-search.json`](../../../catalog/models/pinterest/advertiser-search.json) · Store page: https://www.sandbase.ai/model/pinterest/advertiser-search
