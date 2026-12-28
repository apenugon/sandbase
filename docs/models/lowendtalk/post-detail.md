# LowEndTalk Discussion Details API: pricing, parameters and code examples

`lowendtalk/post-detail` · data API · LowEndTalk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lowendtalk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fpost-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get the title, opening post content, author, and timestamp of a LowEndTalk discussion by URL or discussion ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowendtalk/post-detail", "url": "https://lowendtalk.com/discussion/224003"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lowendtalk/post-detail', {'url': 'https://lowendtalk.com/discussion/224003'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lowendtalk/post-detail", {
  "url": "https://lowendtalk.com/discussion/224003"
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
	result, err := c.Run(ctx, "lowendtalk/post-detail", sandbase.Params{
		"url": "https://lowendtalk.com/discussion/224003",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lowendtalk/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A LowEndTalk discussion link such as https://lowendtalk.com/discussion/224003, with or without the title part, or just the discussion number 224003. Other forms are rejected.  |

## Details

This endpoint returns details for a single LowEndTalk discussion thread, providing the opening post in both plain text and HTML formats. It requires either a direct discussion link or the numeric discussion ID. Subsequent comments and replies are excluded from the result.

### Use cases

- Archive the opening post content and metadata of hosting promotions.
- Extract clean text and HTML from discussion threads for feed readers.
- Monitor specific provider announcement threads by thread ID.
- Index forum topics and original poster usernames for research databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lowendtalk/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://lowendtalk.com/discussion/224003"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A LowEndTalk discussion link such as https://lowendtalk.com/discussion/224003, with or without the title part, or just the discussion number 224003. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "lowendtalk",
  "results": {
    "author_username": "AiHubOne",
    "collected_at": "2026-12-27T08:40:58+00:00",
    "id": "224003",
    "platform": "lowendtalk",
    "posted_at": "2026-11-27T15:11:00+00:00",
    "text": "go",
    "text_html": "<p>go</p>",
    "title": "DEDIROCK'S 2ND ANNUAL BLACK FRIDAY DEALS & LET SCAVENGER HUNT™ >> $1000 Cash Prize",
    "url": "https://lowendtalk.com/discussion/224003"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The numeric identifier of the discussion thread. |
| `results.title` | The title of the discussion thread. |
| `results.author_username` | The username of the member who started the thread. |
| `results.posted_at` | The ISO 8601 timestamp when the discussion was first posted. |
| `results.collected_at` | The ISO 8601 timestamp when the data was retrieved. |
| `results.text` | The plain text content of the opening post. |
| `results.text_html` | The raw HTML content of the opening post. |
| `results.url` | The canonical web address for the discussion thread. |

### Notes

- The url input accepts full discussion links with or without title slugs, or standalone numeric discussion IDs.
- Only the opening post is returned; discussion comments and replies are not included.
- Non-standard URL formats are rejected.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lowendtalk/post-detail.json`](../../../catalog/models/lowendtalk/post-detail.json) · Store page: https://www.sandbase.ai/model/lowendtalk/post-detail
