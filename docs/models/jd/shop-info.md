# JD.com Shop Details API: pricing, parameters and code examples

`jd/shop-info` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fshop-info#inspect)

**Price:** $0.003666 per run in this example (actual price may vary) · **Modes:** sync

Retrieve store metadata, follower metrics, and operational status for a JD.com merchant using a shop ID or storefront URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/shop-info", "shop_id": "16374386"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/shop-info', {'shop_id': '16374386'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/shop-info", {
  "shop_id": "16374386"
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
	result, err := c.Run(ctx, "jd/shop-info", sandbase.Params{
		"shop_id": "16374386",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | string | yes | The JD.com shop: the digit string (the shop_id in product_detail or shop rows) or https://mall.jd.com/index-<digits>.html without a query or fragment; not a product ID. A shop that does not exist returns an empty result.  |

## Details

This endpoint retrieves profile information for a designated JD.com merchant. It returns data such as storefront name, follower volume, operational status, and branding image links. Input requires either a numeric shop identifier or a standard JD mall URL.

### Use cases

- Verify whether a merchant operates as an official JD self-operated outlet or a third-party seller.
- Track store follower volume over time to evaluate merchant popularity.
- Map merchant identifiers and storefront names to internal vendor records.
- Detect closed or inactive storefronts across an e-commerce monitoring list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "16374386"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | The JD.com shop: the digit string (the shop_id in product_detail or shop rows) or https://mall.jd.com/index-<digits>.html without a query or fragment; not a product ID. A shop that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "jd",
  "results": {
    "banner_url": "https://img14.360buyimg.com/cms/jfs/t1/116711/9/5903/7673/5eb69897Ef97a88f6/ad177abb4324982f.jpg",
    "follower_count": 1937162,
    "is_closed": false,
    "is_jd_self": false,
    "logo_url": "https://img30.360buyimg.com/popshop/jfs/t1/219212/25/48864/28554/673c5da4F726e626e/6c1f0a293b79c085.png",
    "platform": "jd",
    "seller_id": "18073428",
    "shop_id": "16374386",
    "shop_name": "华为官方旗舰店",
    "shop_url": "https://mall.jd.com/index-16374386.html"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_id` | Unique numeric identifier for the storefront. |
| `results.shop_name` | Public name of the merchant store. |
| `results.seller_id` | Unique identifier for the underlying seller account. |
| `results.shop_url` | Direct URL pointing to the merchant storefront on JD.com. |
| `results.follower_count` | Total count of registered users following the store. |
| `results.is_jd_self` | Boolean indicator showing if the store is directly operated by JD.com. |
| `results.is_closed` | Boolean indicator showing whether the store is currently closed. |
| `results.logo_url` | Web link to the image file used for the storefront logo. |
| `results.banner_url` | Web link to the image file used for the storefront banner. |

### Notes

- Accepts either a digit string or a full URL matching the pattern https://mall.jd.com/index-<digits>.html.
- Do not include URL queries, URL fragments, or product identifiers in the shop_id parameter.
- Querying a shop that does not exist yields an empty result.

### Pricing

$0.003666 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/shop-info.json`](../../../catalog/models/jd/shop-info.json) · Store page: https://www.sandbase.ai/model/jd/shop-info
