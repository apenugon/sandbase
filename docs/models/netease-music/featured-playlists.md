# NetEase Cloud Music Featured Playlists API: pricing, parameters and code examples

`netease-music/featured-playlists` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ffeatured-playlists#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List editor-curated playlists from NetEase Cloud Music for all music or filtered by category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ffeatured-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ffeatured-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/featured-playlists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/featured-playlists', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/featured-playlists", {});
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
	result, err := c.Run(ctx, "netease-music/featured-playlists", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/featured-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string |  | Tag, written in Chinese as on NetEase Cloud Music; playlist_tags lists them all. Leave it out for all music.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns high-quality playlists selected by platform editors, complete with curator details, play counts, bookmark totals, and tags. Requests can retrieve all genres or filter by a single Chinese category name. Responses deliver 20 playlists per page using token-based pagination.

### Use cases

- Discover editor-endorsed playlists across specific music styles and genres.
- Track engagement metrics like play counts and bookmarks for popular music collections.
- Display curated music recommendations and cover art in third-party applications.
- Analyze common tags and track quantities among top-ranked community playlists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/featured-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Tag, written in Chinese as on NetEase Cloud Music; playlist_tags lists them all. Leave it out for all music. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "featured_playlists",
  "count": 20,
  "next_page_token": "pt1.Q1dTIFW5G_C0QgbrB-rn_1yvtRb4UM2oc2PTEgKZnNq-rES2Dz6aJi9ROMNaWi2G1bzzPT-C0ySISQO0yH5qq3LFZVYydR57LUJ05aIlBStPqasONcvxZJ49da3n_95Y3Po-3HY9BGbd7gFQkWWVyBJ6n...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 81792,
      "collected_at": "2026-12-27T09:05:16+00:00",
      "cover_url": "https://p1.music.126.net/3DUsQdgYRUwlxzVrd11DIg==/109951165850294731.jpg",
      "creator_id": "1650191296",
      "creator_name": "蜜糖男孩",
      "description": "节奏布鲁斯（英语：Rhythm and Blues，简称：R&B或RnB，或作节奏蓝调 ），又称节奏怨曲，起源于20世纪40年代的非裔美国人社区。这个音乐术语最早由公告牌杂志（Billboard）于1940年代末提出。\n\n在近70年的发展里，它不断与各音乐元素交流融合，进而演变成当今乐坛最潮流的模样。\n\n不知道从...",
      "id": "2936255937",
      "platform": "netease_music",
      "play_count": 10856873,
      "rank": 1,
      "tags": [
        "欧美"
      ],
      "title": "倾吐隐秘情绪｜百位R&B歌手精选",
      "track_count": 300,
      "updated_at": "2026-10-16T08:04:38+00:00",
      "url": "https://music.163.com/#/playlist?id=2936255937"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed into page_token on the next request to fetch the subsequent page. |
| `results[].id` | Unique identifier of the playlist. |
| `results[].title` | Title of the playlist. |
| `results[].creator_name` | Display name of the playlist curator. |
| `results[].play_count` | Total lifetime plays accumulated by the playlist. |
| `results[].bookmark_count` | Total number of user favorites or saves for the playlist. |
| `results[].track_count` | Number of songs contained in the playlist. |
| `results[].tags[]` | Category and genre labels assigned to the playlist. |
| `results[].cover_url` | URL for the playlist cover image. |

### Notes

- Specify the category parameter in Chinese as labeled on NetEase Cloud Music, or omit it to browse all music.
- Each call returns 20 results per page.
- Provide next_page_token as page_token on the next call to fetch subsequent items with identical filters.
- The last page of results omits next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/featured-playlists.json`](../../../catalog/models/netease-music/featured-playlists.json) · Store page: https://www.sandbase.ai/model/netease-music/featured-playlists
