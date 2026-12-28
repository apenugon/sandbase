# LowEndTalk Latest Discussions API: pricing, parameters and code examples

`lowendtalk/latest-posts` · data API · LowEndTalk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lowendtalk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lowendtalk%2Flatest-posts#inspect)

**Price:** $0.001188–$0.00594 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List recent discussions from LowEndTalk with opening post text, categories, and author details using optional pagination tokens.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001188 |
| limit=20 | 0.001188 |
| limit=100 | 0.00594 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Flatest-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Flatest-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowendtalk/latest-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lowendtalk/latest-posts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lowendtalk/latest-posts", {});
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
	result, err := c.Run(ctx, "lowendtalk/latest-posts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lowendtalk/latest-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves the newest discussions across LowEndTalk, including full opening post content in plain text and HTML format. Callers can set a custom limit or leave inputs empty to read the default batch. Subsequent results can be fetched by passing the returned token back into the next request.

### Use cases

- Track new hosting provider offers and discount promotions across the forum.
- Monitor server outage reports and security incident announcements in real time.
- Aggregate web hosting community discussions into a centralized dashboard.
- Analyze discussion topics and member activity trends across different forum categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lowendtalk/latest-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "latest_posts",
  "count": 20,
  "next_page_token": "pt1.a2PHjyUTPaMkZ1kQ-5w8_MC1hZTKTht31MG1HIqKUE5iRbv-9tDaW11_VkYJzPLSkD_t0Y2AbizI1Pii1RhhDY3QmxXErXoSukhza2A1ruuHYfODMLl9Q14LXnkq2O3M6BdNsJWr9IBtBkuUtBhQH0JjZ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lowendtalk",
  "results": [
    {
      "author_username": "insevens",
      "category": "General",
      "collected_at": "2026-12-27T08:40:57+00:00",
      "id": "225600",
      "platform": "lowendtalk",
      "posted_at": "2026-12-27T08:38:34+00:00",
      "rank": 1,
      "text": "Hi everyone, I'm currently renting multiple VPS instances. Considering the long-term costs, I'm planning to purchase a physical server, colocate it in a data...",
      "text_html": "<p>Hi everyone, I&#039;m currently renting multiple VPS instances. Considering the long-term costs, I&#039;m planning to purchase a physical server, colocate...",
      "title": "Moving from Multiple VPS Instances to a Colocated Dell R740xd with Dual Xeon Platinum 8268",
      "url": "https://lowendtalk.com/discussion/225600/moving-from-multiple-vps-instances-to-a-colocated-dell-r740xd-with-dual-xeon-platinum-8268"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token string to pass into the next request to retrieve the following page of discussions. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of discussions exist. |
| `results[].id` | Unique numeric identifier for the forum discussion. |
| `results[].title` | Title of the discussion thread. |
| `results[].category` | Forum category assigned to the discussion. |
| `results[].author_username` | Username of the account that started the discussion. |
| `results[].posted_at` | Timestamp showing when the thread was originally posted in UTC. |
| `results[].text` | Full plain text content of the opening post. |
| `results[].url` | Web address linking directly to the forum discussion thread. |

### Notes

- Set limit between 1 and 100 discussions per call; the default value is 20.
- Supply next_page_token as page_token in the following call to retrieve subsequent rows; tokens remain valid for 24 hours.
- The next_page_token field is omitted on the final page of results.

### Pricing

$0.001188 per block of 20 rows: the default 20 rows cost $0.001188, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lowendtalk/latest-posts.json`](../../../catalog/models/lowendtalk/latest-posts.json) · Store page: https://www.sandbase.ai/model/lowendtalk/latest-posts
