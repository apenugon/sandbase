# PTT Board Post Search API: pricing, parameters and code examples

`ptt/search` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fsearch#inspect)

**Price:** $0.019188 per run in this example (actual price may vary) · **Modes:** sync

Search for posts within a specified PTT board using title keywords or platform operators.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/search", "board": "Stock", "keyword": "台積電"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/search', {'board': 'Stock', 'keyword': '台積電'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ptt/search", {
  "board": "Stock",
  "keyword": "台積電"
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
	result, err := c.Run(ctx, "ptt/search", sandbase.Params{
		"board": "Stock",
		"keyword": "台積電",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ptt/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string | yes | A board name such as Stock or Gossiping, in any case, or a board link.  |
| `keyword` | string | yes | Words in the post title, up to 100 characters, or one of PTT's operators: author:account, recommend:50, thread:title. In hot_boards it filters by board name or title.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Returns posts from a target PTT board whose titles match the search query, ordered newest first. Each page delivers up to 20 results with post metadata including author IDs, timestamps, categories, and push scores. Queries require a board identifier and a keyword or native search operator.

### Use cases

- Track mentions of specific company names or tickers within the Stock board.
- Find high-engagement discussions using the recommend operator.
- Audit historical post titles submitted by a specific user account.
- Isolate posts under specific bracketed title tags like news reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "Stock", "keyword": "台積電"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | Yes | A board name such as Stock or Gossiping, in any case, or a board link. |
| `keyword` | string | Yes | Words in the post title, up to 100 characters, or one of PTT's operators: author:account, recommend:50, thread:title. In hot_boards it filters by board name or title. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.g4o4K8yQ_r-wugPqy8keIqdfM-7n1axfOeUTJoZNoi0osDfDZMHrgdGWI7Zzx6S0MANkC2-DQ1q65YVhVHMwFfwIUSOmfFK49hYIR-mt1cTkRfttDVUTbAGw_AUbQqTMyry5HcW1vaaOEzjwdAik5LINk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ptt",
  "results": [
    {
      "author_id": "GNZ48",
      "community_name": "Stock",
      "id": "M.1798291228.A.D32",
      "is_pinned": false,
      "platform": "ptt",
      "posted_at": "2026-12-26T13:20:28+00:00",
      "posted_date_label": "12/26",
      "push_score": 38,
      "push_score_label": "38",
      "rank": 1,
      "title": "[新聞] 台積電產能利用率逼近97%！外媒爆明年Q1",
      "title_category": "新聞",
      "url": "https://www.ptt.cc/bbs/Stock/M.1798291228.A.D32.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the post. |
| `results[].title` | Full post title string. |
| `results[].title_category` | Bracketed category label extracted from the start of the title. |
| `results[].author_id` | PTT account identifier of the post author. |
| `results[].community_name` | Name of the PTT board containing the post. |
| `results[].posted_at` | Publication timestamp in UTC format. |
| `results[].push_score` | Net engagement score calculated as positive pushes minus negative boos. |
| `results[].push_score_label` | Score display string shown on the board list, including threshold symbols. |
| `next_page_token` | Cursor string to supply in page_token to fetch the next batch of older posts. |

### Notes

- A board parameter is required because PTT does not support global site-wide searches.
- The keyword field accepts terms up to 100 characters or native search operators such as author:account, recommend:50, and thread:title.
- Pass next_page_token as page_token on subsequent calls to fetch older posts while keeping all other parameters identical.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/search.json`](../../../catalog/models/ptt/search.json) · Store page: https://www.sandbase.ai/model/ptt/search
