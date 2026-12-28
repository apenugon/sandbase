# Spotify User Profile Details API: pricing, parameters and code examples

`spotify/user` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Fuser#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get public profile information, verification status, and public playlists for a Spotify user account using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fuser#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fuser#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/user", "username": "spotify"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/user', {'username': 'spotify'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/user", {
  "username": "spotify"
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
	result, err := c.Run(ctx, "spotify/user", sandbase.Params{
		"username": "spotify",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/user` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Spotify username, such as spotify, or an open.spotify.com/user/<username> link.  |

## Details

This endpoint retrieves profile details for a specified Spotify user, including display name, avatar, verification status, and up to 10 public playlists. It requires a Spotify username or a full user profile URL as the primary input. Non-existent accounts return empty results.

### Use cases

- Display public user profiles and avatar images within third-party music dashboards.
- Monitor popular public playlists curated by brand accounts and curators.
- Check verification status for music influencers and artist profiles.
- Extract follower counts for top playlists belonging to specific Spotify accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/spotify/user" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "spotify"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Spotify username, such as spotify, or an open.spotify.com/user/<username> link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user",
  "platform": "spotify",
  "results": {
    "collected_at": "2026-12-27T14:55:37+00:00",
    "image_url": "https://i.scdn.co/image/ab6775700000ee8555c25988a6ac314394d3fbf5",
    "is_verified": true,
    "name": "Spotify",
    "platform": "spotify",
    "playlists": [
      {
        "follower_count": 33369142,
        "id": "37i9dQZF1DXcBWIGoYBM5M",
        "image_url": "https://i.scdn.co/image/ab67706f000000029b225159885d147e0f77859c",
        "name": "Today’s Top Hits",
        "url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"
      }
    ],
    "url": "https://open.spotify.com/user/spotify",
    "username": "spotify"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.username` | The unique handle identifying the Spotify user. |
| `results.name` | The display name shown on the user's profile. |
| `results.image_url` | The direct link to the user's avatar image. |
| `results.is_verified` | A boolean flag showing whether the user account has a verified badge. |
| `results.url` | The full web link to the user profile on Spotify. |
| `results.playlists[].id` | The unique identifier for a public playlist. |
| `results.playlists[].name` | The title of the public playlist. |
| `results.playlists[].follower_count` | The total number of followers for the public playlist. |
| `results.playlists[].image_url` | The direct link to the cover artwork for the playlist. |
| `results.playlists[].url` | The full web link to the playlist on Spotify. |

### Notes

- Accepts either a plain Spotify username or a full open.spotify.com user URL.
- Returns at most 10 public playlists in the initial playlist list.
- Follower count and following count appear only when visible on the platform.
- Querying a user that does not exist returns an empty result object.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/spotify/user.json`](../../../catalog/models/spotify/user.json) · Store page: https://www.sandbase.ai/model/spotify/user
