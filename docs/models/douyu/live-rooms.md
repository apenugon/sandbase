# Douyu Category Live Rooms API: pricing, parameters and code examples

`douyu/live-rooms` · data API · Douyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyu%2Flive-rooms#inspect)

**Price:** $0.120063 per run in this example (actual price may vary) · **Modes:** sync

List active live streaming rooms within a specific Douyu category using its code, number, or name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.120063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.120063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Flive-rooms#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Flive-rooms#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyu/live-rooms", "category": "LOL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyu/live-rooms', {'category': 'LOL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyu/live-rooms", {
  "category": "LOL"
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
	result, err := c.Run(ctx, "douyu/live-rooms", sandbase.Params{
		"category": "LOL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyu/live-rooms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string | yes | Category: its category_code such as LOL, its number, or its Chinese name, as returned by live_categories.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns rooms that are currently broadcasting in a selected Douyu category, providing up to 100 entries per page. It requires a category identifier, such as a category code, numerical identifier, or Chinese category name. Results include broadcast metadata such as room titles, streamer identities, cover images, and heat metrics.

### Use cases

- Monitor active broadcasts and audience heat metrics across designated game categories.
- Track streamer presence and room status within specific gaming sections.
- Aggregate live channel links and cover images for external directory listings.
- Identify top-ranked channels and prominent streamers in a given category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyu/live-rooms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "LOL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | Category: its category_code such as LOL, its number, or its Chinese name, as returned by live_categories. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_rooms",
  "count": 100,
  "next_page_token": "pt1.w4Y7-QzRmyGCo8STL1GL-slAgYEb-sXFvYqTPkwxyxpNlVW_5SNwX8gGb54Jqr66hE7wOWHhAo_LTUdUhA1-VbeP3AqxFXkmxnDt_yHIOhK9WGwwDJ5wQsJ4Ik_lJDkBj8ogJ3aKouawhjd-MhakKnsB5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "douyu",
  "results": [
    {
      "category": "英雄联盟",
      "category_code": "LOL",
      "heat_score": 3341738,
      "image_url": "https://rpic.douyucdn.cn/live-cover/coverupdate/2026/12/15/9640e4f719a0717bf814f5106435a355.jpg/dy1",
      "platform": "douyu",
      "room_id": "317422",
      "streamer_id": "2970526",
      "streamer_name": "驴酱的冯雨大王",
      "title": "主播来联盟S2.day9",
      "url": "https://www.douyu.com/317422",
      "viewer_count": 3341738
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of live room records returned in the current response page. |
| `next_page_token` | Cursor token used to request the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].room_id` | Unique identifier for the Douyu live room. |
| `results[].streamer_name` | Display name of the broadcaster hosting the live stream. |
| `results[].title` | Current title of the live broadcast. |
| `results[].heat_score` | Popularity metric measuring live audience activity and engagement. |
| `results[].image_url` | Direct URL for the broadcast cover image preview. |
| `results[].url` | Web address pointing directly to the live broadcast room. |

### Notes

- The category parameter accepts a category code such as LOL, a numeric identifier, or the Chinese category name.
- Each call returns up to 100 live rooms sorted by popularity.
- To retrieve subsequent pages, pass the received next_page_token value into the page_token parameter with other fields unchanged.
- The final page omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.120063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyu/live-rooms.json`](../../../catalog/models/douyu/live-rooms.json) · Store page: https://www.sandbase.ai/model/douyu/live-rooms
