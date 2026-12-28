# Hongguo Short Drama Community Feed API: pricing, parameters and code examples

`hongguo/community-feed` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcommunity-feed#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recommended community posts and fan-made videos from Hongguo Short Drama with optional content type filtering.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/community-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/community-feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/community-feed", {});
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
	result, err := c.Run(ctx, "hongguo/community-feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/community-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_type` | string |  | Optional: keep only post (drama-list posts) or video (fan-made videos); both kinds when left out. The filter applies within each page the platform returns, so a page can be empty while more pages follow.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. About 10 items per page; it is a recommendation feed, so…  |

## Details

This endpoint retrieves recommended community items, including drama-list posts and fan-made short videos. It accepts an optional content type filter and an optional pagination token. Each item contains engagement metrics, creator details, and linked drama series metadata.

### Use cases

- Track engagement metrics such as likes and views on trending community drama clips.
- Discover fan-made promotional content linked to specific short drama titles.
- Monitor community discussions and drama recommendations from platform creators.
- Aggregate video durations and related drama metadata for audience interest research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/community-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. About 10 items per page; it is a recommendation feed, so starting again gives different items. Each page is one call; the last page has no next_page_token. |
| `post_type` | string | No | Optional: keep only post (drama-list posts) or video (fan-made videos); both kinds when left out. The filter applies within each page the platform returns, so a page can be empty while more pages follow. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_feed",
  "count": 10,
  "next_page_token": "pt1.aElLPeXMMRVSxwsxVQc1lIvr7ye6DSZLKAzUALxfe5A5JkeJQKV8AsP4GcdDEQTXItk00zxRKFEJQ6_0n7Jkok7XYntZ0iP279qUFc8S-6NaxCUUBslN3MCziOgvXWTa50F28X4MEhX1H8xZVtRZ2tqbs...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/novel-pic/07214cdc8ebfcbe3566af655365b687b~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800899662&x-sign...",
      "author_id": "2601881074671707",
      "author_name": "梦露",
      "bookmark_count": 1899,
      "collected_at": "2026-12-27T08:40:27+00:00",
      "duration_sec": 17,
      "duration_seconds": 17,
      "id": "7598983368163724312",
      "like_count": 4499,
      "platform": "hongguo",
      "rank": 1,
      "series": [
        {
          "bookmark_count": 2648,
          "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/8f978be13e2eb50901186d216e8a0b4c~tplv-81nmtwyey9-superreso-aifit:400:0.image?lk3s=64477e16&x-expires=1803544...",
          "duration_sec": 6698,
          "episode_count": 70,
          "id": "7591763587622784024",
          "is_finished": true,
          "title": "野性",
          "url": "https://hongguoduanju.com/detail?series_id=7591763587622784024",
          "view_count": 160536
        }
      ],
      "thumbnail_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/47eb459c5d5ccd9063a77dc73e823959~tplv-s85hriknmn-ugctab_double:400:0.jpeg?lk3s=2f66d365&x-expires=1798447229...",
      "title": "上千万人看过的借位💋戏后续来了！#野性 #分手后顶头上司要嫁我 #沈静扮演者 #演员梦露 #短剧女主",
      "type": "video",
      "url": "https://hongguoduanju.com/community/pugc/7598983368163724312",
      "view_count": 1113819
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the community post or video. |
| `results[].title` | Caption or title text of the item, often containing hashtags. |
| `results[].type` | Content format classification, such as post or video. |
| `results[].author_name` | Display name of the user who posted the content. |
| `results[].view_count` | Total view count for the video or post. |
| `results[].like_count` | Total count of likes received by the item. |
| `results[].duration_sec` | Length of the video in seconds. |
| `results[].series[].title` | Title of the drama series referenced by the post. |
| `next_page_token` | Opaque token to pass into page_token for the next page of results. |

### Notes

- Each page contains approximately 10 items, and starting without a token yields fresh recommendations.
- Pass next_page_token back as page_token to retrieve the next page; the last page omits this field.
- The post_type filter operates within each fetched page, so a response list may be empty while next_page_token remains present.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/community-feed.json`](../../../catalog/models/hongguo/community-feed.json) · Store page: https://www.sandbase.ai/model/hongguo/community-feed
