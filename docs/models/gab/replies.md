# Gab Post Replies API: pricing, parameters and code examples

`gab/replies` · data API · Gab · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/gab.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gab%2Freplies#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List replies to a specific Gab post using its URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gab%2Freplies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gab%2Freplies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/replies", "url": "https://gab.com/a/posts/116982017666460565"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gab/replies', {'url': 'https://gab.com/a/posts/116982017666460565'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gab/replies", {
  "url": "https://gab.com/a/posts/116982017666460565"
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
	result, err := c.Run(ctx, "gab/replies", sandbase.Params{
		"url": "https://gab.com/a/posts/116982017666460565",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gab/replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The full Gab post URL whose available conversation context should be read.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns replies to a designated Gab post, along with author details, interaction metrics, and media links. It takes a full post URL as its primary input. Optional pagination parameters allow browsing through longer discussion threads.

### Use cases

- Analyze audience feedback and discussion around specific Gab posts.
- Track engagement counts and like metrics across conversational threads.
- Collect public responses to news stories and announcements for sentiment analysis.
- Archive comments and attached media for research and compliance records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gab/replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://gab.com/a/posts/116982017666460565"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The full Gab post URL whose available conversation context should be read. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "replies",
  "count": 12,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "gab",
  "results": [
    {
      "author_name": "𝕊𝕠𝕧𝕖𝕣𝕖𝕚𝕘𝕟 𝕊𝕥𝕒𝕘",
      "author_username": "AnotherStag",
      "id": "116982063010716538",
      "like_count": 3,
      "media_urls": [
        "https://m3.gab.com/media_attachments/e6/a3/9c/e6a39ca5e5da06319638c50c2cb5fc55.gif"
      ],
      "platform": "gab",
      "posted_at": "2026-07-25T18:37:03.594000+00:00",
      "reply_count": 0,
      "repost_count": 0,
      "text": "@a\nSo tell me, Torba, Just WHY would we want to share OUR docs without compensation, to train your robot?\nYou already censor non-paying users of your site th...",
      "url": "https://gab.com/AnotherStag/posts/116982063010716538"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of replies included in the current response. |
| `next_page_token` | Cursor token for retrieving the next page of results, or null when on the last page. |
| `pagination.has_more` | Indicates whether additional reply pages exist. |
| `results[].author_name` | Display name of the user who posted the reply. |
| `results[].author_username` | Account handle of the user who posted the reply. |
| `results[].id` | Unique identifier of the reply post. |
| `results[].like_count` | Total number of likes received by the reply. |
| `results[].media_urls[]` | Web links to images, GIFs, or other media files attached to the reply. |
| `results[].posted_at` | UTC timestamp of when the reply was posted. |
| `results[].text` | Full text content of the reply. |

### Notes

- The url parameter must be a full Gab post link.
- Set limit between 1 and 100 to control the batch size, with 20 being the default.
- Pass next_page_token into page_token to fetch subsequent pages within its 24-hour validity window.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gab/replies.json`](../../../catalog/models/gab/replies.json) · Store page: https://www.sandbase.ai/model/gab/replies
