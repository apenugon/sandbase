# Shopee Official Shop Directory API: pricing, parameters and code examples

`shopee/official-shops` · data API · Shopee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopee%2Fofficial-shops#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List official brand shops for a specific Shopee regional market using country codes. Returns 100 shops per page with brand names, store IDs, and profile URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fofficial-shops#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fofficial-shops#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/official-shops"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopee/official-shops', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopee/official-shops", {});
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
	result, err := c.Run(ctx, "shopee/official-shops", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopee/official-shops` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Shopee store: tw, vn, sg (default), my, ph, th, id, br or mx, upper or lower case.  |
| `page_token` | string |  | Page token. Each page has 100 shops and is one call. Leave it out for the first page, then pass back next_page_token as received, with the same country; the last page has no next_page_token.  |

## Details

This endpoint returns official brand stores active on Shopee for a selected regional market. It accepts an optional country code and pagination token, returning up to 100 shops per call. Each record provides shop identifiers, associated brand names, usernames, and direct URLs.

### Use cases

- Discover verified brand stores operating within a specific regional Shopee market.
- Collect shop identifiers to retrieve store follower and rating metrics from shop detail endpoints.
- Audit official brand presence across Southeast Asian and Latin American e-commerce markets.
- Match external product catalogs to verified Shopee storefront URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopee/official-shops" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Shopee store: tw, vn, sg (default), my, ph, th, id, br or mx, upper or lower case. |
| `page_token` | string | No | Page token. Each page has 100 shops and is one call. Leave it out for the first page, then pass back next_page_token as received, with the same country; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "official_shops",
  "count": 100,
  "next_page_token": "pt1.2y8QjyHYvOlS3IapgCDMr59wZ5vNFTQQoi9FQl9JpQ8pp_KEU6uY1Jixm3AMCfc7e_imeWyMM1arNE0M_msuBInB6rwCmDm8FfG142Pn5NubM3vlvZkqPfyADiFITbhVHqvJ3SZ7-xmGNHnAKCfx0P0-l...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "shopee",
  "results": [
    {
      "brand_names": [
        "Abbott"
      ],
      "collected_at": "2026-12-27T14:55:03+00:00",
      "country": "sg",
      "platform": "shopee",
      "shop_id": 142401765,
      "total_count": 1427,
      "url": "https://shopee.sg/shop/142401765",
      "username": "abbott_official"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of shop entries returned in the current response page. |
| `next_page_token` | Token to pass in subsequent requests to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of shops remain to fetch. |
| `results[].shop_id` | Unique numeric identifier for the Shopee shop. |
| `results[].username` | Shopee username associated with the shop. |
| `results[].brand_names[]` | Names of brands carried or represented by the shop. |
| `results[].url` | Direct URL to the shop profile on Shopee. |
| `results[].country` | Two-letter country code of the Shopee marketplace. |

### Notes

- Supported country values include tw, vn, sg, my, ph, th, id, br, and mx, defaulting to sg when omitted.
- Results return 100 shops per call ordered by brand initial; pass next_page_token into page_token to fetch subsequent pages.
- A shop carrying multiple brands appears as a single result row containing all associated names in brand_names.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopee/official-shops.json`](../../../catalog/models/shopee/official-shops.json) · Store page: https://www.sandbase.ai/model/shopee/official-shops
