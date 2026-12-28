# SoundCloud Album Search API: pricing, parameters and code examples

`soundcloud/search-albums` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fsearch-albums#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

Search for SoundCloud albums matching a specified keyword query. Returns album metadata, track totals, artist details, and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-albums#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-albums#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/search-albums", "keyword": "jazz"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/search-albums', {'keyword': 'jazz'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/search-albums", {
  "keyword": "jazz"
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
	result, err := c.Run(ctx, "soundcloud/search-albums", sandbase.Params{
		"keyword": "jazz",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/search-albums` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to look for in albums, such as jazz, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves SoundCloud albums that match a designated keyword search. It provides album titles, durations, track counts, artist information, and cover artwork URLs. Results return 20 albums per page along with pagination tokens for loading more items.

### Use cases

- Discover full-length music releases and compilations within specific genres.
- Collect album IDs to query corresponding user engagement lists such as likers.
- Track engagement numbers such as like counts and repost counts across albums.
- Index artist discographies and album artwork for cataloging applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/search-albums" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "jazz"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to look for in albums, such as jazz, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_albums",
  "count": 20,
  "next_page_token": "pt1.TrKrWbJnkJEOxJOevWUX7Cv1n_s8A0kFbxg7kMX45sFMangv1qwcR8djgcm-8UwPLUGRjJ8bhs5hVbt9MHI-VmviHQbDJ8D6AFypXCnzAVbYbkvZvLVUFLxSXOQt6Ck4OQxBIQYGVZdAFQ66AS8DktWXZ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_id": "764783815",
      "artist_name": "Lofi Fruits",
      "artist_url": "https://soundcloud.com/lofifruitsmusic",
      "artist_verified": false,
      "artwork_url": "https://i1.sndcdn.com/artworks-2f1c86b1-e4e6-4c29-b2c6-7ea964511a92-0-large.jpg",
      "duration_sec": 7299,
      "duration_seconds": 7299,
      "genre": "Easy Listening",
      "id": "1295993371",
      "is_album": true,
      "like_count": 1863,
      "platform": "soundcloud",
      "posted_at": "2021-08-06T00:00:00+00:00",
      "repost_count": 42,
      "text": "Thank you for listening to Lofi Fruits Music – Relaxing Jazz Music album!\n\nListen to the album here: https://lnk.to/RelaxingJazzMusic\n\n🍉 𝐅𝐨𝐥𝐥𝐨𝐰 Lofi Fruits ❱...",
      "title": "Relaxing Jazz Music",
      "track_count": 190,
      "url": "https://soundcloud.com/lofifruitsmusic/sets/relaxing-jazz-music-4"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the album. |
| `results[].title` | The title of the album. |
| `results[].artist_name` | The name of the artist who uploaded the album. |
| `results[].track_count` | The total number of tracks included in the album. |
| `results[].duration_seconds` | The total playback length of the album in seconds. |
| `results[].like_count` | The number of times users have liked the album. |
| `results[].repost_count` | The number of times users have reposted the album. |
| `results[].artwork_url` | The direct image URL for the album cover art. |
| `next_page_token` | A token passed to subsequent requests to fetch the next page of results. |

### Notes

- The keyword parameter accepts query strings up to 100 characters in length.
- Each page returns up to 20 album records.
- To retrieve subsequent pages, pass the received next_page_token value into the page_token parameter without modifying other inputs.
- The final page of results does not return a next_page_token.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/search-albums.json`](../../../catalog/models/soundcloud/search-albums.json) · Store page: https://www.sandbase.ai/model/soundcloud/search-albums
