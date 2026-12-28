# DataForSEO Bing Organic Search API: pricing, parameters and code examples

`dataforseo/v3/serp/bing/organic/live/advanced` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fserp%2Fbing%2Forganic%2Flive%2Fadvanced#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Returns real-time organic search engine results pages from Bing with advanced item data. Provides detailed ranking elements and structured SERP positions for organic listings.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.002**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fserp%2Fbing%2Forganic%2Flive%2Fadvanced#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fserp%2Fbing%2Forganic%2Flive%2Fadvanced#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/serp/bing/organic/live/advanced", "keyword": "running shoes", "location_code": 2840, "language_code": "en"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/serp/bing/organic/live/advanced', {'keyword': 'running shoes', 'location_code': 2840, 'language_code': 'en'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/serp/bing/organic/live/advanced", {
  "keyword": "running shoes",
  "location_code": 2840,
  "language_code": "en"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/serp/bing/organic/live/advanced", sandbase.Params{
		"keyword": "running shoes",
		"location_code": 2840,
		"language_code": "en",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/serp/bing/organic/live/advanced` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search query.  |
| `language_code` | string |  | Language code, e.g. "en".  |
| `location_code` | integer |  | Location code, e.g. 2840 for the United States.  |

## Details

Retrieve advanced organic search results directly from Bing. This endpoint provides real-time SERP data and detailed ranking positions for organic listings.

### Use cases

- Analyze organic search engine rankings on Bing.
- Monitor competitor visibility across Bing search results.
- Track position changes for search terms over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/serp/bing/organic/live/advanced" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "running shoes", "location_code": 2840, "language_code": "en"}'
```

### Parameters

The JSON body is forwarded to the upstream endpoint (one task per call). Fields used above:

| Name | Description |
|---|---|
| `keyword` | Search query. |
| `location_code` | Location code, e.g. 2840 for the United States. |
| `language_code` | Language code, e.g. "en". |

### Pricing

Billed at the actual cost of each call, about $0.002 for the request above. The cost grows with the number of rows, targets or pages a call returns. `depth` sets how many result pages are fetched. Extra crawled pages, pixel rankings, async AI overview, People Also Ask clicks and search operators (site:, intitle: ...) are not supported. Failed calls are not charged. Searches with no results are billed at their actual cost.

### Related APIs

- [DataForSEO Backlinks Anchors](/apis/dataforseo/v3/backlinks/anchors/live): Returns anchor text distribution metrics for backlinks pointing to a target website or page.
- [DataForSEO Backlinks List](/apis/dataforseo/v3/backlinks/backlinks/live): Returns a list of external backlinks pointing to a specified target domain or webpage.
- [DataForSEO Backlinks Bulk Ranks](/apis/dataforseo/v3/backlinks/bulk_ranks/live): Returns rank metrics for multiple domains or pages in bulk.

---
Machine-readable: [`catalog/models/dataforseo/v3/serp/bing/organic/live/advanced.json`](../../../../../../../../catalog/models/dataforseo/v3/serp/bing/organic/live/advanced.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/serp/bing/organic/live/advanced
