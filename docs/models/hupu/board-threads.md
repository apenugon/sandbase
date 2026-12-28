# Hupu Board Threads API: pricing, parameters and code examples

`hupu/board-threads` · data API · Hupu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hupu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hupu%2Fboard-threads#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List discussion threads from a designated Hupu board using its board slug or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hupu%2Fboard-threads#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hupu%2Fboard-threads#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hupu/board-threads", "board_slug": "topic-daily-hot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hupu/board-threads', {'board_slug': 'topic-daily-hot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hupu/board-threads", {
  "board_slug": "topic-daily-hot"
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
	result, err := c.Run(ctx, "hupu/board-threads", sandbase.Params{
		"board_slug": "topic-daily-hot",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hupu/board-threads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board_slug` | string | yes | A board's address name, the part after bbs.hupu.com/, such as topic-daily-hot, or the board link. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves a ranked list of discussion threads from a specified Hupu board. It provides thread titles, author names, view metrics, reply counts, and URLs. A board slug or full board URL is required as input, with pagination available through token parameters.

### Use cases

- Track trending sports and lifestyle topics across popular Hupu boards.
- Monitor engagement metrics such as view counts and reply totals over time.
- Harvest thread identifiers for subsequent retrieval of full thread bodies.
- Analyze community activity levels and top contributors within specific forums.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hupu/board-threads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_slug": "topic-daily-hot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_slug` | string | Yes | A board's address name, the part after bbs.hupu.com/, such as topic-daily-hot, or the board link. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_threads",
  "count": 50,
  "next_page_token": "pt1.A6awtQsR3QITjfUmszhJjrPn-v3GPw8Sku8h5RpZQFPV1mQUXA8W6vilx5dRrac1_9YvOL3Oh3eGzeQyaPv53R_Mehhq4CJamS1luwgypwMjOELxJVkBbEbby1uxblybTxqimorxURaq_578YSLLhPjjw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hupu",
  "results": [
    {
      "author_username": "虎扑JR1702132662",
      "board_name": "步行街主干道",
      "collected_at": "2026-12-27T08:40:33+00:00",
      "id": "644946464",
      "light_count": 50,
      "platform": "hupu",
      "posted_at": "2026-12-26T17:01:36+00:00",
      "rank": 1,
      "reply_count": 2541,
      "title": "老哥们给看一下。急急急",
      "url": "https://bbs.hupu.com/644946464.html",
      "view_count": 1548708
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the thread. |
| `results[].title` | The headline or subject of the thread. |
| `results[].author_username` | The username of the member who started the thread. |
| `results[].board_name` | The human-readable name of the board containing the thread. |
| `results[].rank` | The position of the thread in the board listing. |
| `results[].reply_count` | The total number of replies submitted to the thread. |
| `results[].view_count` | The total number of times the thread has been viewed. |
| `results[].light_count` | The number of highlighted replies associated with the thread. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the thread was started. |
| `next_page_token` | The cursor string to pass into page_token to retrieve the next page. |

### Notes

- Set board_slug to the path segment following bbs.hupu.com/ (for example, topic-daily-hot) or supply the full board URL.
- Each page returns approximately 50 thread records.
- Pass next_page_token from the response into page_token on subsequent calls while keeping board_slug unchanged.
- The last page of results does not include a next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hupu/board-threads.json`](../../../catalog/models/hupu/board-threads.json) · Store page: https://www.sandbase.ai/model/hupu/board-threads
