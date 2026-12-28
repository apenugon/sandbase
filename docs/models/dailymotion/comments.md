# Dailymotion Video Comments API: pricing, parameters and code examples

`dailymotion/comments` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fcomments#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List user comments from a Dailymotion video using its public URL. Returns comment text records alongside pagination metadata.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/comments", "url": "https://www.dailymotion.com/video/x8da13x"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/comments', {'url': 'https://www.dailymotion.com/video/x8da13x'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/comments", {
  "url": "https://www.dailymotion.com/video/x8da13x"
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
	result, err := c.Run(ctx, "dailymotion/comments", sandbase.Params{
		"url": "https://www.dailymotion.com/video/x8da13x",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist.…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves user comments posted under a designated Dailymotion video. It requires a valid Dailymotion video link and accepts optional parameters to manage page tokens and row limits. The response provides comment data, record counts, and pagination state details.

### Use cases

- Analyze viewer sentiment and community reactions on public videos.
- Monitor user discussions and feedback across target video releases.
- Extract comment text to support automated content moderation checks.
- Track engagement and discussion activity trends over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/video/x8da13x"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist. Fetches video metadata or text comments without downloading video media or subtitle tracks. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 0,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "dailymotion",
  "refund": {
    "credits": 100,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the endpoint. |
| `count` | The total number of comment records returned in the current response. |
| `next_page_token` | The cursor string used to fetch the subsequent page of comments, or null when no more pages exist. |
| `pagination.has_more` | Indicates whether additional pages of comments are available. |
| `pagination.page` | The sequential page index of the current result set. |
| `pagination.stop_reason` | The condition that ended pagination, such as reaching the end of available comments. |
| `platform` | The source platform of the retrieved content. |

### Notes

- The url parameter must be a full Dailymotion video link, such as https://www.dailymotion.com/video/x8da13x.
- Pagination uses page_token values from previous responses; leave page_token empty on the initial request.
- The limit parameter controls the number of returned items per page and accepts values from 1 to 100.
- Videos with no comments return an empty results list with count set to 0 and next_page_token set to null.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/comments.json`](../../../catalog/models/dailymotion/comments.json) · Store page: https://www.sandbase.ai/model/dailymotion/comments
