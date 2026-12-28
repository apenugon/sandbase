# SoundCloud Artist Profile Details API: pricing, parameters and code examples

`soundcloud/artist` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up public metadata and account statistics for a SoundCloud artist using their profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist", "url": "https://soundcloud.com/beabadoobee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist', {'url': 'https://soundcloud.com/beabadoobee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist", {
  "url": "https://soundcloud.com/beabadoobee"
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
	result, err := c.Run(ctx, "soundcloud/artist", sandbase.Params{
		"url": "https://soundcloud.com/beabadoobee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/artist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target SoundCloud resource link. Use direct track URLs for track, artist profile links for artist (which parse down to the creator path), and complete /sets/ URLs for playlist. Non-playlist links provided…  |

## Details

This endpoint returns public profile information and activity metrics for an artist on SoundCloud. Submit an artist profile URL to retrieve account verification status, biography text, avatar image links, and follower counts. It also supplies total track, playlist, and like counts.

### Use cases

- Track artist audience growth by recording follower counts over time.
- Verify whether creator accounts hold official verification or Pro badges.
- Populate music databases with artist bios, avatar images, and direct URLs.
- Monitor total track and playlist output across musician rosters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/beabadoobee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target SoundCloud resource link. Use direct track URLs for track, artist profile links for artist (which parse down to the creator path), and complete /sets/ URLs for playlist. Non-playlist links provided to the playlist action trigger a general search fallback and may not return the specific target entity. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist",
  "platform": "soundcloud",
  "results": {
    "avatar_url": "https://i1.sndcdn.com/avatars-DxrIsZDwynE1k8EI-YXNfbw-large.jpg",
    "bio": "helo mi name is bea\n\nmy debut album 'Fake It Flowers' is out now http://dirtyh.it/fakeitflowers",
    "follower_count": 221978,
    "following_count": 20,
    "id": "262848155",
    "is_pro": false,
    "is_verified": true,
    "like_count": 336,
    "platform": "soundcloud",
    "playlist_count": 15,
    "track_count": 135,
    "url": "https://soundcloud.com/beabadoobee",
    "username": "beabadoobee"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numerical identifier for the artist account. |
| `results.username` | The public username displayed on the artist profile. |
| `results.url` | The direct web address of the artist profile. |
| `results.bio` | The text description or biography displayed on the profile. |
| `results.avatar_url` | The direct image link for the artist profile picture. |
| `results.follower_count` | The total number of accounts following this artist. |
| `results.following_count` | The total number of accounts this artist follows. |
| `results.track_count` | The total number of tracks associated with the account. |
| `results.playlist_count` | The total number of public playlists associated with the account. |
| `results.is_verified` | Indicates whether the account has verified status on SoundCloud. |

### Notes

- The url parameter requires a direct artist profile link such as https://soundcloud.com/username.
- Passing track links or playlist URLs will fail to return complete artist profile information.
- All statistics reflect current public metrics at the time of the request.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist.json`](../../../catalog/models/soundcloud/artist.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist
