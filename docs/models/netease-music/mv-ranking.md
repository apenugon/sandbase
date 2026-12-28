# NetEase Cloud Music Video Chart API: pricing, parameters and code examples

`netease-music/mv-ranking` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fmv-ranking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List ranked music videos from NetEase Cloud Music for all regions or a specific territory. Accepts an area filter and returns rankings, play counts, and heat scores.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fmv-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fmv-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/mv-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/mv-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/mv-ranking", {});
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
	result, err := c.Run(ctx, "netease-music/mv-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/mv-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Which chart: all (default), mainland, hk_tw (Hong Kong and Taiwan), western, japanese or korean.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

Retrieve ranked music videos from NetEase Cloud Music across up to two pages of results. The endpoint accepts an optional geographical area filter such as mainland China, Hong Kong and Taiwan, western regions, Japan, or Korea. Responses include current ranking, prior ranking, artist identifiers, total play count, and heat scores.

### Use cases

- Track trending music videos and chart position movements across East Asian and Western music markets.
- Monitor view counts and heat scores for new video releases by specific artists.
- Aggregate regional music video popularity data into external reporting dashboards.
- Identify rising artists on NetEase Cloud Music to guide catalog and playlist curation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/mv-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Which chart: all (default), mainland, hk_tw (Hong Kong and Taiwan), western, japanese or korean. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "mv_ranking",
  "count": 30,
  "next_page_token": "pt1.SPkyxpQ5_T1qrBUpP7BK--drRqF0lJKY7ZN9SlXjSuPXUls1LXxc9GlN-HMkqg_JUtE3E8AcVMB_3V0UMaTcf7tDFWyHwX43rzqdDNebXxYY_DddvAzP4Rt6R5DzKABl0yzwcChuzaIViNTzH212-bXjR...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "artist_id": "30471229",
      "artist_name": "宋雨琦",
      "collected_at": "2026-12-27T09:05:26+00:00",
      "cover_url": "https://p1.music.126.net/RkT_yCw3iIRN0VkRh4W5rQ==/109951174513141379.jpg",
      "heat_score": 18,
      "id": "234837589",
      "platform": "netease_music",
      "play_count": 8075,
      "previous_rank": 1,
      "rank": 1,
      "title": "燕尾蝶(女也 2 Herstory 2 with Mayday)",
      "url": "https://music.163.com/#/mv?id=234837589"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Current position of the music video on the chart. |
| `results[].previous_rank` | Prior position of the music video on the chart. |
| `results[].title` | Title of the music video. |
| `results[].artist_name` | Name of the performing artist. |
| `results[].artist_id` | Platform identifier for the artist. |
| `results[].heat_score` | Calculated popularity score for the video on the platform. |
| `results[].play_count` | Total recorded views for the video. |
| `results[].url` | Direct link to the music video on NetEase Cloud Music. |
| `next_page_token` | Token to pass as page_token in the next request to fetch the second page. |
| `pagination.has_more` | Boolean indicating whether further results exist. |

### Notes

- The chart yields up to 50 videos spread across a maximum of two pages.
- Accepted values for area are all, mainland, hk_tw, western, japanese, and korean.
- Omit page_token for the first request, and pass next_page_token as page_token with the same area filter for the second page.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/mv-ranking.json`](../../../catalog/models/netease-music/mv-ranking.json) · Store page: https://www.sandbase.ai/model/netease-music/mv-ranking
