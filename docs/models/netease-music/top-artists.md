# NetEase Cloud Music Popular Artists API: pricing, parameters and code examples

`netease-music/top-artists` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ftop-artists#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the top 100 popular artists on NetEase Cloud Music along with their ranking, song counts, and album counts. Accepts an optional pagination token to navigate through pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftop-artists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftop-artists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/top-artists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/top-artists', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/top-artists", {});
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
	result, err := c.Run(ctx, "netease-music/top-artists", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/top-artists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns the top 100 artists on NetEase Cloud Music ranked by popularity. Each record includes the artist's identifier, name, alternative names, image URL, and total catalog counts. Requests accept an optional page token to view results beyond the initial set.

### Use cases

- Track popular artist rankings to identify trending performers in Chinese streaming music.
- Populate music discovery interfaces with leading artists and profile images.
- Compare total catalog sizes by evaluating song and album counts for prominent performers.
- Analyze alias usage and localized stage names for international artists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/top-artists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_artists",
  "count": 20,
  "next_page_token": "pt1.0GF6TmbmRvxE1NFalxd1ANaqK5hqfDFNaY78P2wm5KUTRKdPnjrzjLPyoNzjmTtOvXAcrN7Sa8eiUrUJTuk1foibPY-ktAGHpg7ZZBQrPx7XS9P30j7G6oUQsrBhFBDhG5OX3g3K5Q6svQZGtpdMC4fh1...",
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
      "avatar_url": "https://p2.music.126.net/78q0jUUJ0h08GxAs2G-tCA==/109951168529051968.jpg",
      "collected_at": "2026-12-27T09:05:13+00:00",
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
| `count` | The number of artist records returned in the current page. |
| `next_page_token` | The pagination token to pass in the next request to fetch the subsequent page. |
| `pagination.has_more` | Indicates whether additional pages of results remain. |
| `results[].rank` | The numerical popularity rank of the artist. |
| `results[].id` | The unique identifier of the artist on NetEase Cloud Music. |
| `results[].display_name` | The primary display name of the artist. |
| `results[].aliases[]` | Alternative stage names or Romanized names associated with the artist. |
| `results[].song_count` | The total number of tracks listed under the artist. |
| `results[].album_count` | The total number of albums associated with the artist. |
| `results[].avatar_url` | The direct web URL to the artist profile image. |

### Notes

- Omit page_token on the initial request to retrieve the first page.
- Each page delivers 20 artists, covering up to 100 top artists across 5 pages.
- Pass next_page_token directly into page_token for subsequent requests; the final page contains no next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/top-artists.json`](../../../catalog/models/netease-music/top-artists.json) · Store page: https://www.sandbase.ai/model/netease-music/top-artists
