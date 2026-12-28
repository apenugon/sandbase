# Taobao Shop Detail API: pricing, parameters and code examples

`taobao/shop/detail` · data API · Taobao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/taobao.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taobao%2Fshop%2Fdetail#inspect)

**Price:** $0.021429 per call · **Modes:** sync

Get a Taobao or Tmall shop's homepage info, shop categories and default product listing by seller ID and shop ID. Use the category IDs to filter Taobao Shop Items.

## Pricing

- **$0.021429 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Fshop%2Fdetail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Fshop%2Fdetail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taobao/shop/detail", "sellerId": "1659916565", "shopId": "103710607"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taobao/shop/detail', {'sellerId': '1659916565', 'shopId': '103710607'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taobao/shop/detail", {
  "sellerId": "1659916565",
  "shopId": "103710607"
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
	result, err := c.Run(ctx, "taobao/shop/detail", sandbase.Params{
		"sellerId": "1659916565",
		"shopId": "103710607",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taobao/shop/detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shopId` | string | yes | Taobao shop ID associated with the seller.  |
| `sellerId` | string | yes | Taobao seller user ID associated with the shop.  |

## Details

Get a Taobao or Tmall shop's homepage info, shop categories and default product listing by seller ID and shop ID. Use the category IDs to filter Taobao Shop Items.

The result is returned in `outputs[0].data` in the platform's original structure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taobao/shop/detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sellerId": "1659916565", "shopId": "103710607"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sellerId` | string | Yes | Taobao seller user ID associated with the shop. |
| `shopId` | string | Yes | Taobao shop ID associated with the seller. |

### Pricing

Flat price per call. Failed calls and empty results are not charged.

---
Machine-readable: [`catalog/models/taobao/shop/detail.json`](../../../../catalog/models/taobao/shop/detail.json) · Store page: https://www.sandbase.ai/model/taobao/shop/detail
