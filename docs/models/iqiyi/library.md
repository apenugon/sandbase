# iQIYI Catalog Filter API: pricing, parameters and code examples

`iqiyi/library` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Flibrary#inspect)

**Price:** $0.061791 per run in this example (actual price may vary) · **Modes:** sync

List titles from the iQIYI catalog filtered by category, release year, access tier, and sorting preference. Returns video metadata such as cast lists, episode counts, ratings, and streaming links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.061791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.061791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Flibrary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Flibrary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/library"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/library', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/library", {});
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
	result, err := c.Run(ctx, "iqiyi/library", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/library` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | popular (default), newest or rating.  |
| `year` | string |  | Keep one release year, four digits, such as 2026.  |
| `access` | string |  | Who can watch: all (default), free, paid or vip.  |
| `category` | string |  | tv_series (default), movie, documentary, animation, variety_shows or kids.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns media titles available on iQIYI matching selected catalog criteria. Callers can filter items by genre category, release year, and viewing access level, with sorting options for popularity, recency, and rating. Responses provide details including episode availability, cast members, plot summaries, and cover artwork.

### Use cases

- Tracking new drama series and movie releases on iQIYI for specific release years.
- Auditing free-to-watch versus VIP-gated catalog selections across genres.
- Extracting cast listings and synopses to build third-party streaming guides.
- Monitoring popular animation and variety show rankings across the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/library" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `access` | string | No | Who can watch: all (default), free, paid or vip. |
| `category` | string | No | tv_series (default), movie, documentary, animation, variety_shows or kids. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | popular (default), newest or rating. |
| `year` | string | No | Keep one release year, four digits, such as 2026. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "library",
  "count": 33,
  "next_page_token": "pt1.tCTebGz0pcF5BsT0IC6lHuRXPqJPXTzuMxtws8blXwh8RF6GFzpOSJC0OSoQccLdRC7so7kb6B6r1Du50SnP8AVB3GjHMmkcskcIP6diFDiEXUMzOaHneP6NVykvQDQrF2UuhDylUzMw7KMWyFKjyShcS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "iqiyi",
  "results": [
    {
      "album_id": "2832146796149801",
      "cast_names": [
        "王阳"
      ],
      "category_id": "2",
      "description": "冷静理智的检察官徐如林在一次庭审中重逢了昔日徒弟罗迅，已经身为律师的罗迅与师父针锋相对，成了一对知己知彼的敌手。三年前因一桩旧案，罗迅离开检察院。她再次归来带着一个清晰的目标：打败徐如林。而徐如林坦然接招，二人屡屡交手。随着再遇与对垒，罗迅逐渐意识到徐如林的良苦用心，二人对峙的尖刺被软化，误会逐渐消融。徐如林看到...",
      "episode_available_count": 20,
      "episode_count": 30,
      "highlight": "辩非胜负 诉为人心",
      "image_url": "https://pic6.iqiyipic.com/image/20261214/c3/5f/a_100598193_m_601_m7.jpg",
      "is_vip": false,
      "platform": "iqiyi",
      "rank": 1,
      "rating": 0,
      "rating_scale": 10,
      "release_date": "2026-12-23",
      "title": "心诉",
      "url": "https://www.iqiyi.com/v_1f4nyu05vso.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].album_id` | Unique platform identifier for the title or series. |
| `results[].title` | Display name of the video or series. |
| `results[].cast_names[]` | Name of an actor or performer featured in the title. |
| `results[].episode_available_count` | Number of episodes currently accessible to viewers. |
| `results[].episode_count` | Total planned or listed episode count for the series. |
| `results[].is_vip` | Indicates whether viewing requires a VIP subscription tier. |
| `results[].release_date` | Original release date formatted as YYYY-MM-DD. |
| `results[].url` | Direct link to the title page on iQIYI. |
| `next_page_token` | Cursor token to supply as page_token in the following call to retrieve subsequent results. |

### Notes

- To request subsequent pages, pass the returned next_page_token string into the page_token parameter while keeping all other parameters unchanged.
- The year parameter accepts a single four-digit calendar year string.
- The last page of results contains no next_page_token and sets pagination.has_more to false.

### Pricing

$0.061791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/library.json`](../../../catalog/models/iqiyi/library.json) · Store page: https://www.sandbase.ai/model/iqiyi/library
