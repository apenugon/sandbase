# Hupu Thread Replies API: pricing, parameters and code examples

`hupu/thread-replies` · data API · Hupu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hupu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hupu%2Fthread-replies#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List paginated replies from a specific Hupu forum thread using its URL or thread ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hupu%2Fthread-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hupu%2Fthread-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hupu/thread-replies", "url": "https://bbs.hupu.com/644373697.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hupu/thread-replies', {'url': 'https://bbs.hupu.com/644373697.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hupu/thread-replies", {
  "url": "https://bbs.hupu.com/644373697.html"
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
	result, err := c.Run(ctx, "hupu/thread-replies", sandbase.Params{
		"url": "https://bbs.hupu.com/644373697.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hupu/thread-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Hupu thread link such as https://bbs.hupu.com/644373697.html, or just the thread ID 644373697. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns the comments and replies posted to a Hupu thread, ordered by rank with 20 items per page. It provides comment text, author metadata, like counts, IP locations, and indicators for highlighted replies. Provide a full thread URL or numeric thread ID to start traversing pages.

### Use cases

- Analyze community sentiment and popular viewpoints on specific sports discussions.
- Track engagement and upvote counts across top-ranked community comments.
- Identify active forum contributors by inspecting author IDs and posting locations.
- Archive discussion records and user debates from public community threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hupu/thread-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bbs.hupu.com/644373697.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Hupu thread link such as https://bbs.hupu.com/644373697.html, or just the thread ID 644373697. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "thread_replies",
  "count": 20,
  "next_page_token": "pt1.nehTbnStc-smpO9sWplBJuTrkIyycsT4f1F7o7PvSdWbGpkInD8NybCCFn3ja3tKFdvZqaTJToqiBUmg_0IpgnhfyUnTNwaUdvdx03MvwjdgpidTYyOKC4-8i6FdlcW41eXrZtIG6tkuJ7L-uOR_qbtJq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hupu",
  "results": [
    {
      "author_id": "218309",
      "author_username": "南小区周杰伦",
      "collected_at": "2026-12-27T08:40:35+00:00",
      "id": "17384",
      "ip_location": "江苏",
      "is_light": true,
      "light_count": 1413,
      "platform": "hupu",
      "posted_at": "2026-12-02T12:20:39+00:00",
      "rank": 1,
      "text": "越南军人警察都从商，互相制衡，以毒攻毒",
      "thread_id": "644373697",
      "thread_url": "https://bbs.hupu.com/644373697.html",
      "total_count": 709
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the reply. |
| `results[].text` | Text content of the reply. |
| `results[].author_username` | Username of the member who posted the reply. |
| `results[].author_id` | Unique identifier of the author profile. |
| `results[].posted_at` | Timestamp indicating when the comment was submitted. |
| `results[].light_count` | Total count of upvotes received by the reply. |
| `results[].is_light` | Flag indicating whether the reply is featured as a highlighted comment. |
| `results[].ip_location` | Geographical province or region detected from the author IP address. |
| `results[].rank` | Sequential rank number of the reply within the thread. |
| `next_page_token` | Pagination cursor string to pass into subsequent calls for the next batch of replies. |

### Notes

- The url parameter accepts either a complete thread link (such as https://bbs.hupu.com/644373697.html) or just the numeric thread ID.
- Pass the next_page_token value into page_token on subsequent requests to retrieve additional pages.
- Each page returns up to 20 replies, and the final page omits next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hupu/thread-replies.json`](../../../catalog/models/hupu/thread-replies.json) · Store page: https://www.sandbase.ai/model/hupu/thread-replies
