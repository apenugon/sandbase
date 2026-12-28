# Lobsters Tag Posts API: pricing, parameters and code examples

`lobsters/tag-posts` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Ftag-posts#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List stories from Lobsters assigned to a specific tag in site display order. Requires a tag name and supports pagination tokens for additional pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Ftag-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Ftag-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/tag-posts", "tag": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/tag-posts', {'tag': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/tag-posts", {
  "tag": "programming"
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
	result, err := c.Run(ctx, "lobsters/tag-posts", sandbase.Params{
		"tag": "programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/tag-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | A Lobsters tag name such as programming or rust, the part after /t/ in a tag page link. Case does not matter.  |
| `page_token` | string |  | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25…  |

## Details

This endpoint retrieves stories cataloged under a designated Lobsters tag, ordered according to the platform's default sorting. It requires a tag name such as programming or rust, with an optional pagination token to load subsequent pages. Responses contain story titles, destination URLs, scores, submission times, tags, and comment counts.

### Use cases

- Track newly submitted stories and discussions around a specific programming language.
- Aggregate topic-specific developer articles into an internal dashboard or news feed.
- Analyze community engagement metrics such as net upvotes and comment volumes across tags.
- Archive historical posts and external article links filed under niche technology tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/tag-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | A Lobsters tag name such as programming or rust, the part after /t/ in a tag page link. Case does not matter. |
| `page_token` | string | No | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25 stories and each is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag_posts",
  "count": 25,
  "next_page_token": "pt1.kDSztez4LoSbkJg_oK5y6ywfgDQjAU-nL-NEuxAKf-u4QhsMY_Lz44bdDCnzhrfqfFzgoShVUN7wooMwfZnmPA_nmvFGdC6xuF2IyZ12xQ74cJo_ZIO7ZiiiSFXrxe2A7MfWVKL1u9YIX5sIK6uO3d8_F...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lobsters",
  "results": [
    {
      "author_username": "azhenley",
      "collected_at": "2026-12-27T08:40:51+00:00",
      "comment_count": 0,
      "id": "qfjprq",
      "links": [
        "https://stevekrouse.com/fabric"
      ],
      "platform": "lobsters",
      "posted_at": "2026-12-26T19:28:34+00:00",
      "rank": 1,
      "tags": [
        "programming"
      ],
      "title": "A protocol for malleable software",
      "upvote_count": 8,
      "url": "https://lobste.rs/s/qfjprq/protocol_for_malleable_software"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of story results returned in the current page. |
| `next_page_token` | Token used to retrieve the subsequent page of stories, omitted on the final page. |
| `results[].id` | Unique identifier for the story on Lobsters. |
| `results[].title` | Headline text of the submitted story. |
| `results[].url` | Full URL pointing to the discussion page on Lobsters. |
| `results[].links[]` | External web addresses associated with the story submission. |
| `results[].upvote_count` | Net score calculated by subtracting downvotes from upvotes. |
| `results[].comment_count` | Total number of comments left on the story discussion. |
| `results[].author_username` | Username of the member who submitted the story. |
| `results[].posted_at` | Timestamp indicating when the story was submitted, formatted in ISO 8601. |

### Notes

- Pass the tag name matching the slug after /t/ on Lobsters; letter casing is ignored.
- Responses return up to 25 stories per call.
- To retrieve the next page, provide next_page_token as the page_token parameter while keeping the tag parameter identical.
- Stories without body content omit the text field entirely.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/tag-posts.json`](../../../catalog/models/lobsters/tag-posts.json) · Store page: https://www.sandbase.ai/model/lobsters/tag-posts
