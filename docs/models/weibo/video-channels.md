# Weibo Video Channels API: pricing, parameters and code examples

`weibo/video-channels` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fvideo-channels#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List all video categories and sub-channels on Weibo along with their unique identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fvideo-channels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fvideo-channels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/video-channels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/video-channels', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/video-channels", {});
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
	result, err := c.Run(ctx, "weibo/video-channels", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/video-channels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the complete taxonomy of Weibo video channels, including main categories like food, games, and music, alongside their nested sub-channels. Each category includes unique IDs that feed into channel-specific video listing endpoints. No parameters are required to run this query.

### Use cases

- Discover category IDs to retrieve videos from designated content verticals.
- Map out the taxonomy of Weibo video categories for catalog organization.
- Inspect sub-channels available within specific entertainment and lifestyle topics.
- Populate category navigation menus in external content monitoring tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/video-channels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_channels",
  "count": 17,
  "platform": "weibo",
  "results": [
    {
      "id": "4379553934581913",
      "platform": "weibo",
      "sub_channels": [
        {
          "id": "4379553938776235",
          "title": "真香现场"
        }
      ],
      "title": "美食"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific API action executed for the request. |
| `count` | The total number of main channels returned in the response. |
| `platform` | The source social media platform name. |
| `results[].id` | The unique numerical identifier for the main video channel. |
| `results[].title` | The display name of the main video channel in Chinese. |
| `results[].sub_channels[].id` | The unique numerical identifier for the nested sub-channel. |
| `results[].sub_channels[].title` | The display name of the nested sub-channel in Chinese. |

### Notes

- No parameters are required to fetch the complete channel list.
- Setting the limit parameter restricts the maximum number of main channel objects returned.
- The channel and sub-channel IDs obtained from this endpoint can be used to query channel videos.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/video-channels.json`](../../../catalog/models/weibo/video-channels.json) · Store page: https://www.sandbase.ai/model/weibo/video-channels
