# Product Hunt Trending Products API: pricing, parameters and code examples

`product-hunt/trending` · data API · Product Hunt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-hunt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-hunt%2Ftrending#inspect)

**Price:** $0.002084–$0.004168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List trending products from Product Hunt over a selectable lookback window up to 30 days. Results include product names, taglines, URLs, and submission timestamps.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=40 | 0.004168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(40.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-hunt/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-hunt/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-hunt/trending", {});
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
	result, err := c.Run(ctx, "product-hunt/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-hunt/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | Specifies the lookback window in days for the trending action. Defaults to 1 (today) and accepts values from 1 to 30. It should not be treated as a complete historical archive export.  |
| `limit` | integer |  | Rows to return, 1 to 40 (default 20). Billed per block of 20 rows. default `20`; range 1–40 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns trending products on Product Hunt across a specified number of days. It accepts parameters for lookback duration, page size, and pagination tokens. Returned data includes product names, taglines, posting dates, and direct links.

### Use cases

- Tracking newly launched software tools and apps gaining traction.
- Monitoring tech releases within selectable daily lookback windows.
- Gathering competitive intelligence on popular startup offerings.
- Feeding product discovery aggregators with trending submissions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-hunt/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `days` | integer | No | Specifies the lookback window in days for the trending action. Defaults to 1 (today) and accepts values from 1 to 30. It should not be treated as a complete historical archive export. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 40 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.zuRw0e3A3O_J9Fuh4QxiA38neTGy0hiEXHf1KJD4-8tvKqXsXK-Yh4jrgr7rqLiMOmVOEYANPCA6ISPqL77VH0B23altYK9ATy6Tmuc20Zg6iBlDbojPYFwcY9AH1WbYetmdt0dS9Pd2dAT1X8mizj1rd...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "producthunt",
  "results": [
    {
      "name": "whatthefuck.in",
      "platform": "producthunt",
      "posted_at": "2026-12-26T08:46:28-08:00",
      "tagline": "Everyday things, cut in half. A new chart every day.",
      "url": "https://www.producthunt.com/products/whatthefuck-in"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of query executed by the endpoint. |
| `count` | The number of product items returned in the current page. |
| `next_page_token` | Token used to fetch the subsequent page of results. |
| `pagination.has_more` | Boolean indicator showing if additional result pages exist. |
| `pagination.page` | The sequential number of the current page. |
| `results[].name` | The name of the trending product. |
| `results[].posted_at` | The ISO timestamp when the product was posted. |
| `results[].tagline` | A brief summary describing what the product does. |
| `results[].url` | The direct Product Hunt web URL for the product. |

### Notes

- The days parameter accepts integer values from 1 to 30, with a default of 1.
- The limit parameter accepts values from 1 to 40 items per response, defaulting to 20.
- Pagination tokens remain valid for 24 hours, and the final page contains no next_page_token.
- Certain fields such as descriptions, vote counts, comment counts, and maker details may be omitted from product objects.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 40 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-hunt/trending.json`](../../../catalog/models/product-hunt/trending.json) · Store page: https://www.sandbase.ai/model/product-hunt/trending
