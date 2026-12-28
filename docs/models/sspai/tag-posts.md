# SSPAI Articles by Tag API: pricing, parameters and code examples

`sspai/tag-posts` · data API · SSPAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sspai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sspai%2Ftag-posts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List SSPAI articles filed under a specific tag in reverse chronological order. Accepts a tag name and returns article metadata with pagination support.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Ftag-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Ftag-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sspai/tag-posts", "tag": "效率"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sspai/tag-posts', {'tag': '效率'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sspai/tag-posts", {
  "tag": "效率"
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
	result, err := c.Run(ctx, "sspai/tag-posts", sandbase.Params{
		"tag": "效率",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sspai/tag-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | An sspai tag, the word shown on its tag page, such as AI, Apple or Notion, up to 100 characters.  |
| `page_token` | string |  | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10…  |

## Details

This endpoint returns articles associated with a specified SSPAI tag, sorted from newest to oldest with up to 20 articles per page. Each entry provides metadata including title, author details, URL, summary, engagement counts, and membership requirements. It requires the tag name and accepts a page token to retrieve subsequent results.

### Use cases

- Monitor new articles filed under specific topic tags like productivity or AI.
- Aggregate topic-based reading feeds for personal knowledge management systems.
- Identify frequent contributors and popular posts within specialized technology subjects.
- Track community engagement metrics across individual subject categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sspai/tag-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "效率"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | An sspai tag, the word shown on its tag page, such as AI, Apple or Notion, up to 100 characters. |
| `page_token` | string | No | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10 articles and the others up to 20; each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag_posts",
  "count": 20,
  "next_page_token": "pt1.w-9EgWpRYAJlMlvRaBNJcEh9yCpBcTqS55UQYpYAJhUGrcpG65L5owXDrJvpNPPOqfjERs9gXll45ozp041nelo0fyop743utLKL7G3pMvm-zRTg1iq6UBBu_qWh9l4KWFsbl0iK_ynoJ34rVCP0JkJTd...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "sspai",
  "results": [
    {
      "author_avatar_url": "https://cdnfile.sspai.com/2026/11/14/avatar/e851d7ee34cc9b080d42076cd90103b9.png",
      "author_name": "shukebeta",
      "author_slug": "shukebeta",
      "collected_at": "2026-12-27T08:45:24+00:00",
      "comment_count": 0,
      "id": "121699",
      "is_free": true,
      "like_count": 0,
      "platform": "sspai",
      "published_at": "2026-12-27T06:49:44+00:00",
      "rank": 1,
      "summary": "利益相关：文中的HappyNotes是我自己做的笔记app，有付费订阅。今年10月22日早上，HappyNotes把我18年前的一句话翻了出来：“这样的大环境，还不努力工作，还不敬业的话，不是找开吗？ ...",
      "title": "往昔今日：记下来的日子才真正活过",
      "total_count": 666,
      "url": "https://sspai.com/post/121699"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass as page_token in the next request to fetch the following page. |
| `results[].id` | Unique identifier for the article. |
| `results[].title` | Headline of the article. |
| `results[].url` | Web address of the article on SSPAI. |
| `results[].summary` | Short excerpt or preview text from the article. |
| `results[].author_name` | Display name of the author. |
| `results[].author_slug` | Unique username handle for the author profile. |
| `results[].published_at` | Timestamp indicating when the article was posted. |
| `results[].is_free` | Boolean flag indicating whether the article is accessible without a member subscription. |
| `results[].total_count` | Total count of articles matching the specified tag. |

### Notes

- Tag names can be up to 100 characters in length.
- Each page yields up to 20 articles; pass next_page_token into page_token for subsequent pages.
- The final page of results omits the next_page_token field.
- Article bodies are omitted from this endpoint; pass the article url to post_detail to retrieve full text.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sspai/tag-posts.json`](../../../catalog/models/sspai/tag-posts.json) · Store page: https://www.sandbase.ai/model/sspai/tag-posts
