# Youku Channel Page Titles API: pricing, parameters and code examples

`youku/channel-feed` · data API · Youku · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youku.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youku%2Fchannel-feed#inspect)

**Price:** $0.096 per run in this example (actual price may vary) · **Modes:** sync

List titles from a selected Youku channel category along with ranking positions, summaries, and artwork links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.096 |
| limit=80 | 0.096 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.096 * Math.ceil(Math.min(80.0, Math.max(1.0, (params.limit ?? 80) * 1.0)) / 80.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youku%2Fchannel-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youku%2Fchannel-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youku/channel-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youku/channel-feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youku/channel-feed", {});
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
	result, err := c.Run(ctx, "youku/channel-feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youku/channel-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 80 (default 80). Billed per block of 80 rows. default `80`; range 1–80 |
| `category` | string |  | tv_series (default), movie, animation, variety_shows or documentary.  |

## Details

This endpoint returns up to 80 titles displayed on a specific Youku channel feed. Callers can select categories such as TV series, movies, animations, variety shows, or documentaries, and control the number of rows returned.

### Use cases

- Tracking top-ranked TV series and movies featured on Youku channel feeds.
- Collecting metadata, synopses, and promotional badges for media catalogs.
- Extracting thumbnail and banner image URLs for entertainment dashboards.
- Monitoring changes in featured genre listings across animation and documentary categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youku/channel-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | tv_series (default), movie, animation, variety_shows or documentary. |
| `limit` | integer | No | Rows to return, 1 to 80 (default 80). Billed per block of 80 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_feed",
  "count": 80,
  "platform": "youku",
  "results": [
    {
      "category": "tv_series",
      "corner_tag": "限免中",
      "description": "女总裁辛丽花与身负秘密的年下男邱越陷入情利纠缠，共赴一场始于阴谋的深情。",
      "platform": "youku",
      "rank": 1,
      "show_id": "ffdfa0529bcb4e87ab57",
      "subtitle": "先骗后爱年下追妻",
      "thumbnail_url": "https://liangcang-material.alicdn.com/prod/upload/a0917e68568e45f2a331bd60e1a9521f.webp.jpg",
      "title": "紫色大丽花",
      "url": "https://www.youku.com/ku/webtv?showid=ffdfa0529bcb4e87ab57",
      "wide_image_url": "https://liangcang-material.alicdn.com/prod/upload/400ca73e62c14663b9fc002a549c03c1.webp.jpg"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of items returned in the response. |
| `results[].rank` | Ranking position of the title on the channel page. |
| `results[].title` | Title of the video or series. |
| `results[].show_id` | Unique identifier assigned to the show on Youku. |
| `results[].category` | Genre or channel category of the content. |
| `results[].corner_tag` | Promotional or access status badge shown on the cover. |
| `results[].description` | Brief synopsis or summary of the show. |
| `results[].url` | Direct link to watch or view the show on Youku. |
| `results[].thumbnail_url` | Web address for the primary vertical poster image. |
| `results[].wide_image_url` | Web address for the horizontal banner image. |

### Notes

- Supported category values include tv_series, movie, animation, variety_shows, and documentary.
- The category defaults to tv_series if omitted.
- The limit parameter accepts values from 1 to 80, with a default of 80.

### Pricing

$0.096 per block of 80 rows: the default 80 rows cost $0.096, up to 80 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youku/channel-feed.json`](../../../catalog/models/youku/channel-feed.json) · Store page: https://www.sandbase.ai/model/youku/channel-feed
