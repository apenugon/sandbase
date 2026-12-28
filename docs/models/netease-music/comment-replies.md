# NetEase Cloud Music Comment Replies API: pricing, parameters and code examples

`netease-music/comment-replies` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fcomment-replies#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List replies under a specific comment on a NetEase Cloud Music song using the song ID and comment ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/comment-replies", "comment_id": "5031795", "song_id": "347230"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/comment-replies', {'comment_id': '5031795', 'song_id': '347230'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/comment-replies", {
  "comment_id": "5031795",
  "song_id": "347230"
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
	result, err := c.Run(ctx, "netease-music/comment-replies", sandbase.Params{
		"comment_id": "5031795",
		"song_id": "347230",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `song_id` | string | yes | Number of the song the comment is on, such as 347230.  |
| `comment_id` | string | yes | Number of the comment, such as 5031795, from the comment_id of comments.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns paginated reply threads beneath a designated song comment on NetEase Cloud Music. Each item includes reply text, like counts, posting timestamps, and author metadata. Queries require both the song ID and the parent comment ID.

### Use cases

- Track user discussions beneath popular comments on trending songs.
- Analyze sentiment and reactions to top-voted feedback within music communities.
- Extract author metadata and timestamps from discussion threads for community research.
- Monitor follow-up remarks and debate around notable track reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "5031795", "song_id": "347230"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | Number of the comment, such as 5031795, from the comment_id of comments. |
| `song_id` | string | Yes | Number of the song the comment is on, such as 347230. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_replies",
  "count": 20,
  "next_page_token": "pt1.Hb7AbMXUtT6EDxuaK_-UOevlXAh-gXHpndp-0gM-0J8oea2oq-_dcCMUWz2IgRIi_XW_4mpCgnTArSWIeIk94aAF8kyFXrXVC0KQOMTdfqNh-blE3zOwRDLAnlBPU2yzzkKpxevGFrJWOclURyRXHBzTH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "author_avatar_url": "https://p2.music.126.net/SxW4UeF25-P4hYy3gMgYTg==/109951166594242518.jpg",
      "author_id": "1490997821",
      "author_name": "热敏电阻R",
      "collected_at": "2026-12-27T09:05:33+00:00",
      "comment_id": "1334833781",
      "is_hot": false,
      "like_count": 5847,
      "platform": "netease_music",
      "posted_at": "2018-12-22T14:08:38+00:00",
      "rank": 1,
      "reply_to_id": "5031795",
      "song_id": "347230",
      "text": "莫名想到鲁迅",
      "total_count": 75
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].comment_id` | Unique identifier for the reply. |
| `results[].reply_to_id` | Identifier of the parent comment receiving the reply. |
| `results[].text` | Text content of the reply. |
| `results[].like_count` | Total number of likes on the reply. |
| `results[].posted_at` | Timestamp indicating when the reply was posted in UTC. |
| `results[].author_name` | Display username of the commenter. |
| `results[].author_id` | User identifier of the commenter. |
| `next_page_token` | Token to pass into page_token on the next call to retrieve subsequent replies. |
| `pagination.has_more` | Boolean indicating if additional pages of replies exist. |

### Notes

- Each page returns up to 20 replies.
- Omit page_token on the initial call, then pass back next_page_token to retrieve subsequent pages.
- The final page sets pagination.has_more to false and leaves next_page_token unset.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/comment-replies.json`](../../../catalog/models/netease-music/comment-replies.json) · Store page: https://www.sandbase.ai/model/netease-music/comment-replies
