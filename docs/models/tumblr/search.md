# Tumblr Post Search API: pricing, parameters and code examples

`tumblr/search` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fsearch#inspect)

**Price:** $0.054–$0.54 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Tumblr posts by keyword with optional filtering by post format. Returns matching posts alongside a token for retrieving subsequent result pages.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.054 |
| limit=20 | 0.054 |
| limit=200 | 0.54 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.054 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/search", "keyword": "film photography"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/search', {'keyword': 'film photography'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tumblr/search", {
  "keyword": "film photography"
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
	result, err := c.Run(ctx, "tumblr/search", sandbase.Params{
		"keyword": "film photography",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tumblr/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Public post search term for search. The compatibility keyword input for tag actually queries by tag and cannot be treated as an identical search entry point.  |
| `post_type` | string |  | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Tumblr posts matching a given search term. Requests require a keyword and can optionally filter results by post formats such as photo, text, or video. Result sets paginate using page tokens passed between calls.

### Use cases

- Track discussions and public mentions of specific brand names or cultural topics.
- Collect visual art and photography entries filtered specifically to photo formats.
- Monitor user-shared video and audio content tagged with entertainment topics.
- Aggregate text entries and commentary for sentiment and topic analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "film photography"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Public post search term for search. The compatibility keyword input for tag actually queries by tag and cannot be treated as an identical search entry point. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `post_type` | string | No | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Notes

- The limit parameter accepts an integer from 1 to 200, defaulting to 20.
- Pagination requires passing next_page_token into page_token on subsequent calls with other parameters unchanged.
- Page tokens remain valid for 24 hours, and the final page of results contains no next token.
- The post_type parameter accepts only a single string value: any, text, photo, video, quote, link, or audio.

### Pricing

$0.054 per block of 20 rows: the default 20 rows cost $0.054, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/search.json`](../../../catalog/models/tumblr/search.json) · Store page: https://www.sandbase.ai/model/tumblr/search
