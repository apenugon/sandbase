# TikTok Web General Search API: pricing, parameters and code examples

`tiktok/web/general-search` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fweb%2Fgeneral-search#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns general TikTok search results matching a specified keyword. Supports pagination through offset and search ID parameters.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fgeneral-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fgeneral-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/web/general-search", "keyword": "openai"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/web/general-search', {'keyword': 'openai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/web/general-search", {
  "keyword": "openai"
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
	result, err := c.Run(ctx, "tiktok/web/general-search", sandbase.Params{
		"keyword": "openai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/web/general-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | integer |  | Page cursor, 0 for the first request, need to provide for the second paging, generally the keyword of this value is offset or cursor. default `0` |
| `keyword` | string | yes | Search keyword  |
| `search_id` | string |  | Search id, empty for the first request, need to provide for the second paging, need to get it from the return response of the last request. default `""` |

## Details

Call this endpoint with a `keyword` to look up general search results across TikTok Web, using `offset` and `search_id` for subsequent page queries.

### Use cases

- Look up TikTok search listings for specific keywords.
- Retrieve user and content search cards across TikTok Web.
- Paginate through multi-category search results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/web/general-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "openai"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search keyword |
| `offset` | integer | No | Page cursor, 0 for the first request, need to provide for the second paging, generally the keyword of this value is offset or cursor. |
| `search_id` | string | No | Search id, empty for the first request, need to provide for the second paging, need to get it from the return response of the last request. |

### Example response

Real response for the request above, trimmed to the main fields. User names and long IDs are masked.

```json
{
  "data": [
    {
      "card_title": "Users",
      "type": 4,
      "common": {
        "doc_id_str": "1"
      }
    }
  ]
}
```

### Notes

- Set `offset` to 0 on initial requests, then pass subsequent cursor offsets for pagination.
- Leave `search_id` empty on the initial request and pass the returned identifier in subsequent calls.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok Video IDs from URLs (Batch)](/apis/tiktok/web/all-aweme-id): Resolves and extracts TikTok video IDs from a list of video URLs.
- [TikTok User Sec User ID Extractor](/apis/tiktok/web/all-sec-user-id): Returns a list of sec_user_id identifiers corresponding to TikTok user profile URLs.
- [TikTok Profile Unique IDs](/apis/tiktok/web/all-unique-id): Resolves a batch of TikTok user homepage links to retrieve their corresponding unique identifiers.

---
Machine-readable: [`catalog/models/tiktok/web/general-search.json`](../../../../catalog/models/tiktok/web/general-search.json) · Store page: https://www.sandbase.ai/model/tiktok/web/general-search
