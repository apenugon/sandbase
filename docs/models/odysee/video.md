# Odysee Video Details API: pricing, parameters and code examples

`odysee/video` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fvideo#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata and channel information for a single Odysee video using its web link or LBRY address.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/video", "url": "https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/video', {'url': 'https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/video", {
  "url": "https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3"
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
	result, err := c.Run(ctx, "odysee/video", sandbase.Params{
		"url": "https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The video's Odysee link, such as https://odysee.com/@Lilllyu:2/FortuneSeller:a, or its lbry:// address.  |

## Details

Retrieve metadata for an individual Odysee video by providing its web link or LBRY URI. The response includes details such as title, description, duration, tags, and channel information. View counts are not included in this endpoint.

### Use cases

- Extract video duration, tags, and descriptions for cataloging media.
- Identify the channel name and channel ID associated with a specific Odysee link.
- Retrieve thumbnail URLs and media specifications for external player embeddings.
- Verify licensing terms and tagged topics for content classification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The video's Odysee link, such as https://odysee.com/@Lilllyu:2/FortuneSeller:a, or its lbry:// address. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video",
  "platform": "odysee",
  "results": {
    "channel_id": "8d497e7e96c789364c56aea7a35827d2dc1eea65",
    "channel_name": "@AlphaNerd",
    "description": "In this video I demonstrate the power and granular control of managing processes on Linux and compare it to the limited power that Windows 11 task manager an...",
    "duration_sec": 884,
    "duration_seconds": 884,
    "id": "3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28",
    "is_paid": false,
    "languages": [
      "en"
    ],
    "license": "Copyrighted (contact publisher)",
    "media_type": "video/mp4",
    "platform": "odysee",
    "published_at": "2026-11-21T00:00:00+00:00",
    "repost_count": 0,
    "support_amount": 0,
    "tags": [
      "technology"
    ],
    "thumbnail_url": "https://thumbnails.lbry.com/QPLI-iWNTdw",
    "title": "Managing Processes On Linux",
    "url": "https://odysee.com/@AlphaNerd:8/managing-processes-on-linux:3"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the video claim. |
| `results.title` | Title of the video. |
| `results.description` | Text description of the video content. |
| `results.channel_id` | Identifier of the channel hosting the video. |
| `results.channel_name` | Handle of the channel hosting the video. |
| `results.duration_seconds` | Total duration of the video in seconds. |
| `results.tags[]` | Topic tag attached to the video. |
| `results.thumbnail_url` | Direct link to the video thumbnail image. |
| `results.published_at` | Timestamp indicating when the video became publicly accessible. |

### Notes

- Input accepts either standard Odysee web URLs or lbry:// URI schemes.
- View counts are omitted from this response.
- Returns a single results object for the requested video address.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/video.json`](../../../catalog/models/odysee/video.json) · Store page: https://www.sandbase.ai/model/odysee/video
