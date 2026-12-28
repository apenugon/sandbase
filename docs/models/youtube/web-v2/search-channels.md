# YouTube Channel Search API: pricing, parameters and code examples

`youtube/web-v2/search-channels` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/youtube.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fweb-v2%2Fsearch-channels#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Searches YouTube channels by query terms and returns channel listings. Supports paginated results using continuation tokens and optional data formatting.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fsearch-channels) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fsearch-channels)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fsearch-channels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fsearch-channels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/web-v2/search-channels", "keyword": "Rick Astley"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/web-v2/search-channels', {'keyword': 'Rick Astley'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/web-v2/search-channels", {
  "keyword": "Rick Astley"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "youtube/web-v2/search-channels", sandbase.Params{
		"keyword": "Rick Astley",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/web-v2/search-channels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` |  |  | Search keyword (required for first request)  |
| `need_format` | boolean |  | Whether to format data (default true) default `true` |
| `continuation_token` | string |  | Pagination token (optional, for next page)  |

## Details

Query YouTube channels matching a specific `keyword`. Use `continuation_token` to retrieve subsequent pages of results.

### Use cases

- Discover YouTube channels matching specific keywords or brand names.
- Gather channel search results for creator discovery workflows.
- Page through multi-page channel query listings using continuation tokens.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/web-v2/search-channels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Rick Astley"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search keyword (required for first request) |
| `need_format` | boolean | No | Whether to format data (default true) |
| `continuation_token` | string | No | Pagination token (optional, for next page) |

### Notes

- `keyword` is required for the initial request.
- Use `continuation_token` to fetch the next page of search results.
- `need_format` defaults to true to format returned data.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [YouTube Channel Community Posts](/apis/youtube/web-v2/channel-community-posts): Returns community posts from a specific YouTube channel, including text content, polls, votes, and comment counts.
- [YouTube Channel Description](/apis/youtube/web-v2/channel-description): Returns YouTube channel details including subscriber counts, video totals, view counts, joined date, and social links.
- [YouTube Channel ID from URL](/apis/youtube/web-v2/channel-id): Resolves a YouTube channel URL to its canonical channel ID.

---
Machine-readable: [`catalog/models/youtube/web-v2/search-channels.json`](../../../../catalog/models/youtube/web-v2/search-channels.json) · Store page: https://www.sandbase.ai/model/youtube/web-v2/search-channels
