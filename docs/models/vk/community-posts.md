# VK Community Wall Posts API: pricing, parameters and code examples

`vk/community-posts` · data API · VK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vk%2Fcommunity-posts#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

List the latest posts from a public VK community wall using its numeric identifier or link. Returns up to 10 recent entries with text, media classifications, and image links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fcommunity-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fcommunity-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vk/community-posts", "community_id": "22822305"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vk/community-posts', {'community_id': '22822305'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vk/community-posts", {
  "community_id": "22822305"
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
	result, err := c.Run(ctx, "vk/community-posts", sandbase.Params{
		"community_id": "22822305",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vk/community-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `community_id` | string | yes | A public VK community: its number such as 22822305, the forms club22822305 or public22822305, or a link such as https://vk.com/club22822305. Short names like vk.com/durov cannot be turned into a number and are rejected.  |

## Details

This endpoint retrieves up to 10 of the most recent wall entries from a single public VK community. It requires a numeric community ID, standard prefixed format, or direct URL. Results provide post text, media details, and community subscriber totals without engagement metrics.

### Use cases

- Monitor fresh announcements from public VK brand pages.
- Archive recent media attachments and text entries from public groups.
- Track subscriber count changes alongside recent community activity.
- Ingest public group updates into news feeds or dashboard readers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vk/community-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community_id": "22822305"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `community_id` | string | Yes | A public VK community: its number such as 22822305, the forms club22822305 or public22822305, or a link such as https://vk.com/club22822305. Short names like vk.com/durov cannot be turned into a number and are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_posts",
  "count": 10,
  "platform": "vk",
  "results": [
    {
      "collected_at": "2026-12-27T08:47:02+00:00",
      "community_id": "22822305",
      "community_name": "ВКонтакте",
      "id": "-22822305_1743994",
      "image_count": 0,
      "image_urls": [],
      "media_type": "video",
      "platform": "vk",
      "posted_at_label": "1 декабря 2026 в 8:05",
      "rank": 1,
      "subscriber_count": 14210937,
      "text": "Встречайте совершенно новый ВКонтакте — это наше самое масштабное обновление. Пробуйте смело — на первом этапе вы сможете переключаться на прежний дизайн и о...",
      "url": "https://vk.com/wall-22822305_1743994"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of post objects returned in the results array. |
| `results[].community_id` | The numeric identifier of the VK community that owns the wall. |
| `results[].community_name` | The display name of the community. |
| `results[].subscriber_count` | The total number of followers subscribed to the community. |
| `results[].id` | The unique identifier of the post on VK. |
| `results[].posted_at_label` | The human-readable relative or absolute date string displayed by VK in Russian. |
| `results[].text` | The plain text body of the post. |
| `results[].media_type` | The primary media format attached to the entry, such as image, video, audio, or text. |
| `results[].image_urls` | A list of direct image URLs attached to the entry. |
| `results[].url` | The direct web link to the post on VK. |

### Notes

- Accepts numeric IDs (e.g. 22822305), prefixed strings (club22822305, public22822305), or full links, but rejects alphanumeric vanity screen names.
- Returns at most 10 recent posts per call; older entries and pagination are not available.
- Post timestamps are provided only as Russian display strings without standardized ISO date fields.
- Entries exclude engagement counts such as likes, reposts, comments, and view totals.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vk/community-posts.json`](../../../catalog/models/vk/community-posts.json) · Store page: https://www.sandbase.ai/model/vk/community-posts
