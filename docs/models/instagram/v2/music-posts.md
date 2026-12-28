# Instagram Music Posts (V2) API: pricing, parameters and code examples

`instagram/v2/music-posts` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv2%2Fmusic-posts#inspect)

**Price:** $0.002 per call · **Modes:** sync

Returns Instagram posts that use a specific audio track identified by its audio ID. Supports paginated results using a pagination token.

## Pricing

- **$0.002 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fmusic-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fmusic-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v2/music-posts", "audio_canonical_id": "564058920086577"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v2/music-posts', {'audio_canonical_id': '564058920086577'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v2/music-posts", {
  "audio_canonical_id": "564058920086577"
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
	result, err := c.Run(ctx, "instagram/v2/music-posts", sandbase.Params{
		"audio_canonical_id": "564058920086577",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v2/music-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pagination_token` | string |  | Pagination token from previous response  |
| `audio_canonical_id` | string | yes | Audio ID  |

## Details

Retrieve Instagram posts associated with a specific audio track using `audio_canonical_id`. Paginate through subsequent pages with `pagination_token`.

### Use cases

- Analyze posts featuring a specific audio track or sound.
- Track content trends around a particular piece of music.
- Discover creator content using selected Instagram audio tracks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v2/music-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"audio_canonical_id": "564058920086577"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `audio_canonical_id` | string | Yes | Audio ID |
| `pagination_token` | string | No | Pagination token from previous response |

### Notes

- Obtain the `audio_canonical_id` from post details.
- Pass `pagination_token` from a previous response to paginate through results.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Instagram Comment Replies (V2)](/apis/instagram/v2/comment-replies): Retrieves a paginated list of replies to an Instagram comment using the post URL or shortcode and the target comment ID.
- [Instagram General Search (V2)](/apis/instagram/v2/general-search): Returns Instagram search results matching a specified keyword, including media items, user profiles, and engagement statistics.
- [Instagram Hashtag Posts (V2)](/apis/instagram/v2/hashtag-posts): Returns posts associated with a specific hashtag.

---
Machine-readable: [`catalog/models/instagram/v2/music-posts.json`](../../../../catalog/models/instagram/v2/music-posts.json) · Store page: https://www.sandbase.ai/model/instagram/v2/music-posts
