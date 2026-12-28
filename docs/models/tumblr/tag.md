# Tumblr Tag Posts API: pricing, parameters and code examples

`tumblr/tag` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Ftag#inspect)

**Price:** $0.019188–$0.19188 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List public Tumblr posts associated with a specific tag or hashtag. Filter results by post format including text, photo, video, quote, link, or audio.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.019188 |
| limit=20 | 0.019188 |
| limit=200 | 0.19188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Ftag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Ftag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/tag", "tag": "art"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/tag', {'tag': 'art'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tumblr/tag", {
  "tag": "art"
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
	result, err := c.Run(ctx, "tumblr/tag", sandbase.Params{
		"tag": "art",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tumblr/tag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | Topic name for tag, optionally prefixed with #. Returns public tag content.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `hashtag` | string |  | Alternative parameter for tag, with lower precedence than tag.  |
| `post_type` | string |  | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves public posts categorized under a specific Tumblr tag or topic. It accepts a tag name alongside optional format filters such as photos, audio, or text. Responses include post identifiers, author profiles, timestamps, captions, and pagination tokens for subsequent pages.

### Use cases

- Track community discussions and fan works tagged with specific topics.
- Monitor brand keywords and campaign hashtags across public blogs.
- Collect multimedia content such as photos or audio shared under art tags.
- Analyze user commentary and engagement trends on cultural events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/tag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "art"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | Topic name for tag, optionally prefixed with #. Returns public tag content. |
| `hashtag` | string | No | Alternative parameter for tag, with lower precedence than tag. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `post_type` | string | No | Single post type for search, tag, or user_posts: any for unrestricted, text, photo, video, quote, link, or audio. This is not an array, and profile does not use this filter. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag",
  "count": 20,
  "next_page_token": "pt1.JyKGAd-G6s_eyR66SQ_YS5aVLFijcIngH4RMpR83ZDOD8ZP4mC3bwC-JAu0jAVPuFBm5pBaPUkayZGSkh795YejKH9g1X0K12-xxlh27QGmRgvNmaXZkb9aWbN5pMBzETb9VAW6yr65axefcwYu-wjWSM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tumblr",
  "results": [
    {
      "author_name": "ashsteeth",
      "author_url": "https://ashsteeth.tumblr.com/",
      "author_username": "ashsteeth",
      "id": "837142359112335360",
      "note_count": 0,
      "platform": "tumblr",
      "post_type": "photo",
      "posted_at": "2026-12-27T08:46:07+00:00",
      "tags": [
        "farcile"
      ],
      "text": "farcile...coming soon 👀",
      "url": "https://ashsteeth.tumblr.com/post/837142359112335360/farcilecoming-soon"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of items returned in the current response. |
| `next_page_token` | The pagination token used to fetch the next page of results. |
| `results[].id` | The unique numerical identifier of the Tumblr post. |
| `results[].author_username` | The blog username of the account that shared the post. |
| `results[].post_type` | The format classification of the post, such as photo, audio, or text. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the post went live. |
| `results[].note_count` | The total number of interactions, including likes and reblogs, on the post. |
| `results[].tags[]` | An individual tag string attached to the post. |
| `results[].text` | The caption or textual body content of the post. |
| `results[].url` | The direct web address to the post on Tumblr. |

### Notes

- Tag inputs accept strings with or without a leading hash symbol.
- The post_type filter accepts any, text, photo, video, quote, link, or audio.
- Results per request can range from 1 to 200 items, defaulting to 20.
- Pass the next_page_token into page_token to fetch subsequent pages within 24 hours.

### Pricing

$0.019188 per block of 20 rows: the default 20 rows cost $0.019188, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/tag.json`](../../../catalog/models/tumblr/tag.json) · Store page: https://www.sandbase.ai/model/tumblr/tag
