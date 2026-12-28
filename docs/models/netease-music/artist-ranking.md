# NetEase Cloud Music Top Artist Charts API: pricing, parameters and code examples

`netease-music/artist-ranking` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fartist-ranking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the top 100 artists on NetEase Cloud Music for a selected geographic region. Accepts a target region parameter to view Chinese, Western, Korean, or Japanese music rankings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/artist-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/artist-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/artist-ranking", {});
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
	result, err := c.Run(ctx, "netease-music/artist-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/artist-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Which chart: chinese (default), western, korean or japanese.  |

## Details

Retrieve the current top 100 artist ranking on NetEase Cloud Music by region. Each entry contains current rank, previous chart position, heat score, album totals, and song counts. The query requires selecting an area such as Chinese, Western, Korean, or Japanese, defaulting to Chinese when omitted.

### Use cases

- Track regional popularity shifts and momentum for recording artists across key markets.
- Identify rising musicians by evaluating current rank against previous chart positions.
- Compare catalog size against heat scores to study engagement per released track.
- Populate regional music discovery feeds and industry ranking dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/artist-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Which chart: chinese (default), western, korean or japanese. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_ranking",
  "count": 100,
  "platform": "netease_music",
  "results": [
    {
      "album_count": 75,
      "aliases": [
        "JJ Lin"
      ],
      "avatar_url": "https://p1.music.126.net/78q0jUUJ0h08GxAs2G-tCA==/109951168529051968.jpg",
      "collected_at": "2026-12-27T09:05:12+00:00",
      "display_name": "林俊杰",
      "heat_score": 63769001,
      "id": "3684",
      "platform": "netease_music",
      "previous_rank": 0,
      "rank": 1,
      "song_count": 605,
      "url": "https://music.163.com/#/artist?id=3684"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of ranked artists returned in the response. |
| `results[].rank` | The current position of the artist on the regional chart. |
| `results[].previous_rank` | The position of the artist in the prior chart period, where 0 indicates a new entry or previously unranked artist. |
| `results[].display_name` | The primary name of the artist as shown on the platform. |
| `results[].aliases[]` | Alternate names, stage names, or romanized spellings for the artist. |
| `results[].heat_score` | The platform metric representing listener activity and popularity for the artist. |
| `results[].song_count` | The total number of tracks associated with the artist on the platform. |
| `results[].album_count` | The total number of albums associated with the artist on the platform. |

### Notes

- The area parameter accepts only chinese, western, korean, or japanese, and defaults to chinese if left blank.
- Responses return a fixed list of the top 100 entries without pagination.
- The collected_at timestamp reflects when the snapshot of the chart data was gathered.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/artist-ranking.json`](../../../catalog/models/netease-music/artist-ranking.json) · Store page: https://www.sandbase.ai/model/netease-music/artist-ranking
