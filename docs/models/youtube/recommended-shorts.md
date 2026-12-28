# YouTube Recommended Shorts API: pricing, parameters and code examples

`youtube/recommended-shorts` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Frecommended-shorts#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List recommended YouTube Shorts along with video titles, runtimes, URLs, and creator details using optional pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Frecommended-shorts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Frecommended-shorts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/recommended-shorts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/recommended-shorts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/recommended-shorts", {});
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
	result, err := c.Run(ctx, "youtube/recommended-shorts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/recommended-shorts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received. About 40 Shorts per page, sometimes a few more or fewer, and pages in one chain do not repeat a…  |

## Details

This endpoint returns an algorithmic feed of recommended YouTube Shorts. It provides video metadata, preview thumbnails, and author profile information. Initial requests require an empty request body, while subsequent queries take a pagination token.

### Use cases

- Collect trending short-form video themes and titles across YouTube.
- Monitor creators and channels surfaced by recommendation algorithms.
- Supply external content discovery feeds with short-form video links and thumbnails.
- Analyze common descriptions, durations, and hashtags used in recommended videos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/recommended-shorts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received. About 40 Shorts per page, sometimes a few more or fewer, and pages in one chain do not repeat a Short; each page is one call. Tokens last 24 hours. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recommended_shorts",
  "count": 1,
  "next_page_token": "pt1.kYTooaSn1-lYvqh3QiVwIdeMYq1Ilr1tcwqoBzrYe5sAfG4Txndj0XNLfg7hrvkm-yWUSfLGb653UHoNcMTVBHsIlCox5NdwoZIFcZPS_SrqKefH2MTNjo7lnI1wuS792l_noEqB-9JBtE6-6QS7tOliC...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "youtube",
  "results": [
    {
      "author_id": "UCZ77HHWS_hQle6-TKp7QH6Q",
      "author_name": "Marvin vanegas",
      "author_url": "https://www.youtube.com/channel/UCZ77HHWS_hQle6-TKp7QH6Q",
      "duration": "00:02:45",
      "id": "APbCk1omkVY",
      "platform": "youtube",
      "text": "\"This Boy Is a Chess Prodigy\"☠️🔥 | Searching for Bobby Fischer |#Trending #Shorts\n\n🎬 Editor: @Marvinvanegas-r6o\n🛠️ Software Used: After Effects 2024\n🎵 Track:...",
      "thumbnail_url": "https://i.ytimg.com/vi/APbCk1omkVY/frame0.jpg",
      "title": "\"This Boy Is a Chess Prodigy\"☠️🔥 | Searching for Bobby Fischer |#Trending #Shorts",
      "type": "short",
      "url": "https://www.youtube.com/shorts/APbCk1omkVY"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token string used to retrieve the next page of results. |
| `pagination.has_more` | Boolean flag indicating whether more pages are available. |
| `results[].id` | Unique identifier for the YouTube Short. |
| `results[].title` | Title of the video. |
| `results[].url` | Direct URL to view the Short on YouTube. |
| `results[].author_id` | Unique channel identifier for the video creator. |
| `results[].author_name` | Display name of the channel creator. |
| `results[].duration` | Total playback time formatted as hours, minutes, and seconds. |
| `results[].thumbnail_url` | URL pointing to the video preview thumbnail image. |

### Notes

- Omit page_token on the initial request, then pass the exact next_page_token value to view subsequent pages.
- Each page returns around 40 Shorts, with unique items across a single pagination chain.
- Page tokens expire after 24 hours.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/recommended-shorts.json`](../../../catalog/models/youtube/recommended-shorts.json) · Store page: https://www.sandbase.ai/model/youtube/recommended-shorts
