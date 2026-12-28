# YouTube Post Comment Replies API: pricing, parameters and code examples

`youtube/web-v2/post-comment-replies` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/youtube.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fweb-v2%2Fpost-comment-replies#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns second-level comment replies for a YouTube post. Supports pagination using continuation tokens, along with optional country and language localization settings.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fpost-comment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fpost-comment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<continuation_token>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/web-v2/post-comment-replies", "continuation_token": "<continuation_token>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/web-v2/post-comment-replies', {'continuation_token': '<continuation_token>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/web-v2/post-comment-replies", {
  "continuation_token": "<continuation_token>"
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
	result, err := c.Run(ctx, "youtube/web-v2/post-comment-replies", sandbase.Params{
		"continuation_token": "<continuation_token>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/web-v2/post-comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `need_format` | boolean |  | Whether to format data, default `true`  |
| `country_code` | string |  | Country code, default `"US"`  |
| `language_code` | string |  | Language code, default `"zh-CN"`  |
| `continuation_token` | string | yes | Next page token (if more replies)  |

## Details

Retrieve second-level replies for a post comment using `continuation_token`. Optional parameters include `country_code`, `language_code`, and `need_format`.

### Use cases

- Display nested discussion threads under community post comments.
- Analyze conversation chains and follow-up viewer interactions.
- Paginate through reply threads for comprehensive sentiment monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/web-v2/post-comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"continuation_token": "<continuation_token>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation_token` | string | Yes | Next page token (if more replies) |
| `need_format` | boolean | No | Whether to format data, default `true` |
| `country_code` | string | No | Country code, default `"US"` |
| `language_code` | string | No | Language code, default `"zh-CN"` |

### Notes

- `continuation_token` is required to paginate through subsequent comment replies.
- `country_code` defaults to `"US"` and `language_code` defaults to `"zh-CN"`.
- `need_format` determines whether to format the data and defaults to `true`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [YouTube Channel Community Posts](/apis/youtube/web-v2/channel-community-posts): Returns community posts from a specific YouTube channel, including text content, polls, votes, and comment counts.
- [YouTube Channel Description](/apis/youtube/web-v2/channel-description): Returns YouTube channel details including subscriber counts, video totals, view counts, joined date, and social links.
- [YouTube Channel ID from URL](/apis/youtube/web-v2/channel-id): Resolves a YouTube channel URL to its canonical channel ID.

---
Machine-readable: [`catalog/models/youtube/web-v2/post-comment-replies.json`](../../../../catalog/models/youtube/web-v2/post-comment-replies.json) · Store page: https://www.sandbase.ai/model/youtube/web-v2/post-comment-replies
