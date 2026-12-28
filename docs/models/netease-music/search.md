# NetEase Cloud Music Catalog Search API: pricing, parameters and code examples

`netease-music/search` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fsearch#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search NetEase Cloud Music for songs, playlists, artists, and albums using text queries. Returns matching track and collection metadata including item identifiers, artists, album names, and duration.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/search", "keyword": "周杰伦"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/search', {'keyword': '周杰伦'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/search", {
  "keyword": "周杰伦"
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
	result, err := c.Run(ctx, "netease-music/search", sandbase.Params{
		"keyword": "周杰伦",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search text, 1 to 100 characters: a song, artist or album name, or words from a playlist.  |
| `page_token` | string |  | Page token for search: pass back the previous page's next_page_token; leave it out for the first page.  |
| `search_type` | string |  | What to search: song (default), playlist, artist or album.  |

## Details

This endpoint queries the NetEase Cloud Music database across songs, playlists, artists, or albums using a keyword string. It returns metadata arrays containing titles, IDs, album details, and VIP access flags. Pagination uses page tokens for up to 20 pages of results.

### Use cases

- Find song identifiers to look up track details and user comments.
- Locate user playlists and their track counts using thematic keywords.
- Look up artist catalogs and album identifiers for music discovery tools.
- Check whether specific audio tracks require VIP account status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "周杰伦"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search text, 1 to 100 characters: a song, artist or album name, or words from a playlist. |
| `page_token` | string | No | Page token for search: pass back the previous page's next_page_token; leave it out for the first page. |
| `search_type` | string | No | What to search: song (default), playlist, artist or album. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 30,
  "next_page_token": "pt1.iGGECh_iM8qHqAFHZE0aSK_CyQ5SBdPo413_L8hMfl3io0_T-2CPRPfGZYND2vhwfU_VbuRjs1HhDW5QrjOR5fPDMr5DoGkNyDhnUOG0qO_6c71w3Apj9cBLMsueMvZJAkQ-CdyJRexfxDeZvZA_mRXyM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_id": "36412633",
      "album_name": "中国新歌声第二季 第13期",
      "artist_ids": [
        "6452"
      ],
      "artists": [
        "周杰伦"
      ],
      "cover_url": "https://p1.music.126.net/yD9vbpuILH-tqNRIaP640g==/109951163038292176.jpg",
      "duration_ms": 239000,
      "id": "509781655",
      "is_vip": true,
      "platform": "netease_music",
      "published_at": "2017-10-03T16:00:00+00:00",
      "rank": 1,
      "subtitle": "中国新歌声第二季 第13期",
      "title": "想你就写信 (Live)",
      "type": "song",
      "url": "https://music.163.com/#/song?id=509781655"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the song, playlist, artist, or album. |
| `results[].title` | Title of the song, album, or playlist. |
| `results[].type` | Content category of the item, such as song or playlist. |
| `results[].artists[]` | Names of the artists credited on the track. |
| `results[].album_name` | Title of the album that contains the track. |
| `results[].duration_ms` | Length of the audio track in milliseconds. |
| `results[].is_vip` | Indicates whether the track requires a VIP subscription. |
| `next_page_token` | Token to pass in the page_token field of the next request to fetch the subsequent page. |
| `pagination.has_more` | Flag indicating whether additional result pages are available. |

### Notes

- The search_type parameter accepts song (default), playlist, artist, or album.
- Each page returns up to 30 items, and search queries support a maximum of 20 pages.
- To fetch subsequent pages, supply the next_page_token value as page_token on the next request.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/search.json`](../../../catalog/models/netease-music/search.json) · Store page: https://www.sandbase.ai/model/netease-music/search
