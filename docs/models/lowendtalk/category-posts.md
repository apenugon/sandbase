# LowEndTalk Category Discussions API: pricing, parameters and code examples

`lowendtalk/category-posts` · data API · LowEndTalk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lowendtalk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fcategory-posts#inspect)

**Price:** $0.001188–$0.00594 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List recent discussions from a specific LowEndTalk category slug. Returns opening post contents, author usernames, timestamps, and discussion URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001188 |
| limit=20 | 0.001188 |
| limit=100 | 0.00594 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fcategory-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fcategory-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowendtalk/category-posts", "category": "offers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lowendtalk/category-posts', {'category': 'offers'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lowendtalk/category-posts", {
  "category": "offers"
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
	result, err := c.Run(ctx, "lowendtalk/category-posts", sandbase.Params{
		"category": "offers",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lowendtalk/category-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `category` | string | yes | The slug of a LowEndTalk category, the last part of its link, such as offers, general, reviews or help. Case does not matter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves recent discussion threads from a selected LowEndTalk category slug such as offers or general. Each record includes the full opening post text, HTML formatting, author details, and posting timestamps. It accepts a category slug, a limit up to 100 items, and a pagination token for following pages.

### Use cases

- Track new hosting deals and provider promotions listed in the offers section.
- Archive community discussions and questions from technical support categories.
- Monitor provider announcements and community feedback across web hosting topics.
- Feed recent forum threads into an internal dashboard or news reader.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lowendtalk/category-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "offers"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | The slug of a LowEndTalk category, the last part of its link, such as offers, general, reviews or help. Case does not matter. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_posts",
  "count": 20,
  "next_page_token": "pt1.OeD1WhXWYzfEDgpf6Hfot6mlvLQKtJOBQgkh0IY_2xTadQru-JJd2RqDg9m5hG2sn84DDa6szGpDmeihuTDWE5Nso82mOgpU6WOTpLYCYVFBVzVJ_xl6F4d0MvvkvO1WIOetj9bvXe20gKor6iyoEJXxV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lowendtalk",
  "results": [
    {
      "author_username": "Ian_Dot_Tech",
      "category": "Offers",
      "collected_at": "2026-12-27T08:40:58+00:00",
      "id": "225540",
      "platform": "lowendtalk",
      "posted_at": "2026-12-25T17:16:35+00:00",
      "rank": 1,
      "text": "🎄 Merry Christmas, LET! From all of us here at PureVoltage, we want to wish everyone a very Merry Christmas! We've had an incredible year, and the support we...",
      "text_html": "<p>🎄 Merry Christmas, LET! From all of us here at PureVoltage, we want to wish everyone a very Merry Christmas! We&#039;ve had an incredible year, and the su...",
      "title": "Santa Got You Socks Again? PureVoltage Has You Covered! Win an Apple Watch SE 3!",
      "url": "https://lowendtalk.com/discussion/225540/santa-got-you-socks-again-purevoltage-has-you-covered-win-an-apple-watch-se-3"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | A pagination token to pass into the subsequent request to retrieve the next page of results. |
| `pagination.has_more` | A boolean indicating whether additional discussion threads remain available. |
| `results[].id` | The unique numerical identifier for the discussion thread. |
| `results[].title` | The headline title of the discussion thread. |
| `results[].author_username` | The forum username of the member who started the thread. |
| `results[].category` | The forum category name associated with the discussion. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the discussion was posted. |
| `results[].text` | The plain text body content of the opening post. |
| `results[].url` | The direct web link to the discussion thread on LowEndTalk. |

### Notes

- Provide category slugs such as offers, general, reviews, or help without case sensitivity.
- To retrieve subsequent results, pass the next_page_token as the page_token parameter while keeping other parameters unchanged.
- The limit parameter accepts integer values from 1 to 100, defaulting to 20 discussions per page.
- Page tokens remain valid for 24 hours, and the final page omits the next_page_token field.

### Pricing

$0.001188 per block of 20 rows: the default 20 rows cost $0.001188, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lowendtalk/category-posts.json`](../../../catalog/models/lowendtalk/category-posts.json) · Store page: https://www.sandbase.ai/model/lowendtalk/category-posts
