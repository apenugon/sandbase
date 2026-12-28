# Crypto News Article Feed API: pricing, parameters and code examples

`crypto-news/feed` · data API · Crypto News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-news%2Ffeed#inspect)

**Price:** $0.007209–$0.021627 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List cryptocurrency news articles filtered by specific crypto projects or media outlets.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.007209 |
| limit=20 | 0.007209 |
| limit=50 | 0.021627 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007209 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-news%2Ffeed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-news%2Ffeed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-news/feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-news/feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-news/feed", {});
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
	result, err := c.Run(ctx, "crypto-news/feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-news/feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `source` | string |  | One outlet for feed: coindesk, cointelegraph, theblock, decrypt, dlnews, blockbeats, bitcoincom, coinpedia, ambcrypto, cryptodaily, cryptopotato, phemex, panews, odaily, tradingview, chaincatcher or techflow.  |
| `project` | string |  | Only articles about these projects for feed, comma-separated names such as bitcoin,ethereum.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns recent cryptocurrency news stories with headlines, summaries, source outlets, and external links. You can query the entire feed or restrict results to designated projects and individual media sources.

### Use cases

- Track incoming headlines for designated assets such as Bitcoin or Ethereum.
- Aggregate stories from multiple cryptocurrency media outlets into a central dashboard.
- Feed market news summaries into automated sentiment analysis pipelines.
- Display relevant industry coverage alongside portfolio tracking interfaces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-news/feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `project` | string | No | Only articles about these projects for feed, comma-separated names such as bitcoin,ethereum. |
| `source` | string | No | One outlet for feed: coindesk, cointelegraph, theblock, decrypt, dlnews, blockbeats, bitcoincom, coinpedia, ambcrypto, cryptodaily, cryptopotato, phemex, panews, odaily, tradingview, chaincatcher or techflow. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "feed",
  "count": 20,
  "next_page_token": "pt1.HbTXruRqOlgdDQDUXwBqUiIkxQn0RoRsgMVqrdpRdtqG_v_g7Qe3h_MrR4lwdYXNUscGlpPvDtD-koq5PVd6dVPJfo407IjiCOJo08PV0sP_mVIOSG3lGtFiBHqDYNaM1Kh0KP76QhH1osbKWmW7FqwPk...",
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
      "published_at": "2026-12-27T14:46:45+00:00",
      "source": "TECHFLOW",
      "summary": "深潮 TechFlow 消息，12 月 27 日，Jupiter DAO已投票通过将主动质押奖励（ASR）计划延长至2027年，获得83%的支持票。根据提案，ASR季度奖励将削减50%，降至2500万枚JUP，年度分配总额为1亿枚JUP，资金将来自DAO现有财库，不涉及新增代币发行或解锁。",
      "title": "Jupiter DAO提案获批将ASR计划延长至2027年，JUP季度奖励削减50%",
      "url": "https://www.techflowpost.com/newsletter/151390/jupiter-dao-approves-asr-extension-to-2027-jup-quarterly-rewards-cut-50"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Headline of the news article. |
| `results[].summary` | Short overview or text excerpt from the article. |
| `results[].source` | Identifier of the media outlet that released the article. |
| `results[].url` | Direct link to the full story online. |
| `results[].published_at` | ISO 8601 timestamp indicating when the article appeared. |
| `results[].project_name` | Crypto project matched to the article, or null if unassigned. |
| `next_page_token` | Cursor string to provide in page_token to fetch the next set of results. |
| `pagination.has_more` | Boolean indicating whether additional pages exist. |

### Notes

- To paginate, pass the next_page_token into page_token while keeping all other parameters unchanged.
- The project filter accepts comma-separated names, matching articles whose title or summary references any listed name.
- The source filter accepts one outlet identifier at a time from supported options such as coindesk, cointelegraph, or decrypt.
- The limit parameter accepts integer values from 1 to 50 and defaults to 20.

### Pricing

$0.007209 per block of 20 rows: the default 20 rows cost $0.007209, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-news/feed.json`](../../../catalog/models/crypto-news/feed.json) · Store page: https://www.sandbase.ai/model/crypto-news/feed
