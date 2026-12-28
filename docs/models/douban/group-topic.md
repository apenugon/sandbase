# Douban Group Topic Details API: pricing, parameters and code examples

`douban/group-topic` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-topic#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Fetch content, metadata, and reader replies for a specific Douban group topic using its webpage URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=50 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-topic#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-topic#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/group-topic", "url": "https://www.douban.com/group/topic/495209798/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/group-topic', {'url': 'https://www.douban.com/group/topic/495209798/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/group-topic", {
  "url": "https://www.douban.com/group/topic/495209798/"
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
	result, err := c.Run(ctx, "douban/group-topic", sandbase.Params{
		"url": "https://www.douban.com/group/topic/495209798/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/group-topic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target subject URL formatted as /subject/<ID>/ on movie.douban.com, book.douban.com, or music.douban.com for reviews or comments actions, or as www.douban.com/group/topic/<ID>/ for group_topic. Long…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `max_replies` | integer |  | Limits the number of topic replies fetched by group_topic per request, accepting integers from 1 to 100 (default 20). Out-of-bounds values are clamped to boundary limits, non-parseable values revert to the default, and…  |

## Details

This endpoint returns details for a Douban group post, including post text, author profiles, group identifiers, and associated comments. It requires the topic URL and supports optional controls for page size and reply extraction limits.

### Use cases

- Extract community discussions from specific Douban interest groups.
- Monitor public sentiment and opinion shifts within niche discussion forums.
- Gather user replies and comment upvote counts for social media text analysis.
- Track author activity and group interactions for behavioral studies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/group-topic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.douban.com/group/topic/495209798/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target subject URL formatted as /subject/<ID>/ on movie.douban.com, book.douban.com, or music.douban.com for reviews or comments actions, or as www.douban.com/group/topic/<ID>/ for group_topic. Long reviews, short comments, and group topic replies are handled by separate action endpoints. |
| `max_replies` | integer | No | Limits the number of topic replies fetched by group_topic per request, accepting integers from 1 to 100 (default 20). Out-of-bounds values are clamped to boundary limits, non-parseable values revert to the default, and returned counts do not guarantee retrieval of all historical replies. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group_topic",
  "count": 1,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "douban",
  "results": [
    {
      "author_name": "这是Q版的呀",
      "author_url": "https://www.douban.com/people/143474872/",
      "group_id": "735707",
      "group_name": "懒人生活指北",
      "group_url": "https://www.douban.com/group/735707/",
      "id": "495209798",
      "platform": "douban",
      "posted_at": "2026-07-27T17:57:17+08:00",
      "replies": [
        {
          "author_name": "苏含玉",
          "author_url": "https://www.douban.com/people/wcsdmb/",
          "id": "6667902333",
          "posted_at": "2026-07-27T18:02:25+08:00",
          "text": "感觉📕还没抖平和，一张嘴就是吵架",
          "vote_count": 643
        }
      ],
      "reply_count": 483,
      "text": "今天把小红书卸载了。心里一下子松快了不少。\n\n一开始只是用它当个工具，搜点学习资料，看看生活技巧相关的内容。然而随手往下滑一滑，就不知不觉陷进乱糟糟的信息流里。\n\n慢慢地，发现被算法裹挟了，情绪拉扯，攀比的声音、无意义的争吵、很远很远的别人的生活，一股脑全推到眼前。明明这些人和事，跟我的日常一点关系都没有，却硬生...",
      "title": "卸载小红书后一身轻松",
      "url": "https://www.douban.com/group/topic/495209798/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the group topic. |
| `results[].title` | Title of the group discussion topic. |
| `results[].text` | Body text of the topic post. |
| `results[].group_name` | Name of the Douban group where the topic belongs. |
| `results[].author_name` | Display name of the user who posted the topic. |
| `results[].reply_count` | Total number of replies registered on the topic. |
| `results[].replies[].text` | Text content of an individual reply. |
| `results[].replies[].vote_count` | Number of upvotes received by the reply. |

### Notes

- Requires a valid Douban group topic URL formatted as https://www.douban.com/group/topic/<ID>/.
- The max_replies parameter accepts values between 1 and 100, defaulting to 20.
- Pagination uses next_page_token, which remains valid for 24 hours.
- The results count may not include all historical replies in a single query.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/group-topic.json`](../../../catalog/models/douban/group-topic.json) · Store page: https://www.sandbase.ai/model/douban/group-topic
