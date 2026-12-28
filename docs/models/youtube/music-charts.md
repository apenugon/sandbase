# YouTube Music Charts by Country API: pricing, parameters and code examples

`youtube/music-charts` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fmusic-charts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List official YouTube Music chart playlists by country code. Retrieve curated playlists for top tracks, music videos, and trending releases across supported regions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fmusic-charts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fmusic-charts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/music-charts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/music-charts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/music-charts", {});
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
	result, err := c.Run(ctx, "youtube/music-charts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/music-charts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Country of the charts, as a two-letter code; US when left out. One of AR, AU, BR, CA, CO, DE, FR, GB, ID, IN, JP, KR, MX, PL, TH, TR, UA, US, VN or ZA, the countries whose own charts YouTube shows on its music page.…  |

## Details

This endpoint returns regional YouTube Music chart playlists, including top songs, top videos, and trending music lists. It accepts an optional two-letter country code and a result limit parameter. When no country code is supplied, it defaults to charts for the United States.

### Use cases

- Track trending music playlists across specific geographic markets.
- Collect playlist identifiers and web addresses for country-level Top 100 song rankings.
- Monitor playlist metadata and cover art thumbnails for localized music charts.
- Feed localized music chart URLs into automated discovery dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/music-charts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country of the charts, as a two-letter code; US when left out. One of AR, AU, BR, CA, CO, DE, FR, GB, ID, IN, JP, KR, MX, PL, TH, TR, UA, US, VN or ZA, the countries whose own charts YouTube shows on its music page. Any other value returns 422. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "music_charts",
  "count": 11,
  "platform": "youtube",
  "results": [
    {
      "author_id": "UCrKZcyOJVWnJ60zM1XWllNw",
      "author_name": "YouTube Music Global Charts",
      "id": "PL4fGSI1pDJn6O1LS0XSdF3RyO0Rq_LDeI",
      "platform": "youtube",
      "playlist_id": "PL4fGSI1pDJn6O1LS0XSdF3RyO0Rq_LDeI",
      "thumbnail_url": "https://i.ytimg.com/vi/aAkMkVFwAoo/hqdefault.jpg?sqp=-oaymwEXCOADEI4CSFryq4qpAwkIARUAAIhCGAE=&rs=AOn4CLCk6avi68CpQc4M84cc0x2bI2sQQQ",
      "title": "Top 100 Songs United States",
      "type": "playlist",
      "updated_text": "Updated today",
      "url": "https://www.youtube.com/playlist?list=PL4fGSI1pDJn6O1LS0XSdF3RyO0Rq_LDeI"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of chart playlist items returned in the response. |
| `results[].title` | Name of the chart playlist, showing the chart category and target country. |
| `results[].playlist_id` | Unique YouTube playlist identifier. |
| `results[].url` | Direct URL to view the chart playlist on YouTube. |
| `results[].thumbnail_url` | URL pointing to the cover image of the playlist. |
| `results[].author_name` | Channel name of the account that curated the playlist. |
| `results[].updated_text` | Human-readable string indicating how recently the chart was refreshed. |
| `results[].type` | Item category indicator, which is playlist for chart listings. |

### Notes

- The country parameter only supports 20 two-letter codes (AR, AU, BR, CA, CO, DE, FR, GB, ID, IN, JP, KR, MX, PL, TH, TR, UA, US, VN, ZA); any other code results in a 422 error.
- If the country parameter is omitted, results default to US charts.
- The limit parameter caps the returned items at the specified integer without fetching additional pages.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/music-charts.json`](../../../catalog/models/youtube/music-charts.json) · Store page: https://www.sandbase.ai/model/youtube/music-charts
