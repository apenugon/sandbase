# Dailymotion Playlist Videos API: pricing, parameters and code examples

`dailymotion/playlist` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fplaylist#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata and video entries from a public Dailymotion playlist using its page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fplaylist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fplaylist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/playlist", "url": "https://www.dailymotion.com/playlist/xa5iie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/playlist', {'url': 'https://www.dailymotion.com/playlist/xa5iie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/playlist", {
  "url": "https://www.dailymotion.com/playlist/xa5iie"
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
	result, err := c.Run(ctx, "dailymotion/playlist", sandbase.Params{
		"url": "https://www.dailymotion.com/playlist/xa5iie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/playlist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist.…  |

## Details

This endpoint returns playlist information including the channel owner, total video count, and timestamp. It also provides a list of contained videos along with their individual titles, durations, tags, and engagement metrics.

### Use cases

- Extract video identifiers and titles from curated Dailymotion playlists.
- Monitor engagement metrics such as views and likes across videos in a playlist.
- Track channel output and organized content collections on Dailymotion.
- Collect video tags and categories for media classification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/playlist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/playlist/xa5iie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist. Fetches video metadata or text comments without downloading video media or subtitle tracks. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist",
  "platform": "dailymotion",
  "results": {
    "channel_id": "xm13vs",
    "channel_name": "euronews (in English)",
    "created_at": "2025-08-25T09:21:42+00:00",
    "name": "Top News of the Week",
    "platform": "dailymotion",
    "playlist_id": "xa5iie",
    "url": "https://www.dailymotion.com/playlist/xa5iie",
    "video_count": 10,
    "videos": [
      {
        "category": "NEWS",
        "channel_id": "xm13vs",
        "channel_name": "euronews (in English)",
        "channel_url": "https://www.dailymotion.com/euronews-en",
        "comment_count": 0,
        "created_at": "2019-06-24T14:11:26+00:00",
        "description": "Powered by magnets, the €2,460 platter floats as it plays music. The designer says the lack of motor makes for a crisper, clearer sound.",
        "duration_seconds": 20,
        "id": "x7bso7u",
        "is_live": false,
        "like_count": 0,
        "tags": [
          "Music"
        ],
        "thumbnail_url": "https://s1.dmcdn.net/v/QQD2Q1grIdyZNeI4D/x720",
        "title": "Watch: Floating turntable keeps vinyl up to date",
        "url": "https://www.dailymotion.com/video/x7bso7u",
        "view_count": 2259633
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The title of the playlist. |
| `results.playlist_id` | The unique identifier of the playlist. |
| `results.channel_name` | The display name of the channel hosting the playlist. |
| `results.video_count` | The total number of videos contained in the playlist. |
| `results.videos[].id` | The unique video identifier on Dailymotion. |
| `results.videos[].title` | The title of the video entry. |
| `results.videos[].duration_seconds` | The duration of the video expressed in seconds. |
| `results.videos[].view_count` | The total number of views accumulated by the video. |
| `results.videos[].tags[]` | Keywords associated with the video. |

### Notes

- Requires a full Dailymotion playlist page link in the url parameter.
- Returns structured metadata without downloading media streams or subtitle files.
- Individual video items provide metrics including view counts, like counts, and comment counts.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/playlist.json`](../../../catalog/models/dailymotion/playlist.json) · Store page: https://www.sandbase.ai/model/dailymotion/playlist
