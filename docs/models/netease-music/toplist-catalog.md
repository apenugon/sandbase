# NetEase Cloud Music Chart Directory API: pricing, parameters and code examples

`netease-music/toplist-catalog` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ftoplist-catalog#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List official charts from NetEase Cloud Music, including play counts, subscriber counts, and preview tracks, filtered optionally by Chinese keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftoplist-catalog#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftoplist-catalog#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/toplist-catalog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/toplist-catalog', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/toplist-catalog", {});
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
	result, err := c.Run(ctx, "netease-music/toplist-catalog", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/toplist-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Part of the chart's name, written in Chinese; leave it out for all charts.  |

## Details

This endpoint retrieves the catalog of official NetEase Cloud Music charts alongside metrics such as play counts and track totals. It also provides the top three songs featured on each chart. Requests can filter charts by title using Chinese keywords or restrict result counts.

### Use cases

- Discover trending NetEase Cloud Music charts to identify regional listening trends.
- Retrieve chart identifiers to query their full song catalogs via playlist endpoints.
- Monitor play counts and subscriber engagement across different official rankings.
- Inspect the top three tracks on leading charts to survey current hits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/toplist-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of the chart's name, written in Chinese; leave it out for all charts. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "toplist_catalog",
  "count": 66,
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 4245526,
      "collected_at": "2026-12-27T09:05:14+00:00",
      "cover_url": "https://p1.music.126.net/rIi7Qzy2i2Y_1QD7cd0MYA==/109951170048506929.jpg",
      "description": "云音乐中每天热度上升最快的100首单曲，每日更新。",
      "id": "19723756",
      "platform": "netease_music",
      "play_count": 6547448320,
      "rank": 1,
      "title": "飙升榜",
      "top_tracks": [
        {
          "artist": "知晏",
          "title": "因为你还喜欢"
        }
      ],
      "toplist_type": "S",
      "track_count": 100,
      "update_frequency": "刚刚更新",
      "updated_at": "2026-12-27T05:46:26+00:00",
      "url": "https://music.163.com/#/discover/toplist?id=19723756"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of charts returned in the response. |
| `results[].id` | Unique identifier for the chart playlist. |
| `results[].title` | Official name of the chart. |
| `results[].play_count` | Cumulative streaming count for the chart playlist. |
| `results[].bookmark_count` | Total number of user saves or favorites for the chart. |
| `results[].track_count` | Total number of tracks included in the chart. |
| `results[].top_tracks[].artist` | Name of the performer for a top-three track. |
| `results[].top_tracks[].title` | Song title for a top-three track. |

### Notes

- Chart name filters via keyword require Chinese characters.
- Setting limit caps the maximum number of items returned in results.
- Omitting all parameters returns the full catalog of charts.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/toplist-catalog.json`](../../../catalog/models/netease-music/toplist-catalog.json) · Store page: https://www.sandbase.ai/model/netease-music/toplist-catalog
