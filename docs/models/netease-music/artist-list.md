# NetEase Cloud Music Artists by Category API: pricing, parameters and code examples

`netease-music/artist-list` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fartist-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List NetEase Cloud Music artists filtered by geographic region, artist type, and name initial.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/artist-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/artist-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/artist-list", {});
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
	result, err := c.Run(ctx, "netease-music/artist-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/artist-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Where the artist is from: all (default), chinese, western, japanese, korean or other.  |
| `initial` | string |  | First letter of the artist's name, A to Z, or # for names that start with something else; leave it out for all.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |
| `artist_type` | string |  | Kind of artist: all (default), male, female or band.  |

## Details

This endpoint returns paginated lists of artists from NetEase Cloud Music along with their song counts, album counts, and profile links. Users can filter results by origin area, artist type, and the starting character of the artist's name. Each response delivers up to 30 artists per call.

### Use cases

- Track top-ranking artists within specific music regions like Chinese or Western markets.
- Populate artist directories categorized by band, male, or female performers.
- Build an alphabetical index of musicians with their song and album totals.
- Monitor changes in artist catalog sizes across different regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/artist-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Where the artist is from: all (default), chinese, western, japanese, korean or other. |
| `artist_type` | string | No | Kind of artist: all (default), male, female or band. |
| `initial` | string | No | First letter of the artist's name, A to Z, or # for names that start with something else; leave it out for all. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_list",
  "count": 30,
  "next_page_token": "pt1.8rJLNKCzaQSJS2sNiBdfwQEqB3VIyumKuoqi9vK5B1nEuLrVDvg5iSPDiZczPuxUhElE8Bw0mII42dfIelqRdlLHkr4olJboQlsGwmLJFumbQGGRurDLmDPMJeVOFT7J0bl6EgZvdhzCckeLtVMmukdW7...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_count": 75,
      "aliases": [
        "JJ Lin"
      ],
      "avatar_url": "https://p1.music.126.net/78q0jUUJ0h08GxAs2G-tCA==/109951168529051968.jpg",
      "collected_at": "2026-12-27T09:05:11+00:00",
      "display_name": "林俊杰",
      "id": "3684",
      "platform": "netease_music",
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
| `count` | The number of artist entries returned in the current page. |
| `next_page_token` | The token required to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of artists remain to be retrieved. |
| `results[].id` | The unique numeric identifier of the artist on NetEase Cloud Music. |
| `results[].display_name` | The primary public name of the artist. |
| `results[].aliases` | Alternative names or romanized spellings associated with the artist. |
| `results[].album_count` | The total number of albums credited to the artist. |
| `results[].song_count` | The total number of tracks credited to the artist. |
| `results[].rank` | The relative ranking position of the artist within the selected category. |
| `results[].url` | The web address of the artist's profile on NetEase Cloud Music. |

### Notes

- Pagination requires passing the previous response's next_page_token into page_token alongside identical filter values.
- Each response returns up to 30 artist records per page.
- The initial parameter accepts a single letter from A to Z or # for names starting with symbols or numbers.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/artist-list.json`](../../../catalog/models/netease-music/artist-list.json) · Store page: https://www.sandbase.ai/model/netease-music/artist-list
