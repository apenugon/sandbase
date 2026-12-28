# Baidu Tieba Post Search API: pricing, parameters and code examples

`tieba/search` · data API · Baidu Tieba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-tieba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tieba%2Fsearch#inspect)

**Price:** $0.042063 per run in this example (actual price may vary) · **Modes:** sync

Search posts across Baidu Tieba by keyword with optional forum and sorting filters. Returns post titles, text excerpts, author details, timestamps, and engagement metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.042063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.042063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tieba/search", "keyword": "相机"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tieba/search', {'keyword': '相机'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tieba/search", {
  "keyword": "相机"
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
	result, err := c.Run(ctx, "tieba/search", sandbase.Params{
		"keyword": "相机",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tieba/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: relevance (default), newest, replies (most replies), latest_reply or hot.  |
| `forum` | string |  | Only posts in this forum, by its name in Chinese without the final character for bar. Leave it out for all forums.  |
| `keyword` | string | yes | Search words, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns Baidu Tieba forum posts matching a specified search query. Users provide a search keyword and can optionally filter by forum name or sort results by relevance, recency, or engagement. Each record includes post previews, author identifiers, forum metadata, like counts, and reply counts.

### Use cases

- Track mentions of brand names and product discussions across community message boards.
- Monitor user questions and troubleshooting topics within specialized hobbyist forums.
- Aggregate public sentiment and discussions regarding trending consumer topics.
- Analyze community engagement and thread volume for target keywords over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tieba/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "相机"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words, up to 100 characters. |
| `forum` | string | No | Only posts in this forum, by its name in Chinese without the final character for bar. Leave it out for all forums. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: relevance (default), newest, replies (most replies), latest_reply or hot. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 19,
  "next_page_token": "pt1.MckOEJpiNUJBzF7cNJk39F4FwARWvk_2YOIySQ32gOf2nc_NFO0OEU7AimyrF7A20TqwnNH0ofzzPmdgjbAXdswZo9wTlTYnUOUm5F0GVTZg6hTjFlM2_F2gQ8k5LXrVJMvUp95ll73llGtCPmYmGhzLv...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tieba",
  "results": [
    {
      "author_id": "656342797",
      "author_name": "无人与境",
      "collected_at": "2026-12-27T16:45:37+08:00",
      "forum_name": "落俗",
      "like_count": 3,
      "platform": "tieba",
      "post_id": "11336898106",
      "posted_at": "2026-12-26T15:48:31+08:00",
      "rank": 1,
      "reply_count": 9,
      "text": "1200瓜这件事有点像她高P自己的照片，并觉得p之后才是真实的自己，自己原本的样子是手机问题，相机问题，光线问题，角度问题导致没有还原美貌，并且她企图让你相信她是对的",
      "title": "骗骗别人就得了，别把自己给骗了",
      "url": "https://tieba.baidu.com/p/11336898106"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].post_id` | Unique identifier for the forum thread. |
| `results[].title` | Title of the post thread. |
| `results[].text` | Text excerpt or body preview of the post. |
| `results[].author_name` | Display name of the user who started the thread. |
| `results[].forum_name` | Name of the Baidu Tieba forum hosting the thread. |
| `results[].reply_count` | Number of replies submitted to the post. |
| `results[].like_count` | Total count of likes on the post. |
| `results[].posted_at` | Timestamp indicating when the post appeared. |
| `next_page_token` | Pagination token required to access the subsequent page of search results. |

### Notes

- To retrieve subsequent pages, supply the returned next_page_token value into the page_token parameter while keeping all other parameters identical.
- The keyword parameter supports search terms up to 100 characters in length.
- When filtering by forum, provide the Chinese forum name without the trailing character for 'bar'.
- Supported sort values are relevance, newest, replies, latest_reply, and hot.

### Pricing

$0.042063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tieba/search.json`](../../../catalog/models/tieba/search.json) · Store page: https://www.sandbase.ai/model/tieba/search
