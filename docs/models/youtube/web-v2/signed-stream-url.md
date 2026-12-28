# YouTube Signed Video Stream URL API: pricing, parameters and code examples

`youtube/web-v2/signed-stream-url` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/youtube.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fweb-v2%2Fsigned-stream-url#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Returns a signed playback stream URL for a specific YouTube video format. Requires a format itag identifier alongside either a video ID or full video link.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fsigned-stream-url) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fsigned-stream-url)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fsigned-stream-url#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fsigned-stream-url#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/web-v2/signed-stream-url", "itag": 18, "video_id": "dQw4w9WgXcQ"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/web-v2/signed-stream-url', {'itag': 18, 'video_id': 'dQw4w9WgXcQ'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/web-v2/signed-stream-url", {
  "itag": 18,
  "video_id": "dQw4w9WgXcQ"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "youtube/web-v2/signed-stream-url", sandbase.Params{
		"itag": 18,
		"video_id": "dQw4w9WgXcQ",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/web-v2/signed-stream-url` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `itag` | integer | yes | Format identifier, selected from formats list returned by get_video_streams  |
| `video_id` | string |  | Video ID (recommended)  |
| `video_url` | string |  | Full video URL (optional)  |

## Details

Returns a signed playback stream URL ready for playback using a format `itag` and either a `video_id` or `video_url`.

### Use cases

- Stream a selected YouTube video format in a media player.
- Obtain direct playback links based on a specific format itag.
- Access playable video streams using either a video ID or full URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/web-v2/signed-stream-url" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"itag": 18}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `itag` | integer | Yes | Format identifier, selected from formats list returned by get_video_streams |
| `video_id` | string | No | Video ID (recommended) |
| `video_url` | string | No | Full video URL (optional) |

### Notes

- The `itag` value must come from the formats list returned by the video streams endpoint.
- Supply either `video_id` (recommended) or `video_url` to specify the target video.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [YouTube Channel Community Posts](/apis/youtube/web-v2/channel-community-posts): Returns community posts from a specific YouTube channel, including text content, polls, votes, and comment counts.
- [YouTube Channel Description](/apis/youtube/web-v2/channel-description): Returns YouTube channel details including subscriber counts, video totals, view counts, joined date, and social links.
- [YouTube Channel ID from URL](/apis/youtube/web-v2/channel-id): Resolves a YouTube channel URL to its canonical channel ID.

---
Machine-readable: [`catalog/models/youtube/web-v2/signed-stream-url.json`](../../../../catalog/models/youtube/web-v2/signed-stream-url.json) · Store page: https://www.sandbase.ai/model/youtube/web-v2/signed-stream-url
