# YouTube Video Captions Job Result API: pricing, parameters and code examples

`youtube/web-v2/video-captions-result` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/youtube.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fweb-v2%2Fvideo-captions-result#inspect)

**Price:** $0.0015 per call · **Modes:** sync

Returns the status and finished captions for an asynchronous video caption request by job ID. Supports output formats including SRT, XML, JSON3, and TXT once completed.

## Pricing

- **$0.0015 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fvideo-captions-result#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fweb-v2%2Fvideo-captions-result#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<job_id>` with the job ID from [caption extraction](video-captions.md#call-it). Use the returned letters, digits, underscores and hyphens. Do not include the angle brackets.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/web-v2/video-captions-result", "job_id": "<job_id>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/web-v2/video-captions-result', {'job_id': '<job_id>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/web-v2/video-captions-result", {
  "job_id": "<job_id>"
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
	result, err := c.Run(ctx, "youtube/web-v2/video-captions-result", sandbase.Params{
		"job_id": "<job_id>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/web-v2/video-captions-result` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `format` | string |  | Caption format (applies only when the job is completed) one of: `srt`, `xml`, `json3`, `txt` |
| `job_id` | string | yes | Async job ID (returned by `/get_video_captions`)  |

## Details

Retrieve finished captions or check task progress for an asynchronous job using `job_id`. Specify the desired output layout with `format` once processing completes.

### Use cases

- Check the status of an asynchronous caption extraction task.
- Retrieve completed video subtitles in SRT, XML, JSON3, or TXT format.
- Extract subtitle transcripts for text analysis or translation workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/web-v2/video-captions-result" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_id": "<job_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `job_id` | string | Yes | Async job ID (returned by `/get_video_captions`) |
| `format` | string | No | Caption format (applies only when the job is completed) |

### Notes

- `job_id` is obtained from the caption extraction endpoint.
- Supported `format` values include srt, xml, json3, and txt once the job completes.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [YouTube Channel Community Posts](/apis/youtube/web-v2/channel-community-posts): Returns community posts from a specific YouTube channel, including text content, polls, votes, and comment counts.
- [YouTube Channel Description](/apis/youtube/web-v2/channel-description): Returns YouTube channel details including subscriber counts, video totals, view counts, joined date, and social links.
- [YouTube Channel ID from URL](/apis/youtube/web-v2/channel-id): Resolves a YouTube channel URL to its canonical channel ID.

---
Machine-readable: [`catalog/models/youtube/web-v2/video-captions-result.json`](../../../../catalog/models/youtube/web-v2/video-captions-result.json) · Store page: https://www.sandbase.ai/model/youtube/web-v2/video-captions-result
