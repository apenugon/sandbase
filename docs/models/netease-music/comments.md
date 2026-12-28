# NetEase Cloud Music Song Comments API: pricing, parameters and code examples

`netease-music/comments` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fcomments#inspect)

**Price:** $0.001–$0.02 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List comments, likes, and user details for any NetEase Cloud Music track using its song ID or URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=50 | 0.001 |
| limit=1000 | 0.02 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(1000.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/comments", "song_id": "186016"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/comments', {'song_id': '186016'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/comments", {
  "song_id": "186016"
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
	result, err := c.Run(ctx, "netease-music/comments", sandbase.Params{
		"song_id": "186016",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts track comments for the comments action. Supported values are hot (default), recommend, and time. Compatibility aliases latest and new map to time sorting. The value newest is unsupported and falls back to hot.…  |
| `limit` | integer |  | Rows to return, 1 to 1000 (default 50). Billed per block of 50 rows. default `50`; range 1–1000 |
| `song_id` | string | yes | Specifies the NetEase Cloud Music track ID for the comments action. Accepts either a numeric song ID or a URL containing song?id= or /song/ID. A playlist ID cannot be substituted for a song ID.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns comments, like counts, and author profile details for a specific track on NetEase Cloud Music. It requires a song ID or track URL, with optional sorting by popularity, recommendations, or chronological order. Each result item includes comment text, post timestamps, and reply statistics.

### Use cases

- Analyze listener sentiment and audience feedback on specific music tracks.
- Extract top-liked community comments for music reviews and content curation.
- Monitor audience engagement trends across old and recent song releases.
- Archive user discussions and listener reactions for music catalog analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"song_id": "186016"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `song_id` | string | Yes | Specifies the NetEase Cloud Music track ID for the comments action. Accepts either a numeric song ID or a URL containing song?id= or /song/ID. A playlist ID cannot be substituted for a song ID. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts track comments for the comments action. Supported values are hot (default), recommend, and time. Compatibility aliases latest and new map to time sorting. The value newest is unsupported and falls back to hot. Pinned top comments may still appear in results regardless of sort selection. |
| `limit` | integer | No | Rows to return, 1 to 1000 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 50,
  "next_page_token": "pt1.A9fg6eghht4rdip2HWxuLWNMZb9A0hW5M8TtrDduCavn2rtObIlkwmKeZUZh1atQEZ8Mhxwxa_wzyvrBcAgWyHVn51Ai68h1Gz2Rz4HBLcqxsXQKVaatI46Bfi4lYGUUMn-qwKNHWLV-SmJbIov7QuqaR...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "author_avatar_url": "http://p1.music.126.net/FwTFLzZFZOZO5WFL6-JRBg==/2755376139227068.jpg",
      "author_name": "蛋蛋是圆D",
      "id": "4956438",
      "is_hot": true,
      "is_reply": false,
      "like_count": 823335,
      "platform": "netease_music",
      "posted_at": "2014-10-17T07:22:54.252000+00:00",
      "reply_count": 14,
      "song_id": "186016",
      "song_name": "晴天（Sunny Day）",
      "text": "高一听的，那时候遇到了孩儿他妈，然后就这么幸福下来了",
      "url": "https://music.163.com/song?id=186016"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the comment. |
| `results[].author_name` | Username of the person who posted the comment. |
| `results[].author_avatar_url` | URL pointing to the author's profile image. |
| `results[].text` | Body text of the comment. |
| `results[].like_count` | Total number of likes received by the comment. |
| `results[].reply_count` | Total count of replies submitted under this comment. |
| `results[].is_hot` | Boolean flag indicating whether the comment is classified as a top trending comment. |
| `results[].posted_at` | Timestamp indicating when the comment was submitted. |
| `results[].song_name` | Name of the song the comment belongs to. |
| `next_page_token` | Token used to retrieve the subsequent page of comments. |

### Notes

- The song_id parameter accepts either a numeric ID or a track URL; playlist IDs are not supported.
- Certain responses may omit the song_name and reply_count fields.
- Pagination uses next_page_token, which expires after 24 hours.
- Sorting options include hot, recommend, and time, though pinned top comments may appear regardless of the chosen sort.

### Pricing

$0.001 per block of 50 rows: the default 50 rows cost $0.001, up to 1000 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/comments.json`](../../../catalog/models/netease-music/comments.json) · Store page: https://www.sandbase.ai/model/netease-music/comments
