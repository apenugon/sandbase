# Baidu Tieba Post and Replies API: pricing, parameters and code examples

`tieba/comments` · data API · Baidu Tieba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-tieba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tieba%2Fcomments#inspect)

**Price:** $0.024063 per run in this example (actual price may vary) · **Modes:** sync

Retrieve content and floor-level replies from a Baidu Tieba thread using a post ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tieba/comments", "post_id": "10707741591"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tieba/comments', {'post_id': '10707741591'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tieba/comments", {
  "post_id": "10707741591"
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
	result, err := c.Run(ctx, "tieba/comments", sandbase.Params{
		"post_id": "10707741591",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tieba/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | Post number, such as 10707741591, or the post's tieba.baidu.com link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `author_only` | string |  | Pass true to get only what the original poster wrote.  |

## Details

This endpoint returns the original Baidu Tieba post and its floor comments, complete with text, image links, likes, and nested replies. It accepts a post ID or thread URL, with an optional filter to isolate posts from the original author. Results load up to 20 floors per request using token-based pagination.

### Use cases

- Archive community discussions and nested replies from technical or hobbyist forums.
- Extract original poster updates from serialized threads without reading third-party responses.
- Monitor public sentiment and reaction metrics on trending topics across individual thread floors.
- Collect text and image links from community support threads for offline analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tieba/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "10707741591"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | Post number, such as 10707741591, or the post's tieba.baidu.com link. |
| `author_only` | string | No | Pass true to get only what the original poster wrote. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 20,
  "next_page_token": "pt1.h4JSl6kcAyiv1gnKs4e12tojlyX2no5VZtcUFUhi_Cfu6E139APA9GeIa87KdzfuPpqN12WlkqXp4ZSXpqLGBMR7i1pQDv7OrIMEEVXznEUHDvDGq0cpFyHvzmf2JfpkeSDH8O1TOPP3YRATJTHeDpq03...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tieba",
  "results": [
    {
      "author_id": "2617429695",
      "author_name": "shyp15😷",
      "collected_at": "2026-12-27T16:45:39+08:00",
      "comment_id": "153507251029",
      "floor": 1,
      "image_urls": [],
      "is_author": true,
      "like_count": 326,
      "platform": "tieba",
      "post_id": "10707741591",
      "posted_at": "2026-05-11T20:01:08+08:00",
      "rank": 1,
      "replies": [],
      "reply_count": 0,
      "text": "图拉丁吧硬件公共互换平台、方便吧友互通有无，单开删封。",
      "total_count": 8681
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].floor` | Sequential floor number in the thread, starting at 1 for the original post. |
| `results[].text` | Body text of the post or floor comment. |
| `results[].author_name` | Username of the account that posted the floor or reply. |
| `results[].is_author` | Indicates whether this comment belongs to the original poster of the thread. |
| `results[].like_count` | Total count of likes received by the floor comment. |
| `results[].reply_count` | Total number of sub-replies nested directly under this floor. |
| `results[].replies[].content` | Text content of a nested reply within a floor. |
| `next_page_token` | Token to supply as page_token in the subsequent call to fetch the next set of floors. |

### Notes

- Input post_id accepts either a numeric thread identifier or a full tieba.baidu.com link.
- Each request returns up to 20 floors; pass next_page_token as page_token to advance, while keeping other parameters identical.
- Set author_only to true to retrieve floors posted exclusively by the thread starter.

### Pricing

$0.024063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tieba/comments.json`](../../../catalog/models/tieba/comments.json) · Store page: https://www.sandbase.ai/model/tieba/comments
