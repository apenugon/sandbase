# Hongguo Short Drama Fan Videos API: pricing, parameters and code examples

`hongguo/community-videos` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcommunity-videos#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Retrieve fan-made videos from the Hongguo Short Drama community recommendation feed using optional pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/community-videos"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/community-videos', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/community-videos", {});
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
	result, err := c.Run(ctx, "hongguo/community-videos", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/community-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

This endpoint returns fan-submitted video clips from the Hongguo community feed along with engagement metrics, author metadata, and linked drama series details. Requests take an optional page token to advance through recommendation batches. Initiating a new sequence without a token yields a different set of recommended items.

### Use cases

- Track engagement metrics like views and bookmarks for community-submitted drama clips.
- Discover promotional fan content linked to specific short drama titles.
- Monitor creator activity and user-generated video postings across the platform.
- Analyze popular topics and clip styles derived from full-length drama series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/community-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_videos",
  "count": 6,
  "next_page_token": "pt1.kRRE41lXhPoIJSSqGC_PkO3TYzS2i_mM37yOMK7XBLhP3B5dP_D-O48NDt5QtuidBDbu2G7l7Po8jBMLKrJVOdwreTJGMTh-IrEkvLoMEjK79slC9oKvwAzs5afIpsA7osagaGx2acXp-Jr8ZLfzoL6Xw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/1f8b3cb95aa44449b76ee61963ebd091~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800897...",
      "author_id": "913052175973139",
      "author_name": "刚刚好短剧官方",
      "bookmark_count": 43,
      "collected_at": "2026-12-27T08:40:23+00:00",
      "duration_sec": 30,
      "duration_seconds": 30,
      "id": "7673820240337194046",
      "like_count": 72,
      "platform": "hongguo",
      "posted_at": "2026-08-14T09:41:45+00:00",
      "rank": 1,
      "series": [
        {
          "bookmark_count": 4338,
          "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/5eb6bb372b8b88f2eecfbc59effe9587~tplv-81nmtwyey9-superreso-aifit:400:0.image?lk3s=64477e16&x-expires=1803544...",
          "duration_sec": 6328,
          "episode_count": 57,
          "id": "7673357744283339801",
          "is_finished": true,
          "title": "她靠弹幕掀翻全场",
          "url": "https://hongguoduanju.com/detail?series_id=7673357744283339801",
          "view_count": 571091
        }
      ],
      "thumbnail_url": "https://p9-reading-sign.fqnovelpic.com/novel-pic/p2o267ef71d7025478fd59cbf06abd944d6~tplv-81nmtwyey9-superreso-aifit:400:0.image?lk3s=253f70db&x-expires=1803...",
      "title": "《她靠弹幕掀翻全场》预知弹幕疯狂提示危险，识破枕边人与闺蜜的歹毒算计",
      "type": "video",
      "url": "https://hongguoduanju.com/community/pugc/7673820240337194046",
      "view_count": 47296
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the community video. |
| `results[].title` | Title of the community video. |
| `results[].url` | Direct URL to view the video on the Hongguo platform. |
| `results[].view_count` | Total view count accumulated by the video. |
| `results[].like_count` | Total number of likes received by the video. |
| `results[].author_name` | Display name of the user who uploaded the video. |
| `results[].series[].title` | Title of the drama series featured or referenced in the video. |
| `results[].series[].view_count` | Total view count of the referenced drama series. |
| `next_page_token` | Pagination token required to retrieve the subsequent batch of videos. |

### Notes

- Leave page_token empty on the first call to retrieve the beginning of the recommendation feed.
- Pass next_page_token from the previous response as page_token to fetch the next batch of 6 videos.
- Because this is a recommendation feed, starting over without a token yields different videos rather than a static list.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/community-videos.json`](../../../catalog/models/hongguo/community-videos.json) · Store page: https://www.sandbase.ai/model/hongguo/community-videos
