# AliExpress Product Search API: pricing, parameters and code examples

`aliexpress/search/products` · data API · AliExpress · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/aliexpress.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=aliexpress%2Fsearch%2Fproducts#inspect)

**Price:** $0.014286 per call · **Modes:** sync

Search AliExpress products by keyword with sort, category, brand, price, locale, region and currency filters.

## Pricing

- **$0.014286 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fsearch%2Fproducts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fsearch%2Fproducts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aliexpress/search/products", "q": "phone case"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('aliexpress/search/products', {'q': 'phone case'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("aliexpress/search/products", {
  "q": "phone case"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "aliexpress/search/products", sandbase.Params{
		"q": "phone case",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/aliexpress/search/products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Product search query.  |
| `loc` | string |  | Location filter for product search results.  |
| `attr` | string |  | Product attribute filter for search results.  |
| `page` | string |  | One-based page number for pagination.  |
| `sort` | string |  | Sort order for product search results. one of: `default`, `salesDesc`, `priceAsc`, `priceDesc`; default `"default"` |
| `catId` | string |  | Category ID used to filter product search results.  |
| `locale` | string |  | Locale used for the AliExpress response.  |
| `region` | string |  | AliExpress marketplace region.  |
| `brandId` | string |  | Brand ID used to filter product search results.  |
| `currency` | string |  | Currency code used for product prices.  |
| `endPrice` | number |  | Maximum product price filter, inclusive.  |
| `switches` | string |  | Search switches used to select optional result features.  |
| `startPrice` | number |  | Minimum product price filter, inclusive.  |

## Details

Search AliExpress products by keyword with sort, category, brand, price, locale, region and currency filters.

The response is the platform's original data structure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/aliexpress/search/products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "phone case"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Product search query. |
| `page` | string | No | One-based page number for pagination. |
| `sort` | string | No | Sort order for product search results. |
| `catId` | string | No | Category ID used to filter product search results. |
| `brandId` | string | No | Brand ID used to filter product search results. |
| `loc` | string | No | Location filter for product search results. |
| `switches` | string | No | Search switches used to select optional result features. |
| `attr` | string | No | Product attribute filter for search results. |
| `startPrice` | number | No | Minimum product price filter, inclusive. |
| `endPrice` | number | No | Maximum product price filter, inclusive. |
| `locale` | string | No | Locale used for the AliExpress response. |
| `region` | string | No | AliExpress marketplace region. |
| `currency` | string | No | Currency code used for product prices. |

### Pricing

Flat price per call. Failed calls and empty results are not charged.

---
Machine-readable: [`catalog/models/aliexpress/search/products.json`](../../../../catalog/models/aliexpress/search/products.json) · Store page: https://www.sandbase.ai/model/aliexpress/search/products
