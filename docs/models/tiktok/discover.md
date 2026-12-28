# TikTok Discover Trend Videos API: pricing, parameters and code examples

`tiktok/discover` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fdiscover#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search and retrieve video listings from TikTok Discover topic pages using keyword queries. Returns engagement metrics, creator profiles, sound details, and associated hashtags.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fdiscover#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fdiscover#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/discover", "q": "tiktok trends"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/discover', {'q': 'tiktok trends'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/discover", {
  "q": "tiktok trends"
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
	result, err := c.Run(ctx, "tiktok/discover", sandbase.Params{
		"q": "tiktok trends",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/discover` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the keyword of the TikTok Discover page. It's the last part of the page URL, with spaces or hyphens between words. For example, tiktok trends (or tiktok-trends) for…  |
| `gl` | string |  | Parameter defines the country to use for the TikTok Discover search. It's a two-letter country code. (e.g., us for the United States (default), uk for United Kingdom, or fr for France). Head to the [Google countries…  |
| `num` | string |  | Parameter defines the maximum number of results to return. (e.g., 16 (default) returns 16 results, 50 returns 50 results). It ranges from 1 to 100. A TikTok Discover page holds about 100 videos in total.  |
| `start` | string |  | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 16 is the 2nd page of results, 32 is the 3rd page of results, etc.).  |
| `session_token` | string |  | Parameter defines the token that keeps the same TikTok session between searches. TikTok orders the videos differently for each session, so without it, the next pages can repeat videos of the previous ones. It's…  |

## Details

This endpoint extracts video results and engagement metrics directly from TikTok Discover pages. Queries require a topic keyword representing the Discover page slug, with optional parameters for country selection and result count. Responses contain video statistics, creator details, audio metadata, and pagination tokens.

### Use cases

- Track trending challenges and video concepts across specific geographic regions.
- Analyze hashtag performance and frequency across top-ranked category videos.
- Identify popular audio tracks featured in high-engagement posts.
- Evaluate creator audience size and engagement metrics for influencer research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/discover" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"gl": "us", "q": "tiktok trends"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the keyword of the TikTok Discover page. It's the last part of the page URL, with spaces or hyphens between words. For example, tiktok trends (or tiktok-trends) for https://www.tiktok.com/discover/tiktok-trends. Only letters, numbers, spaces and hyphens are supported, as in the page URL: use whats trending, not what's trending?. |
| `gl` | string | No | Parameter defines the country to use for the TikTok Discover search. It's a two-letter country code. (e.g., us for the United States (default), uk for United Kingdom, or fr for France). Head to the [Google countries page](https://serpapi.com/google-countries) for a full list of supported countries. |
| `start` | string | No | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 16 is the 2nd page of results, 32 is the 3rd page of results, etc.). |
| `num` | string | No | Parameter defines the maximum number of results to return. (e.g., 16 (default) returns 16 results, 50 returns 50 results). It ranges from 1 to 100. A TikTok Discover page holds about 100 videos in total. |
| `session_token` | string | No | Parameter defines the token that keeps the same TikTok session between searches. TikTok orders the videos differently for each session, so without it, the next pages can repeat videos of the previous ones. It's returned in serpapi_pagination.session_token, and the links of serpapi_pagination already include it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "search_metadata": {
    "created_at": "2026-12-27 18:35:13 UTC",
    "id": "6b315a61a20802e8618ef22e",
    "json_endpoint": "https://serpapi.com/searches/h0DaolLrBG0fnzC8o8uwHZF0UiHBLVXiotRTbsVhwS4/6b315a61a20802e8618ef22e.json",
    "markdown_endpoint": "https://serpapi.com/searches/h0DaolLrBG0fnzC8o8uwHZF0UiHBLVXiotRTbsVhwS4/6b315a61a20802e8618ef22e.md",
    "prettify_html_file": "https://serpapi.com/searches/h0DaolLrBG0fnzC8o8uwHZF0UiHBLVXiotRTbsVhwS4/6b315a61a20802e8618ef22e.prettify",
    "processed_at": "2026-12-27 18:35:13 UTC",
    "raw_html_file": "https://serpapi.com/searches/h0DaolLrBG0fnzC8o8uwHZF0UiHBLVXiotRTbsVhwS4/6b315a61a20802e8618ef22e.html",
    "status": "Success",
    "tiktok_discover_url": "https://www.tiktok.com/discover/tiktok-trends",
    "total_time_taken": 1.68
  },
  "search_parameters": {
    "engine": "tiktok_discover",
    "gl": "us",
    "q": "tiktok trends"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=tiktok_discover&gl=us&q=tiktok+trends&session_token=20261227183514BF7B56E6159828A568F5&start=16",
    "session_token": "20261227183514BF7B56E6159828A568F5"
  },
  "video_results": [
    {
      "author": {
        "followers": 291900,
        "following": 69,
        "id": "7494278529786840069",
        "likes": 16200000,
        "link": "https://www.tiktok.com/@angelaandchelsea",
        "name": "angela and chelsea",
        "thumbnail": "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/9adbb25ef938d36213ef7d201600b4eb~tplv-tiktokx-cropcenter:1080:1080.jpeg?dr=9640&refresh_token=280...",
        "username": "angelaandchelsea",
        "videos": 208
      },
      "bookmarks": 1579,
      "categories": [
        "Finger Dance & Basic Dance"
      ],
      "comments": 58,
      "description": "Aw yeah yeah yeahh 🔥🔥 | @Bareline Apparel #dance #tiktokdance #dancestolearn #dancetrend2026 #awyeahdancetrend",
      "duration": 15,
      "hashtags": [
        {
          "id": "5054",
          "link": "https://www.tiktok.com/tag/dance",
          "name": "dance"
        }
      ],
      "id": "7723375939161410817",
      "likes": 6455,
      "link": "https://www.tiktok.com/@angelaandchelsea/video/7723375939161410817",
      "mentions": [
        {
          "id": "7617954259002213390",
          "link": "https://www.tiktok.com/@barelineofficial",
          "username": "barelineofficial"
        }
      ],
      "music": {
        "author": "Guapgodkraft",
        "duration": 47,
        "id": "7681693967439661837",
        "link": "https://www.tiktok.com/music/guapgodkraft-aw-yea-philly-drill-7681693967439661837",
        "thumbnail": "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/04b37005934083201f174113376845f0~tplv-tiktokx-cropcenter:1080:1080.jpeg?dr=9640&refresh_toke...",
        "title": "Guapgodkraft Aw Yea Philly Drill"
      },
      "plays": 222000,
      "position": 1,
      "published_date": "2026-12-25T22:44:22Z",
      "shares": 390,
      "thumbnail": "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-p-0037/ooORaA8DwugIE4GBRBAMg9XQR7eezsd4MeGeFP~tplv-tiktokx-origin.image?dr=9636&x-expires=1798567200&x-sig..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `video_results[].id` | Unique numeric identifier for the video. |
| `video_results[].description` | Caption text and user-tagged hashtags accompanying the video. |
| `video_results[].plays` | Total number of times the video has been viewed. |
| `video_results[].likes` | Total count of likes registered on the video. |
| `video_results[].author.username` | Account handle of the creator who posted the video. |
| `video_results[].author.followers` | Total number of followers belonging to the video creator. |
| `video_results[].music.title` | Name of the audio track attached to the video. |
| `video_results[].hashtags[].name` | Label of a hashtag linked to the video. |
| `serpapi_pagination.session_token` | Identifier required in subsequent requests to maintain consistent result ordering. |

### Notes

- The query parameter accepts only letters, numbers, spaces, and hyphens matching the TikTok Discover URL path.
- Pagination requires passing the returned session_token alongside the start offset to prevent duplicate items across pages.
- The num parameter accepts values between 1 and 100, with Discover pages generally containing around 100 total videos.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok/discover.json`](../../../catalog/models/tiktok/discover.json) · Store page: https://www.sandbase.ai/model/tiktok/discover
