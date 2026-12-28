# DataForSEO OnPage Content Parsing API: pricing, parameters and code examples

`dataforseo/v3/on_page/content_parsing/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fon_page%2Fcontent_parsing%2Flive#inspect)

**Price:** about $0.00015 per call · **Modes:** sync

Parses and returns structured on-page content directly from a specified webpage URL. Inspect page elements, headings, text blocks, and page layout details for SEO analysis.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00015**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fon_page%2Fcontent_parsing%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fon_page%2Fcontent_parsing%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/on_page/content_parsing/live", "disable_cookie_popup": true, "enable_javascript": true, "markdown_view": true, "url": "https://static.sandbase.ai/examples/dc72bbe8-ff8a-43f6-a42a-a3161c329d91/input/fad85338-69fb-47a8-b4aa-2440d6455215.bin"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/on_page/content_parsing/live', {'disable_cookie_popup': True, 'enable_javascript': True, 'markdown_view': True, 'url': 'https://static.sandbase.ai/examples/dc72bbe8-ff8a-43f6-a42a-a3161c329d91/input/fad85338-69fb-47a8-b4aa-2440d6455215.bin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/on_page/content_parsing/live", {
  "disable_cookie_popup": true,
  "enable_javascript": true,
  "markdown_view": true,
  "url": "https://static.sandbase.ai/examples/dc72bbe8-ff8a-43f6-a42a-a3161c329d91/input/fad85338-69fb-47a8-b4aa-2440d6455215.bin"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/on_page/content_parsing/live", sandbase.Params{
		"disable_cookie_popup": true,
		"enable_javascript": true,
		"markdown_view": true,
		"url": "https://static.sandbase.ai/examples/dc72bbe8-ff8a-43f6-a42a-a3161c329d91/input/fad85338-69fb-47a8-b4aa-2440d6455215.bin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/on_page/content_parsing/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Page URL.  |

## Details

Parses structured content elements directly from a target webpage. Useful for auditing on-page text, headings, and structure.

### Use cases

- Analyze on-page text and heading structures for SEO audits.
- Extract raw page content elements for natural language processing.
- Inspect content layout and metadata directly from target URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/on_page/content_parsing/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.python.org/"}'
```

### Parameters

The JSON body is forwarded to the upstream endpoint (one task per call). Fields used above:

| Name | Description |
|---|---|
| `url` | Page URL. |

### Pricing

Billed at the actual cost of each call, about $0.00015 for the request above. The cost grows with the number of rows, targets or pages a call returns. Failed calls are not charged. Searches with no results are billed at their actual cost.

### Related APIs

- [DataForSEO Backlinks Anchors](/apis/dataforseo/v3/backlinks/anchors/live): Returns anchor text distribution metrics for backlinks pointing to a target website or page.
- [DataForSEO Backlinks List](/apis/dataforseo/v3/backlinks/backlinks/live): Returns a list of external backlinks pointing to a specified target domain or webpage.
- [DataForSEO Backlinks Bulk Ranks](/apis/dataforseo/v3/backlinks/bulk_ranks/live): Returns rank metrics for multiple domains or pages in bulk.

---
Machine-readable: [`catalog/models/dataforseo/v3/on_page/content_parsing/live.json`](../../../../../../catalog/models/dataforseo/v3/on_page/content_parsing/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/on_page/content_parsing/live
