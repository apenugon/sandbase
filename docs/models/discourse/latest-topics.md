# Discourse Latest Topics API: pricing, parameters and code examples

`discourse/latest-topics` · data API · Discourse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discourse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discourse%2Flatest-topics#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List the latest active public topics from developer and AI Discourse forums with engagement metrics and category tags. Accepts an optional forum identifier and pagination token.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Flatest-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Flatest-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discourse/latest-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discourse/latest-topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discourse/latest-topics", {});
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
	result, err := c.Run(ctx, "discourse/latest-topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discourse/latest-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns the most recently active public discussions across supported Discourse forums such as Hugging Face, PyTorch, OpenAI, Cursor, and n8n. Each result includes topic titles, URLs, timestamps, engagement metrics, and status flags. Callers select the target forum via the site parameter and navigate pages using page tokens.

### Use cases

- Track new community discussions and technical questions across AI platforms.
- Monitor community engagement metrics such as view counts, replies, and likes for recent threads.
- Aggregate recent forum activity into custom developer dashboards.
- Discover trending topics and active issues in developer tool ecosystems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discourse/latest-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |
| `site` | string | No | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "latest_topics",
  "count": 30,
  "next_page_token": "pt1.brKLsjp4Rdlln66D8bauxCgkv27P4XkFJsG0iMvTvxtDiIj3FEHrf2DpOsbHIsqE1CDtd6QGFpV1fFwCtmsi6tBi0j14osAbMf7A9fb-GbIS7MohjPXAc2ZJijbblENb_rX0-BwKe5n6MLcYZh4oOra8M...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "discourse",
  "results": [
    {
      "category_id": "65",
      "collected_at": "2026-12-27T08:39:09+00:00",
      "id": "194554",
      "is_closed": false,
      "is_pinned": false,
      "last_reply_at": "2026-12-27T08:35:55.303000+00:00",
      "like_count": 1,
      "platform": "discourse",
      "post_count": 7,
      "posted_at": "2026-12-25T12:39:42.936000+00:00",
      "rank": 1,
      "reply_count": 4,
      "site": "huggingface",
      "slug": "what-should-an-ai-agent-do-when-a-tool-call-loses-its-receipt-a-local-brapai-recovery-test",
      "tags": [],
      "title": "What should an AI agent do when a tool call loses its receipt? A local BrapAI recovery test",
      "url": "https://discuss.huggingface.co/t/what-should-an-ai-agent-do-when-a-tool-call-loses-its-receipt-a-local-brapai-recovery-test/194554",
      "view_count": 95
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the forum topic as a string. |
| `results[].site` | Identifier of the Discourse forum where the topic is hosted. |
| `results[].title` | Title text of the discussion topic. |
| `results[].url` | Direct web URL to the topic on the source forum. |
| `results[].category_id` | Identifier of the forum category under which the topic is filed. |
| `results[].posted_at` | Timestamp when the topic was originally posted. |
| `results[].last_reply_at` | Timestamp of the most recent reply in the topic. |
| `results[].view_count` | Total number of views the topic has received. |
| `results[].reply_count` | Total number of replies submitted to the topic. |
| `next_page_token` | Opaque cursor string to pass as page_token for retrieving the next set of results. |

### Notes

- Supported values for site are huggingface, pytorch, openai, cursor, and n8n; other values result in an error.
- Omitting site defaults to the huggingface forum.
- Each response returns up to 30 topics sorted by activity rank.
- Pass next_page_token back as page_token to retrieve subsequent pages until next_page_token is null.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discourse/latest-topics.json`](../../../catalog/models/discourse/latest-topics.json) · Store page: https://www.sandbase.ai/model/discourse/latest-topics
