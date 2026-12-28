# NetEase Cloud Music Digital Album Sales API: pricing, parameters and code examples

`netease-music/digital-album-sales` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fdigital-album-sales#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get daily rankings of best-selling digital albums and singles on NetEase Cloud Music with sales volumes and certification statuses.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fdigital-album-sales#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fdigital-album-sales#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/digital-album-sales"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/digital-album-sales', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/digital-album-sales", {});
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
	result, err := c.Run(ctx, "netease-music/digital-album-sales", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/digital-album-sales` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `album_type` | string |  | What to rank: album (default) or single.  |

## Details

This endpoint returns current top-selling digital music releases on NetEase Cloud Music, including rank movements, unit sales, and certifications. Users can filter by full albums or standalone singles and specify an optional output limit.

### Use cases

- Track daily sales performance and chart positioning for new digital releases.
- Monitor certification milestones earned by specific recording artists.
- Compare sales volume discrepancies between complete albums and individual singles.
- Analyze retail pricing patterns among leading digital music releases in China.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/digital-album-sales" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `album_type` | string | No | What to rank: album (default) or single. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "digital_album_sales",
  "count": 20,
  "platform": "netease_music",
  "results": [
    {
      "artist_name": "华晨宇",
      "certification": "collectionDiamond",
      "collected_at": "2026-12-27T09:05:22+00:00",
      "cover_url": "https://p4.music.126.net/cpppq3vKqjQ5YwzNYM_C7Q==/109951168244956668.jpg",
      "id": "156507145",
      "platform": "netease_music",
      "price_cny": 27,
      "rank": 1,
      "rank_change": 0,
      "sales_count": 246,
      "title": "希忘Hope",
      "url": "https://music.163.com/#/album?id=156507145"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of chart entries returned in the response. |
| `results[].rank` | The current chart position on the daily sales board. |
| `results[].rank_change` | The change in position relative to the previous chart cycle. |
| `results[].title` | The title of the album or single. |
| `results[].artist_name` | The name of the artist or group associated with the release. |
| `results[].sales_count` | The quantity of digital copies sold during the measurement window. |
| `results[].price_cny` | The retail cost of the digital release in Chinese Yuan. |
| `results[].certification` | The sales achievement level assigned to the release by the platform. |
| `results[].url` | The web link to the release on NetEase Cloud Music. |

### Notes

- Set album_type to 'album' or 'single' to select the target leaderboard; defaults to 'album' when omitted.
- The limit parameter accepts an integer of 1 or greater to restrict the number of entries returned.
- Each query outputs approximately 20 items by default.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/digital-album-sales.json`](../../../catalog/models/netease-music/digital-album-sales.json) · Store page: https://www.sandbase.ai/model/netease-music/digital-album-sales
