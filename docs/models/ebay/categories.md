# eBay Category Tree API: pricing, parameters and code examples

`ebay/categories` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fcategories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List eBay marketplace categories filtered by regional site, tree level, parent category, or keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/categories", {});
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
	result, err := c.Run(ctx, "ebay/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | eBay site; the tree exists for ebay.com (default), ebay.co.uk, ebay.de and ebay.com.au.  |
| `level` | integer |  | Keep one level of the tree: 1, 2 or 3.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Keep categories whose name contains these words. Optional.  |
| `parent_id` | string |  | Keep the direct children of this category: an id from categories.  |

## Details

Retrieve the category hierarchy across supported regional eBay marketplaces such as ebay.com and ebay.de. Filter the tree by depth level, parent category identifier, or name keywords to isolate specific taxonomy branches. An optional limit parameter caps the total number of category records returned.

### Use cases

- Map internal inventory classifications to official eBay category identifiers.
- Inspect direct child categories under a specified parent category identifier.
- Search for category branches that match specific product keywords.
- Extract top-level marketplace departments by filtering for level 1 categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Keep categories whose name contains these words. Optional. |
| `level` | integer | No | Keep one level of the tree: 1, 2 or 3. |
| `parent_id` | string | No | Keep the direct children of this category: an id from categories. |
| `site` | string | No | eBay site; the tree exists for ebay.com (default), ebay.co.uk, ebay.de and ebay.com.au. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- Supported site values include ebay.com, ebay.co.uk, ebay.de, and ebay.com.au.
- The level parameter accepts integers 1, 2, or 3 to filter hierarchy depth.
- The limit parameter restricts the count of returned results but does not provide offset pagination.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/categories.json`](../../../catalog/models/ebay/categories.json) · Store page: https://www.sandbase.ai/model/ebay/categories
