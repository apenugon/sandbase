# V2EX Node Topics API: pricing, parameters and code examples

`v2ex/node-posts` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fnode-posts#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List the newest topics from a specific V2EX node using its short name identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fnode-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fnode-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/node-posts", "node": "python"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/node-posts', {'node': 'python'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("v2ex/node-posts", {
  "node": "python"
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
	result, err := c.Run(ctx, "v2ex/node-posts", sandbase.Params{
		"node": "python",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/v2ex/node-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `node` | string | yes | A V2EX node's short name, the part after /go/ in its link, such as python, jobs, make or apple. Case does not matter.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the latest discussions from a specified V2EX node, ordered from newest to oldest. It requires the node's short name and accepts an optional limit parameter to cap the number of returned items. Each entry provides the topic title, full text content, author details, timestamps, and reply counts.

### Use cases

- Track community discussions and technical questions within specific programming language nodes.
- Monitor hiring announcements and job listings in recruitment-focused nodes.
- Analyze user sentiment and feedback on specific hardware or developer tools.
- Aggregate recent community posts into internal developer notification feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/node-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"node": "python"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `node` | string | Yes | A V2EX node's short name, the part after /go/ in its link, such as python, jobs, make or apple. Case does not matter. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "node_posts",
  "count": 10,
  "platform": "v2ex",
  "results": [
    {
      "author_avatar_url": "https://cdn.v2ex.com/gravatar/4dae02ea3d84a8c34fec215b261bfb5f?s=73&d=retro",
      "author_id": "36993",
      "author_username": "julyclyde",
      "category": "Python",
      "category_id": "python",
      "collected_at": "2026-12-27T08:46:50+00:00",
      "comment_count": 18,
      "edited_at": "2026-12-25T05:00:31+00:00",
      "id": "1267548",
      "platform": "v2ex",
      "posted_at": "2026-12-25T05:00:31+00:00",
      "rank": 1,
      "text": "story：\r\n在做一个从 UGC 里删除广告的文字过滤器，输入是 json 的，为了方便处理就用 json.loads()处理成 dict，此时有一步 logger.debug(str(dict))作为记录。之所以不直接把 json 发给 logger 是因为 json 里汉字都是 escape 过的，而 di...",
      "title": "dict 转 str 的时候怎么控制很细节的具体行为？",
      "url": "https://www.v2ex.com/t/1267548"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of topic records returned in the response. |
| `results[].id` | The unique numerical identifier of the V2EX topic. |
| `results[].title` | The title of the topic. |
| `results[].url` | The direct URL to the discussion topic on V2EX. |
| `results[].text` | The full body text content of the topic. |
| `results[].category_id` | The short name identifier of the node. |
| `results[].author_username` | The username of the member who posted the topic. |
| `results[].comment_count` | The number of replies associated with the topic. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the topic was posted. |

### Notes

- The node parameter accepts the URL segment following /go/ in a V2EX link and ignores letter case.
- This endpoint returns approximately 10 newest topics per request and does not provide pagination.
- Setting the limit parameter only truncates the returned list to at most that number of items.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/node-posts.json`](../../../catalog/models/v2ex/node-posts.json) · Store page: https://www.sandbase.ai/model/v2ex/node-posts
