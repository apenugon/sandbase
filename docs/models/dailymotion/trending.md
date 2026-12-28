# Dailymotion Trending Videos API: pricing, parameters and code examples

`dailymotion/trending` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Ftrending#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List trending videos on Dailymotion filtered by country, language, or content category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/trending", {});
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
	result, err := c.Run(ctx, "dailymotion/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Trending in one country, by two-letter code such as US or FR. With neither country nor language, it is US.  |
| `category` | string |  | One category: animals, auto, creation, fun, lifestyle, music, news, people, school, shortfilms, sport, tech, travel, tv or videogames.  |
| `language` | string |  | Only videos in one language, by two-letter code such as en or fr.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves trending video lists from Dailymotion with 20 entries per page. You can filter results using country codes, language codes, or specific content categories. Without country or language parameters, the endpoint defaults to United States rankings.

### Use cases

- Track top-ranking video content within specific regions like the United States or France.
- Monitor high-performing video categories such as news, music, or videogames.
- Identify breakout channels gaining rapid visibility on the platform.
- Surface popular media for localized content feeds and external media dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | One category: animals, auto, creation, fun, lifestyle, music, news, people, school, shortfilms, sport, tech, travel, tv or videogames. |
| `country` | string | No | Trending in one country, by two-letter code such as US or FR. With neither country nor language, it is US. |
| `language` | string | No | Only videos in one language, by two-letter code such as en or fr. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.fFTEPCVM-LpYOEiDnDZhp-EuItwqtc5z8NNCk0m3B2jUSodD_GPyb9x5LfZJ07i22WAuB5q323ZOhBGg59CBhdH94ttefdUFQ-RK1nTpZbuOpAoujAYfL9-tqF_-hYWkZJ5JZPYRLCgZoO-yK2YMHENb_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dailymotion",
  "results": [
    {
      "category": "news",
      "channel_id": "x2okddp",
      "channel_name": "Meteored",
      "channel_url": "https://www.dailymotion.com/x2okddp",
      "country_code": "US",
      "created_at": "2026-12-23T14:38:47+00:00",
      "description": "The persistence of the phenomenon made it possible to observe how lightning illuminated the sky again and again, creating a natural spectacle of great intens...",
      "duration_sec": 40,
      "duration_seconds": 40,
      "id": "xc7rb3e",
      "is_live": false,
      "is_verified": true,
      "language": "en",
      "like_count": 0,
      "platform": "dailymotion",
      "rank": 1,
      "tags": [
        "storm"
      ],
      "thumbnail_url": "https://s2.dmcdn.net/v/i1eVg1hBDTQPZIw5U/x480",
      "title": "Storms are lighting up the sky across several regions of Argentina. Electrical activity persisted for hours, creating striking scenes.",
      "url": "https://www.dailymotion.com/video/xc7rb3e",
      "view_count": 5011
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token used to retrieve the subsequent page of trending items. |
| `pagination.has_more` | Indicates whether additional pages of results remain available. |
| `results[].id` | Unique identifier of the video. |
| `results[].title` | Title of the video. |
| `results[].url` | Direct link to the video on Dailymotion. |
| `results[].channel_name` | Name of the channel that uploaded the video. |
| `results[].rank` | Numerical position of the video in the trending list. |
| `results[].view_count` | Total view count for the video. |

### Notes

- Each page returns up to 20 videos.
- Country and language parameters require two-letter codes, such as US or en.
- To retrieve subsequent pages, pass next_page_token as page_token without modifying other parameters.
- When neither country nor language is specified, results default to US trending videos.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/trending.json`](../../../catalog/models/dailymotion/trending.json) · Store page: https://www.sandbase.ai/model/dailymotion/trending
