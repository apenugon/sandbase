# Weibo Video Detail API: pricing, parameters and code examples

`weibo/app/video-detail` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/weibo.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fapp%2Fvideo-detail#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Retrieves detailed information for a single Weibo video, including playback URLs and metadata, based on a specified post identifier.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fvideo-detail) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fvideo-detail)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fapp%2Fvideo-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fapp%2Fvideo-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/app/video-detail", "mid": "5242977759006596"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/app/video-detail', {'mid': '5242977759006596'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/app/video-detail", {
  "mid": "5242977759006596"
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
	result, err := c.Run(ctx, "weibo/app/video-detail", sandbase.Params{
		"mid": "5242977759006596",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/app/video-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mid` | string | yes | Video post ID or ID from link (required)  |

## Details

Retrieve detailed video metadata and playback URLs using a specific `mid`.

### Use cases

- Retrieve video playback URLs for Weibo posts.
- Access video metadata from Weibo TV or post links.
- Display video content details inside media dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/app/video-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mid": "5242977759006596"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mid` | string | Yes | Video post ID or ID from link (required) |

### Example response

Real response for the request above, trimmed to the main fields. User names and long IDs are masked.

```json
{
  "status": {
    "video_info": {
      "menus": [
        {}
      ]
    }
  }
}
```

### Notes

- Accepts a video post ID or an ID extracted from a Weibo video URL in `mid`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Weibo App AI Smart Search](/apis/weibo/app/ai-smart-search): Returns AI smart search channel results and feed metadata from Weibo for a specified keyword query, with optional page-based pagination.
- [Weibo Home Recommend Feed](/apis/weibo/app/home-recommend-feed): Returns recommended feed items from the Weibo app homepage, with options to paginate and specify the number of items per request.
- [Weibo Hot Search Rankings](/apis/weibo/app/hot-search): Returns current Weibo hot search rankings across various categories.

---
Machine-readable: [`catalog/models/weibo/app/video-detail.json`](../../../../catalog/models/weibo/app/video-detail.json) · Store page: https://www.sandbase.ai/model/weibo/app/video-detail
