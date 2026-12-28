# NetEase Cloud Music User Playlists API: pricing, parameters and code examples

`netease-music/creator-playlists` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fcreator-playlists#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List public playlists created and saved by a NetEase Cloud Music user using their user ID or profile link. The results begin with the user's liked songs and support pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcreator-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fcreator-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/creator-playlists", "user_id": "1402401358"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/creator-playlists', {'user_id': '1402401358'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/creator-playlists", {
  "user_id": "1402401358"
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
	result, err := c.Run(ctx, "netease-music/creator-playlists", sandbase.Params{
		"user_id": "1402401358",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/creator-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | NetEase Cloud Music user ID, such as 1402401358, or the link of the user's page. Playlist rows carry it as creator_id.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

Retrieve public playlists for a specific NetEase Cloud Music user. Provide a user ID or user profile URL to receive playlist records including track counts, play statistics, cover images, and tags. Requests return approximately 30 records per page.

### Use cases

- Audit public music collections and liked tracks for specific NetEase Cloud Music profiles.
- Monitor play counts and bookmark metrics across user-curated playlists over time.
- Extract tags and playlist metadata to analyze music taste profiles and listening trends.
- Index public user playlists to populate external music discovery applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/creator-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "1402401358"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | NetEase Cloud Music user ID, such as 1402401358, or the link of the user's page. Playlist rows carry it as creator_id. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "creator_playlists",
  "count": 31,
  "next_page_token": "pt1.ZqeGam5ljEVgebvSgnH7b9cNllY2J2TAeDu1DG33RrcD6VQsg1TXccHJQM_-mo1rmwzxtIB2VrAv2fVDH-Uy9U7PhcI1UOPK4-K52dWyFKKvhmVw_ipcYJQ-bX-fNQvrqqNzizZGS6eYuvaoQ5s9C77jE...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 13,
      "collected_at": "2026-12-27T09:05:19+00:00",
      "cover_url": "https://p1.music.126.net/obQarSZdgaXzb7Ii8gItIg==/109951168703185995.jpg",
      "creator_id": "1402401358",
      "creator_name": "卖黑椒买黑胶",
      "id": "2145958610",
      "platform": "netease_music",
      "play_count": 15408,
      "rank": 1,
      "tags": [],
      "title": "卖黑椒买黑胶喜欢的音乐",
      "track_count": 1959,
      "updated_at": "2026-12-12T19:29:58+00:00",
      "url": "https://music.163.com/#/playlist?id=2145958610"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of playlist items returned in the current response page. |
| `next_page_token` | The pagination token to pass in the next request to fetch subsequent items. |
| `results[].id` | The unique identifier of the playlist on NetEase Cloud Music. |
| `results[].title` | The title or display name of the playlist. |
| `results[].track_count` | The total number of audio tracks contained in the playlist. |
| `results[].play_count` | The total number of times the playlist has been played. |
| `results[].bookmark_count` | The number of users who have saved or bookmarked the playlist. |
| `results[].creator_id` | The NetEase Cloud Music user ID of the playlist owner. |
| `results[].tags[]` | Genre and mood category labels assigned to the playlist. |

### Notes

- Accepts either a numerical user ID string or a full NetEase user profile URL in user_id.
- Pagination is handled via next_page_token, which must be passed as page_token in the next request.
- Users with no public playlists return an empty results array.
- Playlists are ordered starting with the user's liked songs collection.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/creator-playlists.json`](../../../catalog/models/netease-music/creator-playlists.json) · Store page: https://www.sandbase.ai/model/netease-music/creator-playlists
