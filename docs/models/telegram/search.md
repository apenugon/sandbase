# Telegram Public Channel Message Search API: pricing, parameters and code examples

`telegram/search` · data API · Telegram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/telegram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=telegram%2Fsearch#inspect)

**Price:** $0.001–$0.005 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search public Telegram channel messages matching a keyword query. Returns matching posts along with channel metadata, view counts, and post timestamps.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=20 | 0.001 |
| limit=100 | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "telegram/search", "keyword": "bitcoin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('telegram/search', {'keyword': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("telegram/search", {
  "keyword": "bitcoin"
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
	result, err := c.Run(ctx, "telegram/search", sandbase.Params{
		"keyword": "bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/telegram/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `since` | string |  | Sets the lower message date bound for the search action. It does not filter by group creation date, and channel_posts has no date filter.  |
| `until` | string |  | Sets the upper message date bound (beforeDate) for the search action. Used alongside since to narrow public message results; it does not guarantee complete message coverage within the specified range.  |
| `keyword` | string | yes | Specifies the message search query for the search action in public channels. It does not search contact lists or private chats.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

Retrieves public messages matching a keyword from open Telegram channels. Requires a search query string and supports optional date boundaries and pagination parameters. Returns message text, viewer metrics, and originating channel details.

### Use cases

- Track mentions of brand names and products across open Telegram channels.
- Monitor breaking industry news and financial discussions in real time.
- Analyze message engagement by inspecting view counts across different channels.
- Gather community sentiment on specific topics discussed in broadcast feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/telegram/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the message search query for the search action in public channels. It does not search contact lists or private chats. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `since` | string | No | Sets the lower message date bound for the search action. It does not filter by group creation date, and channel_posts has no date filter. |
| `until` | string | No | Sets the upper message date bound (beforeDate) for the search action. Used alongside since to narrow public message results; it does not guarantee complete message coverage within the specified range. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.KAodV5ey1sBl1IJ014qz-UDI6BgcXaZnQQ3UwV98-XIZekIsMwX283Yzzkk4CXekhyoe6hldkVYPynn5-6Up35TGUeSIFY16Vi-PUhiotZSdH8ik1HKf629mqiPjNU0U9U8FVmpyHlOY_eXLGo3JNTX73...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "telegram",
  "results": [
    {
      "channel_description": "The most advanced #blockchain tracker and analytics system reporting large and interesting transactions as they happen. All data available through our API.",
      "channel_subscriber_count": 294000,
      "channel_title": "Whale Alert",
      "channel_username": "whale_alert_io",
      "id": 106704,
      "platform": "telegram",
      "posted_at": "2026-12-26T23:09:49+00:00",
      "text": "📉 📉 📉 Bitcoin 2026 price forecasts range from $10,000 crash warning to $1.33 million bull target as the asset falls 49.4% in 2026 Read Analysis",
      "url": "https://t.me/whale_alert_io/106704",
      "view_count": 7290
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed to retrieve the subsequent page of search results. |
| `results[].channel_title` | Name of the channel hosting the post. |
| `results[].channel_username` | Username handle of the channel. |
| `results[].channel_subscriber_count` | Total subscriber count of the channel. |
| `results[].text` | Content body of the message. |
| `results[].posted_at` | Timestamp indicating when the post appeared. |
| `results[].view_count` | Total view count recorded for the message. |
| `results[].url` | Direct link to the message on Telegram. |

### Notes

- Pass the previous response's next_page_token into page_token to retrieve subsequent results.
- Result limit accepts values from 1 to 100, defaulting to 20 when omitted.
- The since and until parameters constrain results by message timestamp, but private chats and contact lists are excluded.

### Pricing

$0.001 per block of 20 rows: the default 20 rows cost $0.001, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/telegram/search.json`](../../../catalog/models/telegram/search.json) · Store page: https://www.sandbase.ai/model/telegram/search
