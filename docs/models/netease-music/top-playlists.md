# NetEase Cloud Music Popular Playlists API: pricing, parameters and code examples

`netease-music/top-playlists` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ftop-playlists#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked and trending playlists on NetEase Cloud Music across all categories or filtered by a specific music genre.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftop-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftop-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/top-playlists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/top-playlists', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/top-playlists", {});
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
	result, err := c.Run(ctx, "netease-music/top-playlists", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/top-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string |  | Playlist category, written in Chinese as on NetEase Cloud Music; leave it out for all music.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns popular playlists on NetEase Cloud Music, providing 20 results per page with creator profiles, play counts, bookmark metrics, and genre tags. Requests can target a specific Chinese genre category or leave the category blank to retrieve overall popular lists. Pagination is managed through cursor tokens returned with each page.

### Use cases

- Track top-performing playlists across genres such as Rap, J-Pop, and R&B.
- Monitor play count and bookmark growth to identify trending music collections.
- Analyze curation patterns by inspecting playlist descriptions, track counts, and assigned tags.
- Power discovery feeds with popular playlists filtered by user-selected categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/top-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Playlist category, written in Chinese as on NetEase Cloud Music; leave it out for all music. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_playlists",
  "count": 20,
  "next_page_token": "pt1.uGD3zFJMO5geiCfOTN3tGYUzMT1U0EYtl6LqkCeaBLs2ahupNeMP2fsRGvzWp77Bl_L-fZFBbsI9tBcW3Gysnm9qtSFcVtANEzGddv48m84zVeC61fSgCrkZq7Ck0gBCpJYzZpF4KnN5BSspOW1WG1hrq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 129,
      "collected_at": "2026-12-27T09:05:15+00:00",
      "comment_count": 2,
      "cover_url": "https://p1.music.126.net/GAfMpmsPAdZq-53WS6GqpA==/109951174100331187.jpg",
      "creator_id": "1402401358",
      "creator_name": "卖黑椒买黑胶",
      "description": "粉色的特调，粗粝的黑柏油\n爵士说唱的温度，恰在于这种反差\n\n一半街头烟火，一半咖啡慵懒\n适合独自散步、发呆、看落叶的午后\n\n\n\n\n 秋风落叶，音符微醺",
      "id": "18480969427",
      "platform": "netease_music",
      "play_count": 42716,
      "rank": 1,
      "tags": [
        "说唱"
      ],
      "title": "秋日逃离 | 藏在街头的 Lo-fi 咖啡馆",
      "track_count": 24,
      "updated_at": "2026-10-17T07:36:38+00:00",
      "url": "https://music.163.com/#/playlist?id=18480969427"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the playlist. |
| `results[].title` | Title of the playlist. |
| `results[].rank` | Popularity ranking position of the playlist. |
| `results[].creator_name` | Display name of the user who assembled the playlist. |
| `results[].play_count` | Total stream count for the playlist. |
| `results[].bookmark_count` | Number of users who have saved the playlist to their library. |
| `results[].track_count` | Total number of audio tracks contained in the playlist. |
| `results[].tags[]` | Classification labels and mood tags assigned to the playlist. |
| `next_page_token` | Pagination token to provide as page_token in the subsequent request to fetch the next 20 items. |

### Notes

- The category parameter requires Chinese text matching the platform's official category naming, or can be omitted to view all categories.
- Each call returns up to 20 playlist items.
- To paginate, provide the next_page_token string as the page_token parameter in the following request using identical filter parameters.
- When the final page of results is reached, next_page_token is absent.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/top-playlists.json`](../../../catalog/models/netease-music/top-playlists.json) · Store page: https://www.sandbase.ai/model/netease-music/top-playlists
