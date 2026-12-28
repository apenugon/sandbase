# iQIYI Video Details API: pricing, parameters and code examples

`iqiyi/video` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fvideo#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, engagement metrics, cast listings, and series context for an iQIYI video using its playback URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/video", "url": "http://www.iqiyi.com/v_12vxqf0wkkw.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/video', {'url': 'http://www.iqiyi.com/v_12vxqf0wkkw.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/video", {
  "url": "http://www.iqiyi.com/v_12vxqf0wkkw.html"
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
	result, err := c.Run(ctx, "iqiyi/video", sandbase.Params{
		"url": "http://www.iqiyi.com/v_12vxqf0wkkw.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Accepts a full iQIYI video playback URL (v_*.html format) for the video action. Series/album pages (a_*.html) and creator profile links are not supported; use the album action with keyword for series discovery.  |
| `scrape_additional_info` | string |  | Controls whether iQIYI search results include additional uploader and engagement information. Pass a JSON boolean; the default is true. Setting it to false disables that extra lookup but does not change the EveryInfra…  |

## Details

This endpoint returns comprehensive video information, including viewer ratings, episode descriptions, cast members, and platform heat metrics. It requires an iQIYI playback URL matching the video page format. An optional flag allows toggling supplementary engagement and uploader lookups.

### Use cases

- Track viewer ratings, heat metrics, and comment counts for specific drama episodes.
- Extract cast member names and assigned character roles from streaming series.
- Collect episode synopsis text and parent series titles for media catalogs.
- Monitor audience reception trends across individual video releases over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "http://www.iqiyi.com/v_12vxqf0wkkw.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Accepts a full iQIYI video playback URL (v_*.html format) for the video action. Series/album pages (a_*.html) and creator profile links are not supported; use the album action with keyword for series discovery. |
| `scrape_additional_info` | string | No | Controls whether iQIYI search results include additional uploader and engagement information. Pass a JSON boolean; the default is true. Setting it to false disables that extra lookup but does not change the EveryInfra API price. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video",
  "platform": "iqiyi",
  "results": {
    "album_episode_count": 31,
    "album_id": "1028075804671301",
    "album_title": "风与潮",
    "album_url": "https://www.iqiyi.com/a_alcou1by21.html",
    "cast": [
      {
        "name": "任嘉伦",
        "role": "何贤"
      }
    ],
    "category": "电视剧",
    "category_id": 2,
    "collect_count": 0,
    "comment_count": 197987,
    "heat_count": 1659,
    "id": "4066680038411100",
    "image_url": "https://pic2.iqiyipic.com/image/20251204/ef/aa/a_100610350_m_601_m4_579_772.jpg",
    "like_count": 6149,
    "platform": "iqiyi",
    "posted_at": "2026-12-21T08:13:00+00:00",
    "rating": 8.2,
    "rating_count": 59642,
    "rating_scale": 10,
    "text": "《风与潮》首次将镜头聚焦于二战时期“孤岛”澳门波谲云诡的金融、贸易暗战，以爱国商人何贤、马万祺、中共地下党员柯麟兄弟等人物的传奇经历为原型，书写一代青年在颠沛中逆风而战，闯出一片生机的故事，致敬每一个在时代变局中坚守的中国人。",
    "title": "风与潮第1集",
    "url": "https://www.iqiyi.com/v_12vxqf0wkkw.html",
    "wide_image_url": "https://pic2.iqiyipic.com/image/20251204/ef/aa/a_100610350_m_601_m4_480_270.jpg"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the video or episode. |
| `results.album_title` | The title of the series or collection that contains the video. |
| `results.cast[].name` | The name of an actor or performer featured in the video. |
| `results.cast[].role` | The character or part played by the cast member. |
| `results.heat_count` | The platform popularity index value for the video. |
| `results.comment_count` | The total number of user comments recorded on the video. |
| `results.like_count` | The total number of user likes received. |
| `results.rating` | The average viewer score based on the rating scale. |

### Notes

- Accepts only playback URLs using the v_*.html pattern; album links (a_*.html) and creator profile links are not supported.
- Engagement metrics, release timestamps, and wide banner image URLs may be omitted on some responses.
- The scrape_additional_info parameter accepts a boolean flag to include or exclude supplementary uploader and engagement data.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/video.json`](../../../catalog/models/iqiyi/video.json) · Store page: https://www.sandbase.ai/model/iqiyi/video
