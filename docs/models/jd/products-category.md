# JD.com Product Category Tree API: pricing, parameters and code examples

`jd/products-category` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fproducts-category#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the public three-level product category hierarchy from JD.com. Accepts an optional parameter to restrict the count of top-level categories returned.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fproducts-category#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fproducts-category#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/products-category"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/products-category', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/products-category", {});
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
	result, err := c.Run(ctx, "jd/products-category", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/products-category` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the full product category structure from JD.com, including top-level categories, second-level child categories, and third-level category labels. Requests require no parameters by default, though an optional limit can restrict the top-level results. The output provides category names, broken-down name elements, category icons, and display rankings without category IDs.

### Use cases

- Map internal product taxonomies to JD.com marketplace product classifications.
- Construct localized navigation menus for retail catalog applications.
- Monitor structural adjustments in consumer retail departments over time.
- Group competitor product research by standardized departmental segments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/products-category" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "products_category",
  "count": 20,
  "platform": "jd",
  "results": [
    {
      "children": [
        {
          "name": "冰箱",
          "sub_names": [
            "自动制冰"
          ]
        }
      ],
      "collected_at": "2026-12-27T14:53:19+00:00",
      "name": "冰洗 / 空调 / 电视 / 厨卫大电",
      "names": [
        "冰洗"
      ],
      "platform": "jd",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of top-level category records returned in the response. |
| `results[].rank` | Display order ranking of the top-level category. |
| `results[].name` | Full composite display title of the top-level category. |
| `results[].names[]` | Individual label segment within the top-level category title. |
| `results[].icon_url` | Web address of the visual icon representing the category. |
| `results[].children[].name` | Label of the second-level category. |
| `results[].children[].sub_names[]` | Third-level category label grouped under the second-level category. |
| `results[].collected_at` | Timestamp indicating when the category record was captured in UTC. |

### Notes

- Pagination is not supported; omitting the limit returns the complete list of top-level categories.
- The limit parameter must be an integer greater than or equal to 1 and only truncates the returned array.
- The data includes text category names only and does not provide numerical or alphanumeric category IDs.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/products-category.json`](../../../catalog/models/jd/products-category.json) · Store page: https://www.sandbase.ai/model/jd/products-category
