# Gab User Timeline Posts API: pricing, parameters and code examples

`gab/user-posts` · data API · Gab · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/gab.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gab%2Fuser-posts#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List timeline posts from a specific Gab user profile by username. Returns post text, timestamps, engagement metrics, media links, and pagination details.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/user-posts", "username": "a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gab/user-posts', {'username': 'a'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gab/user-posts", {
  "username": "a"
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
	result, err := c.Run(ctx, "gab/user-posts", sandbase.Params{
		"username": "a",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gab/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `username` | string | yes | The known Gab account whose timeline posts should be read; this is not a people-search term.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves timeline posts published by a given Gab account. It accepts a Gab username alongside optional pagination parameters to step through historical posts. Each record includes content text, author metadata, like and repost counts, and direct URLs.

### Use cases

- Track public posts and updates from specific Gab accounts over time.
- Analyze engagement metrics such as likes, replies, and reposts for individual users.
- Archive text and media links shared by target Gab profiles.
- Monitor public sentiment and recurring topics across specific creator timelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gab/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The known Gab account whose timeline posts should be read; this is not a people-search term. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 8,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "gab",
  "results": [
    {
      "author_name": "Andrew Torba ✝️",
      "author_username": "a",
      "id": "117847612109397730",
      "like_count": 688,
      "platform": "gab",
      "posted_at": "2026-12-25T15:17:34.697000+00:00",
      "reply_count": 76,
      "repost_count": 88,
      "text": "Merry Christmas Gab!",
      "url": "https://gab.com/a/posts/117847612109397730"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of post records returned in the current response page. |
| `next_page_token` | Token used to fetch the subsequent page of results, or null if no further pages exist. |
| `pagination.has_more` | Boolean flag indicating whether additional posts are available beyond this page. |
| `results[].id` | The unique identifier for the Gab post. |
| `results[].author_username` | The handle of the account that posted the content. |
| `results[].posted_at` | The timestamp when the post was made, formatted in UTC ISO 8601. |
| `results[].text` | The textual body of the post. |
| `results[].like_count` | The total count of likes received by the post. |
| `results[].repost_count` | The total count of reposts for this entry. |
| `results[].media_urls[]` | Direct URLs to any images or media attachments included in the post. |

### Notes

- The username parameter must be an exact Gab handle rather than a search query.
- Set limit between 1 and 100 to adjust the number of results returned per call.
- To retrieve subsequent pages, provide the next_page_token value from the previous response within 24 hours.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gab/user-posts.json`](../../../catalog/models/gab/user-posts.json) · Store page: https://www.sandbase.ai/model/gab/user-posts
