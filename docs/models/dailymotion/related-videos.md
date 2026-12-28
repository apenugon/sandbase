# Dailymotion Related Videos API: pricing, parameters and code examples

`dailymotion/related-videos` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Frelated-videos#inspect)

**Price:** $0.004896 per run in this example (actual price may vary) · **Modes:** sync

Get suggested videos associated with a specific Dailymotion video link or video ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004896 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004896)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Frelated-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Frelated-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/related-videos", "url": "https://www.dailymotion.com/video/x8due1z"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/related-videos', {'url': 'https://www.dailymotion.com/video/x8due1z'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/related-videos", {
  "url": "https://www.dailymotion.com/video/x8due1z"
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
	result, err := c.Run(ctx, "dailymotion/related-videos", sandbase.Params{
		"url": "https://www.dailymotion.com/video/x8due1z",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/related-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A video link such as https://www.dailymotion.com/video/x8hvlhs, or just the video ID.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the list of recommended videos that appear next to a target Dailymotion video. Provide a full video URL or a video identifier to retrieve up to 18 related results in one response. Each result includes video metadata, channel details, and viewing metrics.

### Use cases

- Build video recommendation carousels based on related content connections.
- Track which competitor videos appear next to target content.
- Discover related channels and tags across specific content categories.
- Analyze viewing trends and ranking positions among suggested media.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/related-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/video/x8due1z"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A video link such as https://www.dailymotion.com/video/x8hvlhs, or just the video ID. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_videos",
  "count": 18,
  "platform": "dailymotion",
  "results": [
    {
      "category": "music",
      "channel_id": "x2oxfve",
      "channel_name": "Movies & songs",
      "channel_url": "https://www.dailymotion.com/x2oxfve",
      "country_code": "IN",
      "created_at": "2022-09-24T02:26:18+00:00",
      "description": "Arjit singh songs | latest song of arjit singh 2022<br />.<br />.<br /><br />#arjitsingh<br />#arjitsinghsong <br />#newsong <br />#bestofarjitsingh<br />#ne...",
      "duration_sec": 3607,
      "duration_seconds": 3607,
      "id": "x8dxlf5",
      "is_live": false,
      "is_verified": false,
      "language": "en",
      "like_count": 0,
      "platform": "dailymotion",
      "rank": 1,
      "tags": [
        "Arjit singh"
      ],
      "thumbnail_url": "https://s2.dmcdn.net/v/UEZUn1gvGwCprqhEm/x480",
      "title": "Bollywood songs ❤️ Arjit singh songs _ latest song of arjit singh 2022",
      "url": "https://www.dailymotion.com/video/x8dxlf5",
      "view_count": 700
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the related video. |
| `results[].title` | The title of the suggested video. |
| `results[].url` | The direct web link to the related video. |
| `results[].channel_name` | The display name of the channel that uploaded the video. |
| `results[].channel_id` | The unique identifier of the channel. |
| `results[].category` | The topic category assigned to the video. |
| `results[].duration_seconds` | The total duration of the video in seconds. |
| `results[].view_count` | The number of times the video has been viewed. |
| `results[].rank` | The position of the video in the recommendation list. |

### Notes

- Accepts either a full Dailymotion video URL or a standalone video ID.
- Returns up to approximately 18 related videos in a single call without pagination options.
- The optional limit parameter restricts the count of returned items.

### Pricing

$0.004896 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/related-videos.json`](../../../catalog/models/dailymotion/related-videos.json) · Store page: https://www.sandbase.ai/model/dailymotion/related-videos
