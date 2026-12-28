# SoundCloud User Search API: pricing, parameters and code examples

`soundcloud/search-users` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fsearch-users#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for SoundCloud user profiles, artists, and creators using a text query. Returns account details including follower numbers, verification status, and profile URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-users#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-users#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/search-users", "keyword": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/search-users', {'keyword': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/search-users", {
  "keyword": "coffee"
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
	result, err := c.Run(ctx, "soundcloud/search-users", sandbase.Params{
		"keyword": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/search-users` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves SoundCloud user profiles matching a specified keyword. It returns profile information such as follower counts, track counts, verification badges, and location details. Requests accept a query string and optional parameters to control pagination and page size.

### Use cases

- Discover music artists and independent creators matching specific genre or brand names.
- Retrieve profile identifiers and URLs for targeted creator research.
- Evaluate creator reach by inspecting follower counts and track counts.
- Check verification and subscription status across search results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/search-users" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist action, this parameter serves as a fallback search term only when a full /sets/ URL is missing, which does not guarantee an exact playlist match. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_users",
  "count": 20,
  "next_page_token": "pt1.YL9Bw-QyAwVgZRqKN5wtxyUI934wapTJK3XvsCcEob3ppaML5Y5TYAPfTrGfsJ_vLndArXgUcQnlc-BoTzRQocBrPGIVzToAn27KMTTU6ILFW0E2CbtMT2S5DBX9CaDNSZLqQymTzSQ8UG4HRfkXXOVBT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://i1.sndcdn.com/avatars-000549610515-z96ar0-large.jpg",
      "bio": "https://open.spotify.com/artist/6KcDqW6mh2m96dhgRmbJfH",
      "city": "Trois-Rivières",
      "country": "CA",
      "follower_count": 6973,
      "following_count": 189,
      "id": "8157818",
      "is_pro": false,
      "is_verified": false,
      "like_count": 2439,
      "platform": "soundcloud",
      "playlist_count": 0,
      "track_count": 50,
      "url": "https://soundcloud.com/kawfeebeats",
      "username": "kawfee"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the SoundCloud user account. |
| `results[].username` | Display username of the account. |
| `results[].url` | Direct URL to the user's SoundCloud profile page. |
| `results[].follower_count` | Total number of accounts following this profile. |
| `results[].track_count` | Total number of tracks uploaded to the profile. |
| `results[].is_verified` | Indicates whether the account has a verified badge. |
| `results[].is_pro` | Indicates whether the account holds an active SoundCloud Pro status. |
| `next_page_token` | Token string used to fetch the subsequent page of search results. |

### Notes

- The limit parameter accepts values from 1 to 50, with a default of 20 results per request.
- Optional fields such as name, bio, following_count, playlist_count, and like_count may not appear on all returned profiles.
- To retrieve subsequent pages, provide the next_page_token from the previous response while keeping other parameters unchanged.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/search-users.json`](../../../catalog/models/soundcloud/search-users.json) · Store page: https://www.sandbase.ai/model/soundcloud/search-users
