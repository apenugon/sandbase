# Instagram Comment Replies (V2) API: pricing, parameters and code examples

`instagram/v2/comment-replies` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv2%2Fcomment-replies#inspect)

**Price:** $0.002 per call (free daily quota) · **Modes:** sync

Retrieves a paginated list of replies to an Instagram comment using the post URL or shortcode and the target comment ID.

## Pricing

- **$0.002 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fcomment-replies) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fcomment-replies)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v2/comment-replies", "code_or_url": "DRhvwVLAHAG", "comment_id": "18067775592012345"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v2/comment-replies', {'code_or_url': 'DRhvwVLAHAG', 'comment_id': '18067775592012345'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v2/comment-replies", {
  "code_or_url": "DRhvwVLAHAG",
  "comment_id": "18067775592012345"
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
	result, err := c.Run(ctx, "instagram/v2/comment-replies", sandbase.Params{
		"code_or_url": "DRhvwVLAHAG",
		"comment_id": "18067775592012345",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v2/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `comment_id` | string | yes | Comment ID  |
| `code_or_url` | string | yes | Post shortcode or full URL  |
| `pagination_token` | string |  | Pagination token from previous response  |

## Details

Retrieve threaded replies for a specific Instagram comment by providing `code_or_url` and `comment_id`. Use `pagination_token` to navigate through subsequent reply batches.

### Use cases

- Display conversation threads under specific Instagram comments.
- Track user responses and interactions on selected comments.
- Extract threaded replies for community moderation analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v2/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"code_or_url": "DRhvwVLAHAG", "comment_id": "18067775592012345"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | Comment ID |
| `code_or_url` | string | Yes | Post shortcode or full URL |
| `pagination_token` | string | No | Pagination token from previous response |

### Notes

- Retrieve `comment_id` from the post comments endpoint first.
- Pass `pagination_token` from a previous response to paginate through replies.
- `code_or_url` accepts either an Instagram post shortcode or a full post URL.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Instagram General Search (V2)](/apis/instagram/v2/general-search): Returns Instagram search results matching a specified keyword, including media items, user profiles, and engagement statistics.
- [Instagram Hashtag Posts (V2)](/apis/instagram/v2/hashtag-posts): Returns posts associated with a specific hashtag.
- [Instagram Highlight Stories](/apis/instagram/v2/highlight-stories): Returns all stories contained within a specific Instagram highlight using its unique identifier.

---
Machine-readable: [`catalog/models/instagram/v2/comment-replies.json`](../../../../catalog/models/instagram/v2/comment-replies.json) · Store page: https://www.sandbase.ai/model/instagram/v2/comment-replies
