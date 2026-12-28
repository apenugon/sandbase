# SoundCloud Track Likers API: pricing, parameters and code examples

`soundcloud/likers` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Flikers#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List user accounts that liked a specific SoundCloud track in reverse chronological order. Requires a numeric track ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Flikers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Flikers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/likers", "track_id": "1785749355"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/likers', {'track_id': '1785749355'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/likers", {
  "track_id": "1785749355"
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
	result, err := c.Run(ctx, "soundcloud/likers", sandbase.Params{
		"track_id": "1785749355",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/likers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `track_id` | string | yes | The track's numeric ID, the id on search, artist_tracks or tag rows.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the profiles of users who liked a designated SoundCloud track, starting with the most recent. Requests require a numeric track ID and return up to 20 profiles per page. Cursor tokens handle navigation across multiple pages.

### Use cases

- Identify active listeners and fans engaging with a specific song.
- Analyze audience demographics and geographical spread for music releases.
- Monitor engagement momentum over time after a track goes live.
- Discover common followers across related artists and tracks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/likers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"track_id": "1785749355"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `track_id` | string | Yes | The track's numeric ID, the id on search, artist_tracks or tag rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "likers",
  "count": 20,
  "next_page_token": "pt1.M-hpQjzs-CnClyVH3kjkg895Y5-GuAL8lvTPIhOiJ_Ju9umdAT1ua0Sbk0fFycGN0Aj5FmxKB1G816dq_HqD-TXrfiLf7Bs5RcSs4G0Uy4_HJJPwyLraSMBQbE4AirfBQe80UCpDs28cMuf3DCYcoeIBA...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://a1.sndcdn.com/images/default_avatar_large.png",
      "follower_count": 0,
      "following_count": 4,
      "id": "1782875388",
      "is_pro": false,
      "is_verified": false,
      "like_count": 8,
      "platform": "soundcloud",
      "playlist_count": 0,
      "track_count": 0,
      "url": "https://soundcloud.com/viola-carignani",
      "username": "viola carignani"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token used to retrieve the next page of accounts. |
| `pagination.has_more` | Boolean flag indicating whether more accounts are available. |
| `results[].id` | Numeric identifier of the SoundCloud user account. |
| `results[].username` | Display name of the user who liked the track. |
| `results[].url` | Direct URL to the user's SoundCloud profile. |
| `results[].follower_count` | Total number of accounts following this user. |
| `results[].following_count` | Total number of accounts this user follows. |
| `results[].like_count` | Total number of items this user has liked on the platform. |
| `results[].is_verified` | Indicates whether the account has a verified status badge. |

### Notes

- Input the numeric track ID obtained from search results, tag queries, or artist track lists.
- Each request returns a maximum of 20 user profiles.
- Leave page_token empty on the initial request, then pass next_page_token to fetch subsequent pages.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/likers.json`](../../../catalog/models/soundcloud/likers.json) · Store page: https://www.sandbase.ai/model/soundcloud/likers
