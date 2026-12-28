# SoundCloud User Comments API: pricing, parameters and code examples

`soundcloud/user-comments` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fuser-comments#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public comments posted by a specific SoundCloud account across any track. Provide an artist profile URL, numeric user ID, or track link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fuser-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fuser-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/user-comments", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/user-comments', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/user-comments", {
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
	result, err := c.Run(ctx, "soundcloud/user-comments", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/user-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves comments posted by a specified SoundCloud account across various tracks. It accepts an artist profile link, a numeric artist ID, or a track link belonging to the target account. Responses include the comment body, the ID of the target track, and playback timestamps.

### Use cases

- Audit historical feedback and remarks posted by a specific artist profile.
- Analyze an account's community engagement across different songs.
- Track collaborator feedback left at specific track timestamps.
- Collect public user contributions for cross-platform activity monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/user-comments" \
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
  "action": "user_comments",
  "count": 13,
  "next_page_token": "pt1.XrHlO-tFfckcsHdSAjq-Zrmm3MDS11JUtCVm7zrP9aDNiaCozY_cL4l0UhjYKfu7CvBrh17sZOfVG7TdNbqNaP5GC65U2mpWAH_vNPoS7iiUPUg2yGo7Of9lZO1gM8EtFodzU-21rBgBpIpj7_EW-GAcV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "author_avatar_url": "https://i1.sndcdn.com/avatars-sAZPcKyZpXJ0J0u5-JHfNSg-large.jpg",
      "author_id": "2976616",
      "author_name": "Flume",
      "id": "2370635154",
      "platform": "soundcloud",
      "posted_at": "2025-06-30T11:06:02+00:00",
      "text": "Nut",
      "timestamp_ms": 62866,
      "track_id": "2119239558"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of comment entries returned in the current response. |
| `next_page_token` | Token used to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of comments are available. |
| `results[].id` | Unique identifier of the comment. |
| `results[].author_id` | Numeric identifier of the account that posted the comment. |
| `results[].posted_at` | Date and time when the comment was submitted, in ISO 8601 format. |
| `results[].text` | The plain text content of the comment. |
| `results[].timestamp_ms` | Track playback position where the comment was placed, measured in milliseconds. |
| `results[].track_id` | Unique identifier of the track receiving the comment. |

### Notes

- Accepts a profile URL, numeric user ID, or a track link that resolves to the track's uploader.
- Responses contain up to 20 comments per page.
- Pass next_page_token into page_token on subsequent calls to advance through pagination.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/user-comments.json`](../../../catalog/models/soundcloud/user-comments.json) · Store page: https://www.sandbase.ai/model/soundcloud/user-comments
