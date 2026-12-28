# SoundCloud Track Comments API: pricing, parameters and code examples

`soundcloud/comments` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fcomments#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public comments for a specific SoundCloud track ordered from newest to oldest. Requires a numeric track ID and supports cursor-based pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/comments", "track_id": "1785749355"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/comments', {'track_id': '1785749355'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/comments", {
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
	result, err := c.Run(ctx, "soundcloud/comments", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `track_id` | string | yes | The track's numeric ID, the id on search, artist_tracks or tag rows.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public comments left on a specified SoundCloud track, sorted with the newest comments first. It requires a numeric track ID and accepts an optional page token for pagination. Results provide comment text, author metadata, and the exact audio playback timestamp where each comment is attached.

### Use cases

- Monitor listener feedback and timestamped reactions across different parts of an audio track.
- Analyze audience sentiment and discussion trends over time for musical releases.
- Identify top engaged listeners and frequent commenters on specific tracks.
- Archive historical comments and audio timeline markers for music research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/comments" \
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
  "action": "comments",
  "count": 20,
  "next_page_token": "pt1.8Soqe13mC4OuRtK3ZL8zFnS6Wax4jAcfBfjx369AJaLNnIbWf6WRb2zG9ogS0feDphnUkkiySf8jVrwDy47ngLaYt6UlHAWPxRpsFHOpF3g3_D98ygjVJs_vTfqMYYlnidF1zIjt7PaJ_CBF6ztgR0Bvt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "author_avatar_url": "https://a1.sndcdn.com/images/default_avatar_large.png",
      "author_id": "1738584755",
      "author_name": "Ahmeetrave",
      "id": "2635096704",
      "platform": "soundcloud",
      "posted_at": "2026-12-27T16:58:08+00:00",
      "text": "oyyyy",
      "timestamp_ms": 47044,
      "track_id": "1785749355"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass into subsequent calls to retrieve the next page of comments. |
| `pagination.has_more` | Boolean indicating whether further pages of comments exist. |
| `results[].id` | Unique identifier for the comment. |
| `results[].track_id` | Numeric identifier of the track the comment belongs to. |
| `results[].author_id` | Numeric identifier of the user who made the comment. |
| `results[].author_name` | Display name of the comment author. |
| `results[].author_avatar_url` | URL for the profile image of the comment author. |
| `results[].text` | The textual body of the comment. |
| `results[].timestamp_ms` | Playback position in milliseconds where the comment is pinned on the track. |
| `results[].posted_at` | ISO 8601 timestamp representing when the comment was submitted. |

### Notes

- Requires a valid numeric string for track_id.
- Each response returns up to 20 comments ordered newest first.
- To retrieve the next page, pass the value of next_page_token as page_token in the next request.
- The final page of results contains no next_page_token.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/comments.json`](../../../catalog/models/soundcloud/comments.json) · Store page: https://www.sandbase.ai/model/soundcloud/comments
