# Douyu Live Categories API: pricing, parameters and code examples

`douyu/live-categories` · data API · Douyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyu%2Flive-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List Douyu live streaming categories or search for specific categories with a keyword. Returns category codes, display names, image links, and web URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Flive-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Flive-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyu/live-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyu/live-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyu/live-categories", {});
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
	result, err := c.Run(ctx, "douyu/live-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyu/live-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Part of a category's Chinese name or code. Leave it out for all categories.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns live stream categories available on Douyu, including category IDs, codes, names, and images. You can retrieve all categories or filter by entering a keyword matching category names or codes. Results are delivered in pages of 100 items.

### Use cases

- Look up valid category codes to pass as filters in live room queries.
- Search for specific gaming or entertainment sections using Chinese keywords.
- Build directory navigation menus displaying category names and icon URLs.
- Track the total number of available streaming categories across the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyu/live-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of a category's Chinese name or code. Leave it out for all categories. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_categories",
  "count": 100,
  "next_page_token": "pt1.zAAAQzn6XZzjJC3HL7y6E9Xsa0CQQ17QoGAlKN7crGrnCGpj_wI4rReUDrgNW7ruoZijVo3-KdGXS7I-L8Wnki3YmVC1-JBOVBbpZ7CJoCejXJu412z8kTxG642xIrBlIPwdDNZWc0Sh5fLPKmeNlOhe3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "douyu",
  "results": [
    {
      "category_code": "LOL",
      "category_id": "1",
      "icon_url": "https://sta-op.douyucdn.cn/dycatr/1de1ea5215b513cf4f5b3c326f5f9657.png",
      "image_url": "https://sta-op.douyucdn.cn/dycatr/f72ebc4febe52280ef460494e3026459.png",
      "name": "英雄联盟",
      "platform": "douyu",
      "total_count": 3228,
      "url": "http://www.douyu.com/directory/game/LOL"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of categories returned in the current page. |
| `next_page_token` | Token to pass into page_token to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].category_code` | Short text identifier for the category, used as an input parameter for room listings. |
| `results[].category_id` | Unique numeric identifier for the category. |
| `results[].name` | Official Chinese display name of the category. |
| `results[].icon_url` | Direct URL to the category icon image. |
| `results[].image_url` | Direct URL to the category cover image banner. |
| `results[].url` | Web link to the category directory page on Douyu. |

### Notes

- Leave keyword empty to list all categories in standard order.
- Each call returns up to 100 category entries.
- Pass next_page_token into page_token with all other parameters unchanged to access the next page; the final page returns no next_page_token.
- The returned category_code maps directly to the category filter used by live room endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyu/live-categories.json`](../../../catalog/models/douyu/live-categories.json) · Store page: https://www.sandbase.ai/model/douyu/live-categories
