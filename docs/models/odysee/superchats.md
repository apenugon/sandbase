# Odysee Video Hyperchats API: pricing, parameters and code examples

`odysee/superchats` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fsuperchats#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

List tip-backed comments and hyperchats for an Odysee video using its video identifier. Returns comment text, author channel details, individual tip amounts, and aggregate totals.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fsuperchats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fsuperchats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/superchats", "video_id": "e86b0b9b50e3d9ad85ec6ea1791aee7c76599318"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/superchats', {'video_id': 'e86b0b9b50e3d9ad85ec6ea1791aee7c76599318'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/superchats", {
  "video_id": "e86b0b9b50e3d9ad85ec6ea1791aee7c76599318"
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
	result, err := c.Run(ctx, "odysee/superchats", sandbase.Params{
		"video_id": "e86b0b9b50e3d9ad85ec6ea1791aee7c76599318",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/superchats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video_id` | string | yes | The video's 40-character ID, returned as video_id by search and video.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint retrieves tipped comments, also known as hyperchats, associated with a specific Odysee video. It requires the video's 40-character identifier and supports cursor pagination for iterating through results. Each entry contains the message content, author information, contribution value, and cumulative support totals.

### Use cases

- Track financial contributions and hyperchats left on specific video uploads.
- Identify top financial supporters and frequent tip contributors across a channel's audience.
- Monitor user commentary attached to monetary tips for community sentiment analysis.
- Calculate cumulative tip earnings across comment threads on specific videos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/superchats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id": "e86b0b9b50e3d9ad85ec6ea1791aee7c76599318"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `video_id` | string | Yes | The video's 40-character ID, returned as video_id by search and video. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "superchats",
  "count": 3,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "odysee",
  "results": [
    {
      "amount": 5,
      "author_channel_id": "9efcbf13d0c9b1c075428bd590473421d37ec7f5",
      "author_name": "@The_Alkalie",
      "author_url": "https://odysee.com/@The_Alkalie:9efcbf13d0c9b1c075428bd590473421d37ec7f5",
      "collected_at": "2026-12-27T08:42:22+00:00",
      "comment_id": "c41d629882127bab2c980bfb32fa22deacac59bf81eb926799cda743e77332f0",
      "is_creator": false,
      "is_fiat": false,
      "is_pinned": false,
      "platform": "odysee",
      "posted_at": "2022-03-08T03:08:31+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": "Possibly the best piece ever. I don't want to call it propaganda,Anti propaganda, well researched and edited \"mini documentary\". I'm calling it Gold.\nDon't f...",
      "total_amount": 7,
      "total_count": 3,
      "video_id": "e86b0b9b50e3d9ad85ec6ea1791aee7c76599318"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].comment_id` | Unique identifier for the specific comment. |
| `results[].author_name` | Display handle of the user who posted the comment. |
| `results[].author_channel_id` | Channel identifier belonging to the comment author. |
| `results[].amount` | Tip amount attached to this individual comment. |
| `results[].total_amount` | Cumulative tip amount across all hyperchats on the video. |
| `results[].text` | Text body of the comment. |
| `results[].posted_at` | Timestamp indicating when the comment was submitted. |
| `results[].reply_count` | Number of direct replies to this comment. |
| `next_page_token` | Token to pass as page_token in the next request to fetch subsequent entries. |

### Notes

- The video_id must be a valid 40-character hexadecimal string.
- To paginate, pass the next_page_token string from the previous response into the page_token parameter.
- Videos with no hyperchats return an empty results list and null next_page_token.
- Each page delivers up to 20 comments per request.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/superchats.json`](../../../catalog/models/odysee/superchats.json) · Store page: https://www.sandbase.ai/model/odysee/superchats
