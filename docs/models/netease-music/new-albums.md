# NetEase Cloud Music New Albums API: pricing, parameters and code examples

`netease-music/new-albums` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fnew-albums#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List newly released albums on NetEase Cloud Music filtered by regional market. Returns album titles, artists, record labels, release timestamps, and track counts with token-based pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fnew-albums#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fnew-albums#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/new-albums"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/new-albums', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/new-albums", {});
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
	result, err := c.Run(ctx, "netease-music/new-albums", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/new-albums` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Music from: all (default), chinese, western, japanese or korean.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint lists new music albums and singles on NetEase Cloud Music. It accepts an optional regional filter to isolate Chinese, Western, Japanese, or Korean releases, along with a pagination token for retrieving subsequent pages. Each record provides metadata including artist names, record labels, track totals, and cover artwork links.

### Use cases

- Track newly released music across specific regional markets like Korean or Japanese music.
- Monitor new releases from specific record labels and distribution companies.
- Populate music discovery feeds with the latest album and single releases.
- Build automated catalogs of new releases and their associated artist identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/new-albums" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Music from: all (default), chinese, western, japanese or korean. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "new_albums",
  "count": 20,
  "next_page_token": "pt1.BhOewz-pW6YWmazU-RJTw7_hqwMx3I8aHL6z1AP8KqKX4T08KOnI21HnrcDWH3YPDI_7AEa4FU34HLxF0NVmxlBM-VG6CnQsI1fftPsx2XwiKnEZxqFcYwqYP6NIvFSe2tPMMMrK4Ul8msg8cs5lU6-oQ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_type": "专辑",
      "artist_ids": [
        "131577051"
      ],
      "artists": [
        "Yokoò"
      ],
      "collected_at": "2026-12-27T09:05:21+00:00",
      "company": "华纳音乐",
      "cover_url": "https://p1.music.126.net/pahVqmUNkgm79t5kVns5-g==/109951174516010888.jpg",
      "id": "617377082",
      "platform": "netease_music",
      "published_at": "2027-01-08T16:00:00+00:00",
      "rank": 1,
      "sub_type": "录音室版",
      "title": "Reflections from the Winter Belvedere",
      "track_count": 65,
      "url": "https://music.163.com/#/album?id=617377082"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque token to supply in the next request to fetch the following page. |
| `results[].id` | Unique identifier for the album. |
| `results[].title` | Title of the album or single. |
| `results[].artists[]` | Names of artists credited on the release. |
| `results[].artist_ids[]` | Unique identifiers corresponding to the credited artists. |
| `results[].company` | Record company or label associated with the release. |
| `results[].published_at` | ISO 8601 timestamp indicating when the release became available. |
| `results[].track_count` | Total count of tracks included in the release. |
| `results[].cover_url` | Direct URL to the album cover image. |

### Notes

- The area parameter accepts all, chinese, western, japanese, or korean, defaulting to all.
- Each page yields 20 album records.
- To access subsequent pages, supply the next_page_token string into the page_token parameter while retaining identical filter values.
- The final page omits the next_page_token field.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/new-albums.json`](../../../catalog/models/netease-music/new-albums.json) · Store page: https://www.sandbase.ai/model/netease-music/new-albums
