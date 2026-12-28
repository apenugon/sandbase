# V2EX Topic Details API: pricing, parameters and code examples

`v2ex/post-detail` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fpost-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata and body text for a single V2EX topic using its URL or numeric identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/post-detail", "url": "https://www.v2ex.com/t/1264402"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/post-detail', {'url': 'https://www.v2ex.com/t/1264402'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("v2ex/post-detail", {
  "url": "https://www.v2ex.com/t/1264402"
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
	result, err := c.Run(ctx, "v2ex/post-detail", sandbase.Params{
		"url": "https://www.v2ex.com/t/1264402",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/v2ex/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A V2EX topic link such as https://www.v2ex.com/t/1264402, with or without a #reply part, or just the number 1264402. Other forms are rejected.  |

## Details

This endpoint returns content and metadata for an individual V2EX forum discussion. It provides the topic title, body text, author details, node category, and comment count. Requests require either a direct topic URL or a topic ID.

### Use cases

- Extract the original post text and media links from a specific discussion thread.
- Retrieve author details and node classifications for topic categorization.
- Track comment volume and modification timestamps on active discussions.
- Archive forum thread content by querying numeric topic IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.v2ex.com/t/1264402"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A V2EX topic link such as https://www.v2ex.com/t/1264402, with or without a #reply part, or just the number 1264402. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "v2ex",
  "results": {
    "author_avatar_url": "https://cdn.v2ex.com/gravatar/987080e71e946b5175326010800f9aed?s=73&d=retro",
    "author_id": "774332",
    "author_username": "zhe3953",
    "category": "汽车",
    "category_id": "car",
    "collected_at": "2026-12-27T08:46:52+00:00",
    "comment_count": 176,
    "edited_at": "2026-12-14T01:06:26+00:00",
    "id": "1264402",
    "platform": "v2ex",
    "posted_at": "2026-12-14T01:06:26+00:00",
    "text": "上次发帖是 2025 年 11 月 13 日，当时问各位 V 友买 BYD 还是大众。一年过去，最后选择了大众。感谢各位当时的建议。\r\n\r\nhttps://imgly.net/i/2026/12/14/87690122.jpg",
    "title": "提车了",
    "url": "https://www.v2ex.com/t/1264402"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the topic. |
| `results.title` | Title of the topic. |
| `results.text` | Full text content and links contained in the topic body. |
| `results.author_username` | Username of the account that started the topic. |
| `results.author_avatar_url` | URL pointing to the author profile image. |
| `results.category` | Display name of the forum node where the topic is located. |
| `results.category_id` | System identifier or slug of the forum node. |
| `results.comment_count` | Total count of replies posted on the topic. |
| `results.posted_at` | ISO 8601 timestamp indicating when the topic was originally posted. |
| `results.edited_at` | ISO 8601 timestamp indicating when the topic was last modified. |

### Notes

- The url input accepts a complete V2EX link (with or without a #reply fragment) or solely the numeric topic ID.
- Discussion replies are not included in this response and must be accessed via comment endpoints.
- Invalid URL formats or non-numeric ID strings are rejected.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/post-detail.json`](../../../catalog/models/v2ex/post-detail.json) · Store page: https://www.sandbase.ai/model/v2ex/post-detail
