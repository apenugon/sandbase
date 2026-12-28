# Rumble Video Search API: pricing, parameters and code examples

`rumble/search` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Fsearch#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Rumble for videos matching a keyword query. Returns video metadata, author details, engagement counts, and media URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/search", "keyword": "woodworking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/search', {'keyword': 'woodworking'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rumble/search", {
  "keyword": "woodworking"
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
	result, err := c.Run(ctx, "rumble/search", sandbase.Params{
		"keyword": "woodworking",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/rumble/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies the search query for video titles or topics in search. Does not search channel descriptions or comment text.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Rumble videos matching a specified keyword across titles and topics. Each result includes channel details, video duration, upload dates, and engagement metrics such as views and likes. A search query is required, with optional parameters for pagination and page size.

### Use cases

- Track video engagement metrics and view counts for specific topics across Rumble.
- Discover active creators and channels producing content in targeted niches.
- Gather video links and thumbnail images for content aggregation feeds.
- Monitor topic popularity and search result trends over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "woodworking"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search query for video titles or topics in search. Does not search channel descriptions or comment text. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 10,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "rumble",
  "results": [
    {
      "author_followers": 4364,
      "author_name": "The American Tribune",
      "author_url": "https://rumble.com/c/TheAmericanTribune",
      "author_verified": true,
      "comment_count": 2,
      "dislike_count": 0,
      "duration_sec": 515,
      "duration_seconds": 515,
      "id": "v7hk8so",
      "is_live": false,
      "is_monetized": true,
      "is_short": false,
      "like_count": 0,
      "platform": "rumble",
      "posted_at": "2026-10-29T14:22:31+00:00",
      "revenue": 0,
      "thumbnail_url": "https://hugh.cdn.rumble.cloud/video/fww1/69/s8/6/i/A/j/_/iAj_A.OvCc.jpg",
      "title": "Woke Has-Been Actor Comes Out of the Woodwork to Smear President Trump",
      "url": "https://rumble.com/v7hk8so-woke-has-been-actor-comes-out-of-the-woodwork-to-smear-president-trump.html",
      "view_count": 59361,
      "vote_score": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the video. |
| `results[].title` | Title of the video. |
| `results[].url` | Web address of the video on Rumble. |
| `results[].author_name` | Display name of the channel or user who posted the video. |
| `results[].author_followers` | Follower count of the video creator. |
| `results[].view_count` | Total views accumulated by the video. |
| `results[].like_count` | Total number of likes on the video. |
| `results[].duration_seconds` | Video length measured in seconds. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the video was uploaded. |
| `next_page_token` | Pagination token used to fetch the next set of results, or null if no further pages exist. |

### Notes

- The search keyword queries video titles and topics, excluding channel descriptions and user comments.
- To fetch consecutive pages, pass the returned next_page_token into the page_token parameter without changing other inputs.
- Page tokens expire after 24 hours.
- The limit parameter controls the number of results returned, ranging from 1 to 50 with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/search.json`](../../../catalog/models/rumble/search.json) · Store page: https://www.sandbase.ai/model/rumble/search
