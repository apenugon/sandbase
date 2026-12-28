# Douban Group Topics API: pricing, parameters and code examples

`douban/group-topics` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-topics#inspect)

**Price:** $0.043188 per run in this example (actual price may vary) · **Modes:** sync

List topics from a Douban group sorted by newest activity, with pinned topics at the top of the first page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.043188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.043188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/group-topics", "group_id": "https://www.douban.com/group/692275/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/group-topics', {'group_id': 'https://www.douban.com/group/692275/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/group-topics", {
  "group_id": "https://www.douban.com/group/692275/"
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
	result, err := c.Run(ctx, "douban/group-topics", sandbase.Params{
		"group_id": "https://www.douban.com/group/692275/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/group-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `group_id` | string | yes | A Douban group: its numeric ID (692275 in douban.com/group/692275) or the group link https://www.douban.com/group/692275/. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 topics per page; the first page starts with the pinned…  |

## Details

Retrieves discussion topics from a specific Douban group, returning 20 items per page. Requests require either a numeric group ID or a complete Douban group URL. Output includes topic titles, author details, reply and like metrics, timestamps, and pagination cursors.

### Use cases

- Monitor community discussions and trending subjects within interest-based groups.
- Track discussion volume and user participation rates using reply and like counts.
- Identify frequent contributors and active members within specific forum communities.
- Collect thread metadata for topic modeling and sentiment analysis of group conversations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/group-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_id": "https://www.douban.com/group/692275/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_id` | string | Yes | A Douban group: its numeric ID (692275 in douban.com/group/692275) or the group link https://www.douban.com/group/692275/. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 topics per page; the first page starts with the pinned topics. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group_topics",
  "count": 20,
  "next_page_token": "pt1.owB9pp8VDsGuTALHYAH-GKG4JDIkFy51J_MOo0rYoZzgsu7-ZgCo-WAr4JDc_btoAbwUdTUAs4-H_14CwZxmeHJTVqGDuzH8v4um2YTfPpDbdZVtbWEkSljcrvLqJ9aQz7l-2B2NZpgmhWbkCybp2pwc-...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "douban",
  "results": [
    {
      "author_id": "53141190",
      "author_name": "老甜子",
      "author_username": "smileforyou",
      "collected_at": "2026-12-27T18:13:50+00:00",
      "cover_url": "https://img3.doubanio.com/view/group_topic/sqxs/public/p758829699.jpg",
      "id": "509944719",
      "is_elite": false,
      "like_count": 0,
      "platform": "douban",
      "posted_at": "2026-12-27T12:32:41+00:00",
      "rank": 1,
      "reply_count": 9,
      "title": "我对种菜种花有一种近乎执着的热情",
      "url": "https://www.douban.com/group/topic/509944719/?_spm_id=NTMxNDExOTA"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the topic. |
| `results[].title` | Title of the topic thread. |
| `results[].url` | Web link to the topic on Douban. |
| `results[].posted_at` | Timestamp indicating when the topic was originally posted. |
| `results[].author_name` | Display name of the author. |
| `results[].author_id` | Unique identifier of the author. |
| `results[].reply_count` | Total count of replies on the topic. |
| `results[].like_count` | Total count of likes on the topic. |
| `results[].is_elite` | Indicates whether the topic is marked as featured or elite. |
| `next_page_token` | Opaque cursor string to supply as page_token in the subsequent request for the next page. |

### Notes

- The group_id parameter accepts either a raw numeric ID or a full URL in the format https://www.douban.com/group/692275/.
- Each call returns 20 topics, with pinned threads positioned at the start of the first page.
- Pass next_page_token into page_token to fetch subsequent pages; the last page omits this token.
- Full topic text and user replies are not included and require the separate group_topic endpoint.

### Pricing

$0.043188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/group-topics.json`](../../../catalog/models/douban/group-topics.json) · Store page: https://www.sandbase.ai/model/douban/group-topics
