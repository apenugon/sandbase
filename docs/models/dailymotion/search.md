# Dailymotion Video Search API: pricing, parameters and code examples

`dailymotion/search` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Dailymotion videos by keyword with optional filters for upload window and sorting criteria.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=100 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/search", "keyword": "space documentary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/search', {'keyword': 'space documentary'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/search", {
  "keyword": "space documentary"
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
	result, err := c.Run(ctx, "dailymotion/search", sandbase.Params{
		"keyword": "space documentary",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts video search results by relevance, newest (upload date), or most_viewed. These values apply exclusively to search and do not reorder comments by posting time or helpfulness.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 10). Billed per block of 10 rows. default `10`; range 1–100 |
| `keyword` | string | yes | Specifies the search term for Dailymotion video discovery. The search action queries videos only and does not support searching for channels or playlists by keyword; use channel or playlist actions with target URLs…  |
| `date_range` | string |  | Filters video search results by relative upload window using today, week, month, or year. Accepts predefined intervals only rather than custom date bounds, with specific cutoff thresholds determined by platform…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `upload_date` | string |  | Serves as a compatibility alias for date_range, accepting today, week, month, or year to filter video upload windows rather than select video IDs. When both are supplied, upload_date overrides date_range; using…  |

## Details

This endpoint returns video listings from Dailymotion based on a search term. It requires a keyword and accepts optional parameters to filter by upload time or sort by relevance, upload date, or view counts. Results include video metadata such as channel information, view counts, like counts, and video URLs.

### Use cases

- Find public videos related to specific topics or keywords across Dailymotion.
- Monitor recent video uploads by filtering search queries with relative date intervals.
- Collect engagement metrics including view counts and like counts for topic analysis.
- Locate the most-viewed videos within specific content categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "space documentary"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term for Dailymotion video discovery. The search action queries videos only and does not support searching for channels or playlists by keyword; use channel or playlist actions with target URLs instead. |
| `date_range` | string | No | Filters video search results by relative upload window using today, week, month, or year. Accepts predefined intervals only rather than custom date bounds, with specific cutoff thresholds determined by platform filters. Use date_range independently without passing the compatibility parameter upload_date. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts video search results by relevance, newest (upload date), or most_viewed. These values apply exclusively to search and do not reorder comments by posting time or helpfulness. |
| `upload_date` | string | No | Serves as a compatibility alias for date_range, accepting today, week, month, or year to filter video upload windows rather than select video IDs. When both are supplied, upload_date overrides date_range; using date_range directly is recommended. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 10,
  "next_page_token": "pt1.SNtbklS8YIJAg_G1M3RNTANCVkZvNpQgPeO7ePVCwiNLPDDqrfT8Id93rm-IOVwgNDAnox7vcDx0Y148cl-wOdXaqRo0Jqz2e30DMQaBvJBiAr4tbVzNZQn9_mJsD0uh2gOnut7A0euwsPnYZIRizb0hW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dailymotion",
  "results": [
    {
      "category": "TECH",
      "channel_id": "x1d1x1c",
      "channel_name": "Videoupload2014 16",
      "channel_url": "https://www.dailymotion.com/videoupload2014-16",
      "comment_count": 0,
      "created_at": "2014-03-07T09:47:49+00:00",
      "description": "BBC Document Space Science Discovering Deep Space Science Documentary",
      "duration_sec": 3548,
      "duration_seconds": 3548,
      "id": "x1f8j42",
      "is_live": false,
      "like_count": 7,
      "platform": "dailymotion",
      "thumbnail_url": "https://s1.dmcdn.net/v/58IN21gpihDkdgY4L/x240",
      "title": "BBC Document Space Science Discovering Deep Space Science Documentary",
      "url": "https://www.dailymotion.com/video/x1f8j42",
      "view_count": 189
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed into subsequent calls to retrieve the next page of results. |
| `results[].id` | Unique alphanumeric identifier for the video. |
| `results[].title` | Full title of the video. |
| `results[].channel_name` | Display name of the uploading channel. |
| `results[].view_count` | Total recorded view count for the video. |
| `results[].like_count` | Total number of likes received by the video. |
| `results[].duration_seconds` | Video runtime measured in seconds. |
| `results[].category` | Content category assigned to the video. |
| `results[].created_at` | Timestamp indicating when the video was uploaded. |

### Notes

- The search query targets video items only and does not query channels or playlists.
- Upload filtering accepts predefined intervals: today, week, month, or year.
- The limit parameter accepts integer values from 1 to 100, defaulting to 10.
- Pagination tokens remain valid for 24 hours; the final page returns no next_page_token.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/search.json`](../../../catalog/models/dailymotion/search.json) · Store page: https://www.sandbase.ai/model/dailymotion/search
