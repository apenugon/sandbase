# SoundCloud Accounts Followed by Artist API: pricing, parameters and code examples

`soundcloud/following` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Ffollowing#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List the accounts that a specific SoundCloud user follows using a profile link, track link, or numeric user ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ffollowing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ffollowing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/following", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/following', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/following", {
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
	result, err := c.Run(ctx, "soundcloud/following", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/following` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Retrieve the profiles followed by a given SoundCloud artist, returning 20 accounts per page. The call accepts a profile link, track link, or numeric user ID. Subsequent pages require passing the pagination token from the previous response.

### Use cases

- Discover musical influences and potential collaborators by analyzing who a musician follows.
- Map industry networks and connections between independent electronic producers.
- Build music discovery feeds based on the accounts followed by a trusted curator.
- Identify prospective talent by reviewing the accounts tracked by label A&R representatives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/following" \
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
  "action": "following",
  "count": 20,
  "next_page_token": "pt1.1ObCualqNaeew8FCM7TqvSb_n-A08r5iGQHR1sfUcFS6p9Lwz6gu7nDH8zdAWstGwKoVH80bee_t_ZimENmCh_5Q6P-BYB9vnq74dp7MDmmNepg-yEo4OOvfEdIDxX4SW7EyrvI0v3tJ1eohco90KnBfm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://i1.sndcdn.com/avatars-7HG547YDNgCGcOUA-T3OGhQ-large.jpg",
      "bio": "#/SCO✧\nEnquiries + Bookings:\npholouk@gmail.com",
      "city": "Spider Circle",
      "follower_count": 7317,
      "following_count": 565,
      "id": "84269024",
      "is_pro": false,
      "is_verified": true,
      "like_count": 2473,
      "platform": "soundcloud",
      "playlist_count": 2,
      "track_count": 54,
      "url": "https://soundcloud.com/pholouk",
      "username": "Pholo"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to fetch the next page of results, absent on the final page. |
| `pagination.has_more` | Indicates whether additional pages of followed accounts remain. |
| `results[].id` | Numeric identifier of the followed user. |
| `results[].username` | Display name of the followed user. |
| `results[].url` | SoundCloud profile web address of the followed user. |
| `results[].follower_count` | Total number of followers for the followed account. |
| `results[].track_count` | Total number of tracks uploaded by the account. |
| `results[].is_verified` | Indicates whether the followed account holds verified status. |

### Notes

- The url parameter accepts a profile link, a track link (read as its uploader), or a raw numeric user ID.
- Results return up to 20 accounts per call.
- To retrieve subsequent pages, provide next_page_token in the page_token parameter while keeping other parameters unchanged.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/following.json`](../../../catalog/models/soundcloud/following.json) · Store page: https://www.sandbase.ai/model/soundcloud/following
