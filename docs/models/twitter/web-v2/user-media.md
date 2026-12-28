# Twitter User Media Timeline API: pricing, parameters and code examples

`twitter/web-v2/user-media` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/twitter.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fweb-v2%2Fuser-media#inspect)

**Price:** $0.02 per call · **Modes:** sync

Get photos and videos posted by a specific Twitter account using their username or user ID. Returns post metadata, media links, and dimensions with pagination support.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Fuser-media#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Fuser-media#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/web-v2/user-media", "screen_name": "elonmusk"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/web-v2/user-media', {'screen_name': 'elonmusk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/web-v2/user-media", {
  "screen_name": "elonmusk"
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
	result, err := c.Run(ctx, "twitter/web-v2/user-media", sandbase.Params{
		"screen_name": "elonmusk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/web-v2/user-media` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor  |
| `rest_id` | string |  | User rest ID  |
| `screen_name` | string |  | Screen name  |

## Details

This endpoint retrieves the media timeline for a designated user account, returning photos, video previews, and their associated tweets. It accepts either a numeric user ID or an account handle. Pagination cursors allow navigation through historical media items.

### Use cases

- Archive photos and graphics shared by an individual profile.
- Collect video assets posted by brand accounts for visual media monitoring.
- Download historical image uploads from a public creator profile.
- Inspect attachment dimensions and direct file URLs across a user's media posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/web-v2/user-media" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name": "elonmusk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rest_id` | string | No | User rest ID |
| `screen_name` | string | No | Screen name |
| `cursor` | string | No | Cursor |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "user": {
      "result": {
        "__typename": "User",
        "timeline": {
          "timeline": {
            "instructions": [
              {
                "type": "TimelineClearCache"
              }
            ],
            "metadata": {
              "scribeConfig": {
                "page": "media"
              }
            }
          }
        }
      }
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.entities.media[].media_url_https` | Direct HTTPS link to the hosted media file or preview image. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.entities.media[].expanded_url` | Full web address for the media attachment page on the platform. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.entities.media[].original_info.width` | Pixel width of the original unscaled media file. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.entities.media[].original_info.height` | Pixel height of the original unscaled media file. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.created_at` | Timestamp indicating when the tweet containing the media appeared. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.legacy.bookmark_count` | Total count of users who have saved this post to their bookmarks. |
| `data.user.result.timeline.timeline.instructions[].entries[].content.items[].item.itemContent.tweet_results.result.core.user_results.result.core.screen_name` | Username handle of the account that posted the media item. |

### Notes

- Provide either rest_id or screen_name; if both are present, rest_id takes precedence.
- The screen_name field accepts handles with or without an @ prefix.
- Pass the cursor token from the bottom of the previous result set into the cursor parameter to fetch the next page.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/web-v2/user-media.json`](../../../../catalog/models/twitter/web-v2/user-media.json) · Store page: https://www.sandbase.ai/model/twitter/web-v2/user-media
