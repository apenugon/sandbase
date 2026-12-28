# Eastmoney Guba Post Details API: pricing, parameters and code examples

`guba/post-detail` · data API · Eastmoney Guba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eastmoney-guba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=guba%2Fpost-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get complete text and engagement statistics for a single Eastmoney Guba forum post using its web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=guba%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=guba%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "guba/post-detail", "url": "https://guba.eastmoney.com/news,600519,1809125604.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('guba/post-detail', {'url': 'https://guba.eastmoney.com/news,600519,1809125604.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("guba/post-detail", {
  "url": "https://guba.eastmoney.com/news,600519,1809125604.html"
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
	result, err := c.Run(ctx, "guba/post-detail", sandbase.Params{
		"url": "https://guba.eastmoney.com/news,600519,1809125604.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/guba/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Guba post link such as https://guba.eastmoney.com/news,600519,1809125604.html. Other forms are rejected before any charge.  |

## Details

This endpoint returns the full plain text, author information, and interaction metrics for an Eastmoney Guba post. It requires a direct post URL as the input parameter. The output provides the post title, view count, likes, comments, and stock forum identifiers.

### Use cases

- Extract retail investor sentiment and commentary for specific stock tickers.
- Track engagement numbers such as view counts, forwards, and replies across market discussion threads.
- Monitor opinion pieces and market analysis from key community authors.
- Archive raw text records of historical investor debates regarding market movements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/guba/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://guba.eastmoney.com/news,600519,1809125604.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Guba post link such as https://guba.eastmoney.com/news,600519,1809125604.html. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "guba",
  "results": {
    "author_id": "4938094150130380",
    "author_name": "天海龙",
    "collected_at": "2026-12-27T08:39:58+00:00",
    "comment_count": 167,
    "forward_count": 390,
    "id": "1809125604",
    "last_reply_at": "2026-12-22T02:33:32+00:00",
    "like_count": 365,
    "platform": "guba",
    "post_type": 20,
    "published_at": "2026-12-13T15:20:23+00:00",
    "stock_code": "cfhpl",
    "stock_name": "财富号评论",
    "text": "股市里有一个争论了几十年的问题：到底该不该割肉？\n 一派说，必须止损。亏10%不走，亏30%就走不了了，亏50%就彻底躺平了。止损是保命线，不设止损的人迟早亏光。\n 另一派说，坚决不割。好公司跌了只是暂时的，割了就是真亏，不割就还有机会。那些割在最低点的人，最后都拍断了大腿。\n 两派都有道理，两派也都有亏钱的。\n...",
    "title": "中国真正发大财的一种人：炒股不割肉！这是我对大多数股民的建议。",
    "url": "https://guba.eastmoney.com/news,cfhpl,1809125604.html",
    "view_count": 28003
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the post. |
| `results.title` | Headline or subject line of the post. |
| `results.text` | Full plain text content of the post body. |
| `results.author_name` | Display name of the author. |
| `results.stock_code` | Stock ticker or forum category identifier linked to the post. |
| `results.stock_name` | Name of the stock or discussion section where the post belongs. |
| `results.view_count` | Total number of views recorded for the post. |
| `results.comment_count` | Total number of user comments on the post. |
| `results.published_at` | UTC timestamp indicating when the post first appeared. |

### Notes

- The input url must match the standard Guba news link format, such as https://guba.eastmoney.com/news,600519,1809125604.html.
- Invalid or unsupported URL structures are rejected.
- The stock_code field may contain section tags like cfhpl instead of a numeric stock symbol for column articles.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/guba/post-detail.json`](../../../catalog/models/guba/post-detail.json) · Store page: https://www.sandbase.ai/model/guba/post-detail
