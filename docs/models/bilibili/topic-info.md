# Bilibili Topic Details API: pricing, parameters and code examples

`bilibili/topic-info` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Ftopic-info#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata and engagement metrics for a Bilibili topic using its topic identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/topic-info", "topic_id": "61457"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/topic-info', {'topic_id': '61457'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/topic-info", {
  "topic_id": "61457"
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
	result, err := c.Run(ctx, "bilibili/topic-info", sandbase.Params{
		"topic_id": "61457",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/topic-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `topic_id` | string | yes | Numeric topic ID, the id of a topic_search row, or a topic link such as https://www.bilibili.com/v/topic/detail/?topic_id=61457. A topic that does not exist returns an empty result.  |

## Details

This endpoint returns detailed information and engagement statistics for a specific Bilibili topic. It requires a numeric topic ID or a full topic URL as an input. Responses include topic attributes such as title, description, cover image, and view counts.

### Use cases

- Track engagement growth and total views for promotional campaign hashtags.
- Monitor audience participation across trending video discussion topics.
- Extract topic metadata and cover images for content curation platforms.
- Analyze community activity levels by comparing topic post and discussion counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/topic-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic_id": "61457"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic_id` | string | Yes | Numeric topic ID, the id of a topic_search row, or a topic link such as https://www.bilibili.com/v/topic/detail/?topic_id=61457. A topic that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_info",
  "platform": "bilibili",
  "results": {
    "cover_url": "https://i0.hdslb.com/bfs/vc/7701fba940e721ceb756cc73694ebb8f510fe0cc.png",
    "created_at": "2022-10-12T09:08:58+00:00",
    "description": "重要的事情说三遍！原神原神原神！原神启动！",
    "discussion_count": 790175,
    "favorite_count": 54,
    "id": "61457",
    "like_count": 66,
    "name": "原神原神原神",
    "platform": "bilibili",
    "post_count": 54956,
    "share_count": 3,
    "theme_color": "#6188FF",
    "url": "https://www.bilibili.com/v/topic/detail/?topic_id=61457",
    "view_count": 321268564
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numerical identifier of the topic. |
| `results.name` | The title or display name of the topic. |
| `results.description` | The text description explaining the topic. |
| `results.cover_url` | The URL of the topic cover image. |
| `results.view_count` | The total number of views the topic has received. |
| `results.post_count` | The total number of posts associated with the topic. |
| `results.discussion_count` | The number of active discussions under the topic. |
| `results.theme_color` | The primary theme color hex code assigned to the topic page. |

### Notes

- The topic_id parameter accepts either a numeric string or a complete Bilibili topic URL.
- Querying a non-existent topic returns an empty result object.
- Engagement fields such as like_count, favorite_count, and share_count are omitted when the platform provides no data.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/topic-info.json`](../../../catalog/models/bilibili/topic-info.json) · Store page: https://www.sandbase.ai/model/bilibili/topic-info
