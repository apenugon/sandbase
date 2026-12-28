# Discourse Forum Post Search API: pricing, parameters and code examples

`discourse/search-posts` · data API · Discourse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discourse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discourse%2Fsearch-posts#inspect)

**Price:** $0.013209 per run in this example (actual price may vary) · **Modes:** sync

Search public forum posts and replies across supported Discourse communities using full-text keywords.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Fsearch-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Fsearch-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discourse/search-posts", "keyword": "qwen"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discourse/search-posts', {'keyword': 'qwen'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discourse/search-posts", {
  "keyword": "qwen"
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
	result, err := c.Run(ctx, "discourse/search-posts", sandbase.Params{
		"keyword": "qwen",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discourse/search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected.  |
| `keyword` | string | yes | Full-text search words, such as qwen, cuda or mcp.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns public posts, discussion topics, author details, and engagement metrics matching a text query from select developer forums. It requires a search keyword and optionally accepts a target community and a pagination token. Each response delivers up to 50 ranked results per page.

### Use cases

- Track technical bug reports and troubleshooting discussions for specific open-source models.
- Monitor community questions and feedback regarding developer tools such as Cursor or n8n.
- Extract code snippets and workarounds discussed in PyTorch forum conversations.
- Analyze user engagement and reaction counts on artificial intelligence development topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discourse/search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "qwen"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Full-text search words, such as qwen, cuda or mcp. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |
| `site` | string | No | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_posts",
  "count": 50,
  "next_page_token": "pt1.riIaugAAfuD3Eo6sp85u3ywd1wmdu9hHxNXkjpW-5NC2HfB4V6ZCaLfOvLHg8RRU-CpGSHEyA36advmj8-seCckNfHOxGWwGUqlXP08hxu8OY1AK3zLpENFapfBkeBo4ciPVr2BglaRmr4kc_3MihBj4t...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "discourse",
  "results": [
    {
      "author_name": "Yang",
      "author_username": "luohuashijieyoufengj",
      "collected_at": "2026-12-27T08:39:10+00:00",
      "excerpt": "After changing the patch_size parameter in qwen-image-edit-2509/processor/preprocessor_config.json from 14 to 7, I can train normally, but the error occured ...",
      "id": "246931",
      "like_count": 1,
      "platform": "discourse",
      "post_number": 1,
      "posted_at": "2025-12-03T01:37:23.878000+00:00",
      "rank": 1,
      "site": "huggingface",
      "topic_id": "171075",
      "topic_title": "An error occurred after modify the patch size of qwen image edit",
      "url": "https://discuss.huggingface.co/t/an-error-occurred-after-modify-the-patch-size-of-qwen-image-edit/171075/1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the forum post. |
| `results[].topic_id` | Unique identifier of the topic containing the post. |
| `results[].topic_title` | Title of the discussion topic. |
| `results[].post_number` | Position of the post in the thread, where 1 indicates the opening post. |
| `results[].excerpt` | Text snippet displaying the keyword match from the post body. |
| `results[].author_username` | Username of the member who contributed the post. |
| `results[].like_count` | Total count of likes received on the post. |
| `results[].url` | Direct URL to view the post on the source forum. |
| `next_page_token` | Token used to retrieve the subsequent page of search results. |

### Notes

- Supported values for the site parameter are huggingface, pytorch, openai, cursor, and n8n.
- Each page yields up to 50 results ordered by rank beginning at 1.
- Pass the next_page_token string into the page_token field of subsequent requests with other parameters unchanged.
- The last page of results contains no next_page_token.

### Pricing

$0.013209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discourse/search-posts.json`](../../../catalog/models/discourse/search-posts.json) · Store page: https://www.sandbase.ai/model/discourse/search-posts
