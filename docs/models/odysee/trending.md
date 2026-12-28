# Odysee Trending Videos API: pricing, parameters and code examples

`odysee/trending` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Ftrending#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List currently trending videos on Odysee along with titles, channel information, durations, and tags.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/trending", {});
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
	result, err := c.Run(ctx, "odysee/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns currently trending video content across Odysee, including channel handles, descriptions, media URLs, and tags. Requests accept an optional item limit and a pagination token for accessing additional results. Engagement metrics such as view counts and like counts may be omitted depending on the item.

### Use cases

- Tracking emerging video trends and popular topics across the Odysee network.
- Monitoring top-performing channels and creators within specific video categories.
- Aggregating trending alternative media content into external dashboards or discovery feeds.
- Analyzing tag patterns and content formats among high-ranking video posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.luvhcqCn1GkQy9Ja16BtRfWbHlCW7ZETexAEsquijymGsZ95InQBRs7P2dGREFos9HFWcCwNQ0gGGfxbxisRd07q5PVKTMYjCOh1aSx4llX505v_y263gbTP5nZzx6rxRbnaro4PVUhiTEV0QfY6pWjsx...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "be8a681efd5302f4fdc27fbf3b04ea51b6afdf78",
      "channel_name": "@schypsy",
      "description": "recorded in October 2026 on VantageTV \"Club Zone / Party Zone / Chill out Zone\"-show. [Dance Music (Collection) MTV / VantageTV](https://odysee.com/@schypsy:...",
      "duration_sec": 185,
      "duration_seconds": 185,
      "id": "cc29eef7a8318a01236dace13dc098c5e111ec48",
      "platform": "odysee",
      "published_at": "2026-10-15T06:57:21+00:00",
      "tags": [
        "music video"
      ],
      "thumbnail_url": "https://thumbs.odycdn.com/f924afec05629e474e434ae8f5ec9283.webp",
      "title": "Just Jack - Starz in their Eyes (HD Rip)",
      "url": "https://odysee.com/@schypsy:b/Just-Jack---Starz-in-their-Eyes-(HD-Rip):cc29eef7a8"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of video entries returned in the current response. |
| `next_page_token` | Opaque token string passed to fetch the subsequent page of results. |
| `pagination.has_more` | Boolean flag indicating whether additional pages of results are available. |
| `results[].id` | Unique claim identifier for the video item. |
| `results[].channel_id` | Unique identifier of the channel that uploaded the video. |
| `results[].channel_name` | Handle or display handle of the channel hosting the video. |
| `results[].title` | Title of the video entry. |
| `results[].duration_seconds` | Total running length of the video in seconds. |
| `results[].url` | Canonical web link for accessing the video on Odysee. |
| `results[].tags[]` | Content label or category tag associated with the video. |

### Notes

- The limit parameter accepts an integer between 1 and 50, defaulting to 20.
- Pass next_page_token into page_token to retrieve the subsequent page; tokens remain valid for 24 hours.
- Engagement fields such as view_count and like_count may be omitted from certain result items.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/trending.json`](../../../catalog/models/odysee/trending.json) · Store page: https://www.sandbase.ai/model/odysee/trending
