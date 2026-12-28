# Discourse Topic Posts API: pricing, parameters and code examples

`discourse/topic-detail` · data API · Discourse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discourse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discourse%2Ftopic-detail#inspect)

**Price:** $0.005041 per run in this example (actual price may vary) · **Modes:** sync

Get posts and thread metrics from a forum topic using a topic URL or numeric topic identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005041 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005041)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Ftopic-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discourse%2Ftopic-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discourse/topic-detail", "url": "https://discuss.huggingface.co/t/some-topic/193250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discourse/topic-detail', {'url': 'https://discuss.huggingface.co/t/some-topic/193250'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discourse/topic-detail", {
  "url": "https://discuss.huggingface.co/t/some-topic/193250"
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
	result, err := c.Run(ctx, "discourse/topic-detail", sandbase.Params{
		"url": "https://discuss.huggingface.co/t/some-topic/193250",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discourse/topic-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A topic link on one of the five forums, such as https://discuss.huggingface.co/t/some-topic/193250, or just the topic ID 193250 together with site. Other forms are rejected before any charge.  |
| `site` | string |  | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns up to the first 20 posts of a Discourse discussion thread, including post text, author names, timestamps, and reply hierarchy. Each entry also provides thread-level metrics such as view counts, total replies, and like counts. Queries require a full topic URL or a topic identifier combined with the target forum name.

### Use cases

- Analyze user feedback and technical troubleshooting discussions from developer forums.
- Monitor question resolution rates and answer structures within open-source communities.
- Extract conversational training data from machine learning discourse threads.
- Track community engagement and view metrics for specific product announcements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discourse/topic-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://discuss.huggingface.co/t/some-topic/193250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A topic link on one of the five forums, such as https://discuss.huggingface.co/t/some-topic/193250, or just the topic ID 193250 together with site. Other forms are rejected before any charge. |
| `site` | string | No | Which forum: huggingface (Hugging Face, the default), pytorch (PyTorch), openai (OpenAI Community), cursor (Cursor Forum) or n8n (n8n Community). Other values are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_detail",
  "count": 19,
  "platform": "discourse",
  "results": [
    {
      "author_name": "Utsab Dahal",
      "author_username": "utsabdahal34",
      "collected_at": "2026-12-27T08:39:10+00:00",
      "id": "280674",
      "platform": "discourse",
      "post_number": 1,
      "posted_at": "2026-12-07T03:56:14.490000+00:00",
      "rank": 1,
      "reply_count": 3,
      "site": "huggingface",
      "text": "I’ve been working on Stepfork , an open-source Python toolkit for behavioral regression testing of AI agents.\n\n One problem I’ve been exploring:\n\n An AI agen...",
      "topic_id": "193250",
      "topic_like_count": 13,
      "topic_reply_count": 8,
      "topic_title": "I built an open-source tool for testing AI agent regressions. Looking for independent testers and feedback",
      "topic_view_count": 483,
      "updated_at": "2026-12-07T03:56:14.490000+00:00",
      "url": "https://discuss.huggingface.co/t/i-built-an-open-source-tool-for-testing-ai-agent-regressions-looking-for-independent-testers-and-feedback/193250/1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of post records returned in the response. |
| `results[].id` | The unique identifier of the forum post. |
| `results[].post_number` | The sequential position of the post within the thread, starting at 1 for the original post. |
| `results[].text` | The plain text content of the post. |
| `results[].author_username` | The forum handle of the member who contributed the post. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the post appeared. |
| `results[].reply_to_post_number` | The post number of the earlier message this post responds to, when applicable. |
| `results[].topic_title` | The main headline of the forum topic. |
| `results[].topic_view_count` | The total view count accumulated by the topic thread. |

### Notes

- Provide either a complete topic URL or a numeric topic identifier paired with the site parameter.
- Valid site values are huggingface, pytorch, openai, cursor, and n8n.
- The call returns at most the first 20 posts in the topic; specifying limit trims this list to the chosen count.

### Pricing

$0.005041 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discourse/topic-detail.json`](../../../catalog/models/discourse/topic-detail.json) · Store page: https://www.sandbase.ai/model/discourse/topic-detail
