# VK Video Search API: pricing, parameters and code examples

`vk/video-search` · data API · VK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vk%2Fvideo-search#inspect)

**Price:** $0.024–$0.12 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for videos on VK using text queries and retrieve video metadata, metrics, and owner details.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.024 |
| limit=10 | 0.024 |
| limit=50 | 0.12 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fvideo-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fvideo-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vk/video-search", "keyword": "уроки гитары"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vk/video-search', {'keyword': 'уроки гитары'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vk/video-search", {
  "keyword": "уроки гитары"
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
	result, err := c.Run(ctx, "vk/video-search", sandbase.Params{
		"keyword": "уроки гитары",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vk/video-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `keyword` | string | yes | Specifies the search query for the video_search action. This parameter only searches videos; it does not perform general text searches across wall posts, groups, or user profiles.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API queries VK's video library using a search keyword and returns matching video records. Each result contains video titles, descriptions, runtimes, viewer statistics, and URLs. It requires a search keyword and supports cursor-based pagination.

### Use cases

- Track video engagement metrics such as views, likes, and reposts for specific topics.
- Monitor competitor video uploads and educational content across VK.
- Gather video links and preview images for media monitoring dashboards.
- Discover relevant video creators and communities based on topic keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vk/video-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "уроки гитары"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search query for the video_search action. This parameter only searches videos; it does not perform general text searches across wall posts, groups, or user profiles. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_search",
  "count": 10,
  "next_page_token": "pt1.YrHl0CGbaXUK1KYBdfilQmzD9Pm48UrTfBuy-XkoSKlNfstaP_KvLq6u5--MQZczfZDYQ8jRl25Rom6cX9QTblYMMxck_UvSYi_QTmUpx-Q0pSeh6HVFn6HPY1qSJ_cDcjsFIs-m8pv78k2OmtZX-FgCd...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vk",
  "results": [
    {
      "cover_image_url": "https://iv.okcdn.ru/getVideoPreview?id=3009706396385&idx=7&type=39&tkn=avK7VS7EaO9xK4NB_m-bglzA5VE&fn=vid_w",
      "duration_sec": 1076,
      "duration_seconds": 1076,
      "id": "456241902",
      "like_count": 2642,
      "media_type": "video",
      "owner_id": "-23832558",
      "owner_url": "https://vk.com/club23832558",
      "platform": "vk",
      "posted_at": "2022-11-12T01:00:27+00:00",
      "repost_count": 1084,
      "text": "НАУЧУ ТЕБЯ ИГРАТЬ КЛАССНО: http://arslanmusic.ru/courses/guitarking/\n\nС этого выпуска для ВАС начинаю снимать Полный Курс Быстрого Обучения Игре на Гитаре с ...",
      "title": "Уроки Гитары/ Уроки Игры на Гитаре - Быстрое Обучение Игре на ГИТАРЕ с Нуля [1 часть] (Постановка Рук) Уроки Игры на Гитаре Онлайн",
      "url": "https://vk.com/video-23832558_456241902",
      "view_count": 380822
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the video. |
| `results[].title` | Headline or title of the video. |
| `results[].text` | Accompanying text description posted with the video. |
| `results[].duration_seconds` | Total duration of the video expressed in seconds. |
| `results[].view_count` | Total number of recorded views for the video. |
| `results[].like_count` | Number of user likes received by the video. |
| `results[].repost_count` | Number of times the video has been shared. |
| `results[].owner_url` | Web address of the profile or community that uploaded the video. |
| `results[].url` | Direct web link to watch the video on VK. |
| `next_page_token` | Pagination token used to request the subsequent page of video results. |

### Notes

- The keyword parameter only queries video content, excluding general wall posts, profiles, and communities.
- The limit parameter controls row count per response, accepting values from 1 to 50 with a default of 10.
- Pass the next_page_token into the page_token field of subsequent requests to view additional pages.
- Each page token remains active for 24 hours and will be absent on the final page of results.

### Pricing

$0.024 per block of 10 rows: the default 10 rows cost $0.024, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vk/video-search.json`](../../../catalog/models/vk/video-search.json) · Store page: https://www.sandbase.ai/model/vk/video-search
