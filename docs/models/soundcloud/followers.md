# SoundCloud Artist Followers API: pricing, parameters and code examples

`soundcloud/followers` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Ffollowers#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List accounts following a specified SoundCloud artist using their profile URL, numeric ID, or track link. Returns profile metadata and engagement statistics for 20 followers per page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/followers", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/followers', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/followers", {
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
	result, err := c.Run(ctx, "soundcloud/followers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the accounts that follow a designated SoundCloud artist. It requires an artist profile URL, numeric artist ID, or track link, which resolves to the track's uploader. Responses include user identifiers, follower and following counts, verification statuses, and profile URLs.

### Use cases

- Auditing audience size and listener engagement for musical artists.
- Identifying active community members and potential collaborators among an artist's audience.
- Mapping follower networks between musicians and listeners across the platform.
- Tracking follower acquisition and account characteristics over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/followers" \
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
  "action": "followers",
  "count": 20,
  "next_page_token": "pt1.VXbKrDtpEPIF09bG1WEru6gBsKwIvNx0p-120pqlhK1cJniIRijBHWdvZNRuacEXeJob1epqtmh_a7KXJoUgUqJupy8n1K5V3gzRlbNrrjVrqN0BqInmzAGommsQ7IVkkByzRPT1p_WNVHmtv5NQK_Rbu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://i1.sndcdn.com/avatars-asGys0vjIoTkJ536-gB0Rjg-large.jpg",
      "follower_count": 90,
      "following_count": 336,
      "id": "68042490",
      "is_pro": false,
      "is_verified": false,
      "like_count": 1731,
      "platform": "soundcloud",
      "playlist_count": 3,
      "track_count": 0,
      "url": "https://soundcloud.com/rishi-42",
      "username": "Rishi"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of follower records returned in the current response. |
| `next_page_token` | The token to supply as page_token to fetch the next batch of followers. |
| `pagination.has_more` | Indicates whether additional pages of followers exist. |
| `results[].id` | The unique numeric identifier for the follower account. |
| `results[].username` | The display name of the follower. |
| `results[].url` | The web URL to the follower's SoundCloud profile. |
| `results[].follower_count` | The total number of users following this account. |
| `results[].is_verified` | Indicates whether the account has a verified badge. |
| `results[].track_count` | The total count of public tracks uploaded by this follower. |

### Notes

- Accepts a profile URL, a numeric account ID, or a track URL that automatically maps to its uploader.
- Each page returns a maximum of 20 followers.
- For subsequent pages, pass the received next_page_token as the page_token value while keeping the url parameter identical.
- The final page has no next_page_token and sets pagination.has_more to false.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/followers.json`](../../../catalog/models/soundcloud/followers.json) · Store page: https://www.sandbase.ai/model/soundcloud/followers
