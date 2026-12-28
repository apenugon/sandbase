# PTT Post Comments API: pricing, parameters and code examples

`ptt/comments` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fcomments#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List comments on a specific PTT post in floor order. Filter entries by sentiment category or specific author username.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/comments", "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/comments', {'url': 'https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ptt/comments", {
  "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"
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
	result, err := c.Run(ctx, "ptt/comments", sandbase.Params{
		"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ptt/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows.  |
| `author_id` | string |  | Keep only this account's comments.  |
| `sentiment` | string |  | Keep one kind of comment: all (default), push, boo or arrow.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns comments from a single PTT post in chronological floor sequence, returning up to 50 items per page. It requires a PTT post URL and provides optional filters for comment sentiment and author ID. Subsequent pages are accessible by passing the next page token.

### Use cases

- Track community reactions and sentiment shifts across floor comments on a discussion thread.
- Isolate responses from a specific PTT user within long board discussions.
- Collect image links embedded within replies on a specific post.
- Audit negative feedback on announcements by filtering for boo comments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows. |
| `author_id` | string | No | Keep only this account's comments. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sentiment` | string | No | Keep one kind of comment: all (default), push, boo or arrow. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 50,
  "next_page_token": "pt1.yVKhG-w6u4yh10tAhzyNMO6_5cKvrLlywgLNaUOTuFZjvKWJEJ8fENogL4_lNXQc5ddQbX9eXoAJlc5QJm33XGg_RcO368ZWZyN7RYXcxYYQe5kKRy0sHd_YRb44g5rjdZa8gVKfkrCURfat9USzMUyBk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ptt",
  "results": [
    {
      "author_id": "TAKEZOU",
      "community_name": "Stock",
      "floor_number": 1,
      "is_creator": false,
      "platform": "ptt",
      "post_arrow_count": 50,
      "post_boo_count": 23,
      "post_id": "M.1797856924.A.D53",
      "post_like_count": 69,
      "posted_at_label": "12/21 20:43",
      "rank": 1,
      "sentiment": "push",
      "tag": "推",
      "text": "才50%嗎 不是99%嗎",
      "total_comments": 142,
      "total_count": 142
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination token required to fetch the next page of comments. |
| `results[].author_id` | The username of the comment author. |
| `results[].floor_number` | The chronological sequence number of the comment on the post. |
| `results[].sentiment` | The classification of the comment as push, boo, or arrow. |
| `results[].tag` | The character tag displayed on the post for the comment type. |
| `results[].text` | The text content of the comment. |
| `results[].image_urls[]` | Image links found within the comment text. |
| `results[].posted_at_label` | The date and time label recorded for the comment. |
| `results[].total_comments` | The total number of comments present on the post. |

### Notes

- Provide the full post link in the url parameter.
- Each page returns up to 50 comments; pass next_page_token into page_token to fetch subsequent entries.
- The sentiment parameter accepts all, push, boo, or arrow to restrict returned items.
- The last page of results omits the next_page_token field.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/comments.json`](../../../catalog/models/ptt/comments.json) · Store page: https://www.sandbase.ai/model/ptt/comments
