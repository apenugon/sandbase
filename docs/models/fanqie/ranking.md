# Fanqie Novel Category Rankings API: pricing, parameters and code examples

`fanqie/ranking` · data API · Fanqie Novel · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fanqie-novel.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fanqie%2Franking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked novels across Fanqie categories, segmented by reader audience and chart type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Franking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Franking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fanqie/ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fanqie/ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fanqie/ranking", {});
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
	result, err := c.Run(ctx, "fanqie/ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fanqie/ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gender` | string |  | Which readers' chart: male (default) or female; it must match the category.  |
| `list_type` | string |  | Which chart: reading (default, most read) or new (new books).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `category_id` | string |  | Category number returned by categories, such as 1141 (Western fantasy, the default).  |

## Details

This endpoint retrieves ranked novels within specific Fanqie categories for most-read or new-book charts. It accepts filters for category identifier, audience gender, and chart type, returning 20 novels per page. Responses include book titles, author names, read counts, word counts, and direct web links.

### Use cases

- Track trending web novels across specific genres such as Western fantasy.
- Benchmark reader engagement metrics against top-charting titles.
- Identify popular new releases targeted at male or female audiences.
- Collect book metadata and cover image links for reading catalog indexes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fanqie/ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | Category number returned by categories, such as 1141 (Western fantasy, the default). |
| `gender` | string | No | Which readers' chart: male (default) or female; it must match the category. |
| `list_type` | string | No | Which chart: reading (default, most read) or new (new books). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranking",
  "count": 20,
  "next_page_token": "pt1.3PHWl3Fkiv9wxbiETphq9X44Uzf9TQC8WxChgHNuriRJNppjqUamY_nsJzCAsX8g9dbR_VL8ZzFKrCltBnwzow7bxphu_KBH6imWCwLDUiDDIg-EouB582ZWPwRfxz3kOPh_ONVoYK02mUY2Zi5gga0s6...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "fanqie",
  "results": [
    {
      "author_name": "我时糕手",
      "book_id": "7654593151348247614",
      "category": "西方奇幻",
      "collected_at": "2026-12-27T16:39:33+08:00",
      "image_url": "https://p6-novel-sign.byteimg.com/novel-pic/p2o38e0ac3221c93d255029503b040bb825~tplv-resize:225:300.image?lk3s=191c1ecc&x-expires=1798169329&x-signature=X7Lu...",
      "platform": "fanqie",
      "rank": 1,
      "read_count": 540893,
      "title": "人在诡异，靠第四天灾登顶至高",
      "url": "https://fanqienovel.com/page/7654593151348247614",
      "word_count": 1125376
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of novel records returned in the current page. |
| `next_page_token` | Token string used to fetch the subsequent page of ranking results. |
| `pagination.has_more` | Flag indicating whether additional ranking pages are available. |
| `results[].author_name` | Pen name of the novel's author. |
| `results[].book_id` | Unique numeric identifier for the novel. |
| `results[].rank` | Current position of the novel on the ranking chart. |
| `results[].read_count` | Total reader count recorded for the novel. |
| `results[].title` | Title of the novel. |
| `results[].word_count` | Total character or word count of the novel. |
| `results[].url` | Web link to the novel page on Fanqie. |

### Notes

- Defaults target the male audience Western fantasy category (1141) on the most-read chart.
- The list caps at the top 100 novels, delivered in pages of 20 items.
- For pagination, pass the previous response's next_page_token into page_token while keeping all other query parameters unchanged.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fanqie/ranking.json`](../../../catalog/models/fanqie/ranking.json) · Store page: https://www.sandbase.ai/model/fanqie/ranking
