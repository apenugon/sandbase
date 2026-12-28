# Dongchedi Car Videos API: pricing, parameters and code examples

`dongchedi/videos` · data API · Dongchedi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dongchedi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dongchedi%2Fvideos#inspect)

**Price:** $0.076312 per run in this example (actual price may vary) · **Modes:** sync

List car videos from Dongchedi filtered by category or vehicle model series ID. Each response returns approximately 24 video records with author details, duration, view metrics, and interaction counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.076312 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.076312)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fvideos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fvideos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dongchedi/videos"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dongchedi/videos', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dongchedi/videos", {});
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
	result, err := c.Run(ctx, "dongchedi/videos", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dongchedi/videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string |  | Video category, in Chinese, as returned by video_categories; all categories when left out.  |
| `series_id` | string |  | Only videos about this car model, by its number or dongchedi.com link; category is then ignored.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This API retrieves automotive video listings from Dongchedi. You can filter results across all categories, by a specific category name, or by a specific car model using its series ID. Each record contains the video title, length, creator information, view count, and direct link.

### Use cases

- Track video review volume and visibility for a specific vehicle model.
- Aggregate automotive video content across specialized vehicle categories.
- Monitor view counts and engagement metrics for car creators on Dongchedi.
- Feed automotive video clips and tutorials into an external media dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dongchedi/videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Video category, in Chinese, as returned by video_categories; all categories when left out. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `series_id` | string | No | Only videos about this car model, by its number or dongchedi.com link; category is then ignored. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "videos",
  "count": 23,
  "next_page_token": "pt1.7TPf5JM3V0szn3-cmaiXBohN02mfv5vpTHodDSUMEMoVfBQoNG1gwYWaHd58MNM5RpTVbuh4LSabu1PGsRw-he2knkz0dRmHlu2Y0fzXgtiR52nQO03UuiV6GwenWHZMqm1AacVgwwtQdf9WmZqgU60Ni...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dongchedi",
  "results": [
    {
      "author_id": "5433651362",
      "author_name": "袁启俊H2O",
      "collected_at": "2026-12-27T16:39:13+08:00",
      "comment_count": 0,
      "duration_sec": 768,
      "duration_seconds": 768,
      "image_url": "http://p3-dcd-sign.byteimg.com/motor-article-img/81dee429b8b242d9a67a7ce69e86625f~tplv-f042mdwyw7-original:640:0.image?rk3s=87dec8b9&x-expires=1798965554&x-s...",
      "like_count": 0,
      "platform": "dongchedi",
      "play_count": 43521,
      "posted_at": "2026-12-23T13:34:26+08:00",
      "rank": 1,
      "title": "后驱猎装勇闯冰雪哈尔滨！",
      "url": "https://www.dongchedi.com/video/7722367859376177726",
      "video_id": "7722367859376177726"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of video items returned in the current response. |
| `next_page_token` | The pagination string to pass back as page_token to retrieve the next set of results. |
| `pagination.has_more` | A boolean indicating whether additional result pages exist. |
| `results[].video_id` | The unique numeric identifier for the video. |
| `results[].title` | The title of the video. |
| `results[].author_name` | The display name of the creator who uploaded the video. |
| `results[].duration_seconds` | The total runtime of the video in seconds. |
| `results[].play_count` | The total view count recorded for the video. |
| `results[].posted_at` | The timestamp indicating when the video became available on Dongchedi. |

### Notes

- Setting series_id restricts results to a specific vehicle model and overrides any category value.
- Category values must be supplied in Chinese as returned by category lookup endpoints.
- To request subsequent pages, supply the next_page_token value into the page_token parameter while keeping other parameters unchanged.

### Pricing

$0.076312 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dongchedi/videos.json`](../../../catalog/models/dongchedi/videos.json) · Store page: https://www.sandbase.ai/model/dongchedi/videos
