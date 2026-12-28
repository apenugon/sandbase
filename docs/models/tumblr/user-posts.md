# Tumblr Posts by User API: pricing, parameters and code examples

`tumblr/user-posts` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fuser-posts#inspect)

**Price:** $0.019188–$0.057564 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List public posts from a specific Tumblr blog by username. Filter entries by post type and page through historical content.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.019188 |
| limit=20 | 0.019188 |
| limit=50 | 0.057564 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/user-posts", "username": "staff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/user-posts', {'username': 'staff'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tumblr/user-posts", {
  "username": "staff"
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
	result, err := c.Run(ctx, "tumblr/user-posts", sandbase.Params{
		"username": "staff",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tumblr/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `username` | string | yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only.  |
| `post_type` | string |  | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves public posts for a specified Tumblr username or blog domain. Users can restrict results by post type, such as text, photo, or video, and adjust the count of items returned per call. It returns post metadata including engagement metrics, post body text, tags, and direct links.

### Use cases

- Archive historical content from brand or community Tumblr blogs.
- Track engagement metrics like note counts across an author's posts over time.
- Collect media content from designated artist accounts by filtering for photo or video formats.
- Monitor announcements from official accounts for platform and product changes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "staff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `post_type` | string | No | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.0BgnRg_VWRLxGBOXzvmYIK3mMSUs0xwbXCriixAocx0hbJyrriB0giufHOykGDH4lPGHKrmsS2Mz3xAMD9z1Y631lrGV6KaQaray2a3GEq-C25vizSPxG_Y7BiwOtKaYlcd0X-jP8-5HCDfGhrWmJKDyP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tumblr",
  "results": [
    {
      "author_name": "Tumblr Staff",
      "author_url": "https://staff.tumblr.com/",
      "author_username": "staff",
      "id": "832577330595643392",
      "note_count": 28571,
      "platform": "tumblr",
      "post_type": "text",
      "posted_at": "2026-11-06T23:26:56+00:00",
      "tags": [
        "tumblr"
      ],
      "text": "AO3 is down: a few safety tips \n\nAO3 is down for now, and we know a lot of fanfic writers here are worried about their work. We see you, and we’re with you. ...",
      "url": "https://staff.tumblr.com/post/832577330595643392"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of post records returned in the current response page. |
| `next_page_token` | Token used to fetch the subsequent page of results. |
| `pagination.has_more` | Boolean flag indicating whether additional posts remain to be fetched. |
| `results[].id` | Unique identifier for the Tumblr post. |
| `results[].post_type` | Format category of the post, such as text, photo, or video. |
| `results[].posted_at` | Timestamp indicating when the post went live in ISO 8601 format. |
| `results[].note_count` | Total count of notes, likes, and reblogs accumulated by the post. |
| `results[].tags[]` | List of topic tags attached to the post. |
| `results[].text` | Body content or caption text of the post. |
| `results[].url` | Direct web address linking to the specific post. |

### Notes

- Supply only the blog short name or domain in the username parameter without https:// prefixes.
- To retrieve subsequent pages, pass the next_page_token value from the previous response with all other parameters unchanged.
- Tokens remain valid for 24 hours, and the final page omits the next_page_token field.
- The limit parameter accepts integers between 1 and 50, defaulting to 20.

### Pricing

$0.019188 per block of 20 rows: the default 20 rows cost $0.019188, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/user-posts.json`](../../../catalog/models/tumblr/user-posts.json) · Store page: https://www.sandbase.ai/model/tumblr/user-posts
