# SoundCloud Account Reposts API: pricing, parameters and code examples

`soundcloud/user-reposts` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fuser-reposts#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List tracks and playlists reposted by a specific SoundCloud user using their profile URL or user ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fuser-reposts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fuser-reposts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/user-reposts", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/user-reposts', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/user-reposts", {
  "url": "https://soundcloud.com/flume"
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
	result, err := c.Run(ctx, "soundcloud/user-reposts", sandbase.Params{
		"url": "https://soundcloud.com/flume",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/user-reposts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Retrieve tracks and playlists reposted by a target SoundCloud account, sorted with the newest reposts first. Pass a user profile link, a track link, or a numeric account ID to retrieve repost events. Responses return up to 20 items per page with tokens for pagination.

### Use cases

- Track music recommendations and track curations shared by specific artists.
- Monitor cross-promotional activity between affiliated music producers and record labels.
- Analyze an account's music preferences and listening history over time.
- Catalog reposted content for automated playlist aggregation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/user-reposts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/flume"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_reposts",
  "count": 20,
  "next_page_token": "pt1.aY5zICtQLXcq0jM-bH-AI4GbHNgucd8azV8LI9TmXKXKRZ0GG3WVMa_zjQnhb9EgmqyyDTO7WdbI6rPMuIZidNUGbad7jLho6brBvYeFIO2Mv7DYJ7gQ6lmU2_GYFZkKbBxDbE3aI-aD9DL0Rv1sisihP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artwork_url": "https://i1.sndcdn.com/artworks-000245623801-hbb00y-large.jpg",
      "display_name": "Flume",
      "duration_sec": 3695,
      "duration_seconds": 3695,
      "event_type": "track-repost",
      "genre": "Hip-hop & Rap",
      "id": "0000015e-e996-5c78-ffff-ffffed2b3704",
      "like_count": 5412,
      "platform": "soundcloud",
      "play_count": 277547,
      "posted_at": "2017-10-04T22:51:39+00:00",
      "target_id": "345396708",
      "target_type": "track",
      "title": "HWLS - I MIGHT BE DEAD MIXTAPE",
      "url": "https://soundcloud.com/futureclassic/hwls-i-might-be-dead-mixtape",
      "user_id": "2976616"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The title of the reposted track or playlist. |
| `results[].url` | The direct SoundCloud URL of the reposted track or playlist. |
| `results[].posted_at` | The date and time when the account reposted the item. |
| `results[].display_name` | The display name of the account that reposted the item. |
| `results[].user_id` | The numeric ID of the account that reposted the item. |
| `results[].target_id` | The unique ID of the original track or playlist. |
| `results[].target_type` | The content type of the reposted item, such as track. |
| `results[].play_count` | The total play count of the reposted item. |
| `results[].like_count` | The total like count of the reposted item. |
| `next_page_token` | The pagination token to pass as page_token in the next request to fetch the next page. |

### Notes

- Accepts a user profile link, a track link (evaluated as its uploader), or a numeric user ID.
- Results return up to 20 reposted items per page in reverse chronological order.
- The user_id and display_name fields represent the account that reposted the item, not the original creator.
- Pass next_page_token into page_token on subsequent calls; the field is absent on the final page.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/user-reposts.json`](../../../catalog/models/soundcloud/user-reposts.json) · Store page: https://www.sandbase.ai/model/soundcloud/user-reposts
