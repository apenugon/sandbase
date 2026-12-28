# Amazon Competing Products API: pricing, parameters and code examples

`amazon/product-competitors` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct-competitors#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Look up competing product ASINs and keyword-overlap metrics for a given Amazon US item.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fproduct-competitors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fproduct-competitors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/product-competitors", "asin": "B0C2JXSHSK"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/product-competitors', {'asin': 'B0C2JXSHSK'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/product-competitors", {
  "asin": "B0C2JXSHSK"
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
	result, err := c.Run(ctx, "amazon/product-competitors", sandbase.Params{
		"asin": "B0C2JXSHSK",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/product-competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asin` | string | yes | One Amazon ASIN for ranked_keywords or product_competitors: 10 uppercase letters or digits, such as B0C2JXSHSK. Lists and comma-separated ASINs are rejected. Only the US marketplace (amazon.com) is covered, so an ASIN…  |
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |

## Details

This endpoint returns competitor ASINs and keyword-overlap metrics for items listed on the Amazon US store. Each query requires a single 10-character ASIN and accepts an optional row limit. Returned records focus strictly on keyword overlap and do not include titles, prices, or other catalog metadata.

### Use cases

- Identify direct product rivals that share organic search term rankings on Amazon US.
- Evaluate keyword overlap density between your inventory and competing listings.
- Discover rival ASINs to target in sponsored search advertising campaigns.
- Benchmark search keyword visibility against closely competing products.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/product-competitors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B0C2JXSHSK"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | Yes | One Amazon ASIN for ranked_keywords or product_competitors: 10 uppercase letters or digits, such as B0C2JXSHSK. Lists and comma-separated ASINs are rejected. Only the US marketplace (amazon.com) is covered, so an ASIN from another store returns no data. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Input requires a single 10-character alphanumeric ASIN; comma-separated values and lists are rejected.
- Only products from the Amazon US marketplace (amazon.com) return data.
- The limit parameter accepts integers between 1 and 100, and any value exceeding 100 is capped at the maximum.
- Responses contain competitor ASINs and keyword-overlap counts without product titles or prices.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/product-competitors.json`](../../../catalog/models/amazon/product-competitors.json) · Store page: https://www.sandbase.ai/model/amazon/product-competitors
