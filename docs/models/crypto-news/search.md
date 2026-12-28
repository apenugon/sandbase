# Crypto News Article Search API: pricing, parameters and code examples

`crypto-news/search` · data API · Crypto News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-news%2Fsearch#inspect)

**Price:** $0.007209–$0.036045 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search cryptocurrency news articles by keyword, ordered from newest to oldest. Returns headlines, summaries, URLs, timestamps, and source outlets.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.007209 |
| limit=20 | 0.007209 |
| limit=100 | 0.036045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007209 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-news%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-news%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-news/search", "keyword": "bitcoin ETF"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-news/search', {'keyword': 'bitcoin ETF'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-news/search", {
  "keyword": "bitcoin ETF"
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
	result, err := c.Run(ctx, "crypto-news/search", sandbase.Params{
		"keyword": "bitcoin ETF",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-news/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Search words for search, 2 to 100 characters, such as bitcoin ETF; results are ordered from newest to oldest.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint searches news articles across cryptocurrency news platforms using text keywords. Results return in reverse chronological order with article summaries and direct links. Requests require a keyword string and accept optional pagination tokens and item limits.

### Use cases

- Monitor media coverage and breaking headlines for specific cryptocurrency tokens or protocols.
- Track regulatory filings and ETF developments across major crypto journalism outlets.
- Aggregate recent industry news summaries into a centralized market intelligence dashboard.
- Collect chronological text excerpts for cryptocurrency sentiment analysis pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-news/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "bitcoin ETF"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words for search, 2 to 100 characters, such as bitcoin ETF; results are ordered from newest to oldest. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.QwGhmWF-C_RWCDz5huE9S9d7QHquRuO_XB7WGXEJqs3Cp-8nVk4S_VHmPYGDKkQ4hT0eyhsxfhvtrWf8IiSLx8hnY-VGLvfTqRAmRhMK1S7eejRd1POOuHU8iHDleJbbd_6heU3BuZAUjl9JndoCyOpzJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_news",
  "results": [
    {
      "platform": "crypto_news",
      "project_name": null,
      "published_at": "2026-12-27T13:04:56+00:00",
      "source": "CRYPTOSLATE",
      "summary": "Bitcoin’s 2.05% drop on Coinbase between the early close and the funds’ usual valuation time could explain most of the reported premiums.",
      "title": "Why Grayscale’s Bitcoin ETFs showed premiums above 2% on Christmas Eve",
      "url": "https://cryptoslate.com/why-grayscales-bitcoin-etfs-showed-premiums-above-2-on-christmas-eve/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of article records returned in the current response. |
| `next_page_token` | Cursor string to pass in the next request to fetch the following page of results. |
| `pagination.has_more` | Indicates whether additional matching articles exist beyond the current page. |
| `results[].title` | Headline of the news article. |
| `results[].summary` | Short text excerpt summarizing the article content. |
| `results[].source` | Name of the news outlet that released the article. |
| `results[].published_at` | Timestamp showing when the article appeared, formatted in ISO 8601. |
| `results[].url` | Direct web link to the full article on the source website. |
| `results[].project_name` | Associated cryptocurrency project name if detected, otherwise null. |

### Notes

- The keyword parameter accepts a string between 2 and 100 characters.
- The limit parameter controls the number of results per page, ranging from 1 to 100 with a default of 20.
- To retrieve subsequent pages, pass the returned next_page_token into page_token while keeping other parameters identical.
- Each page token remains valid for 24 hours, and the final page omits the next_page_token field.

### Pricing

$0.007209 per block of 20 rows: the default 20 rows cost $0.007209, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-news/search.json`](../../../catalog/models/crypto-news/search.json) · Store page: https://www.sandbase.ai/model/crypto-news/search
