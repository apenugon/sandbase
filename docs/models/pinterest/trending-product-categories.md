# Pinterest Trending Product Categories API: pricing, parameters and code examples

`pinterest/trending-product-categories` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftrending-product-categories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List trending product categories on Pinterest with growth metrics filtered by geographic region, age, and gender.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-product-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-product-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/trending-product-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/trending-product-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/trending-product-categories", {});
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
	result, err := c.Run(ctx, "pinterest/trending-product-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/trending-product-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `age` | string |  | Age groups, comma-separated: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64, 65+. Leave it out for all ages.  |
| `gender` | string |  | Genders, comma-separated: female, male, unspecified. Leave it out for all genders.  |
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE.  |

## Details

This endpoint returns trending product categories on Pinterest, including their rankings, growth percentages, and related search terms. Queries can be filtered by target region, age ranges, and gender segments. Omitting all parameters returns global trends across all demographics for the United States.

### Use cases

- Track rising e-commerce categories among specific demographic groups.
- Identify high-growth product segments to guide inventory sourcing decisions.
- Discover search keywords associated with popular product categories.
- Compare category engagement and click growth between the US, Canada, and the UK.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/trending-product-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `age` | string | No | Age groups, comma-separated: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64, 65+. Leave it out for all ages. |
| `gender` | string | No | Genders, comma-separated: female, male, unspecified. Leave it out for all genders. |
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_product_categories",
  "count": 55,
  "platform": "pinterest",
  "results": [
    {
      "category_id": "1403",
      "category_name": "Saws",
      "click_growth_percent": 186,
      "collected_at": "2026-12-27T18:15:27+00:00",
      "date": "2026-12-24",
      "engagement_growth_percent": 142,
      "parent_category_ids": [
        "1254"
      ],
      "parent_category_names": [
        "Home improvement tools & supplies"
      ],
      "platform": "pinterest",
      "rank": 1,
      "related_keywords": [
        "scroll saw patterns"
      ],
      "save_growth_percent": -11
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category entries returned. |
| `results[].category_id` | The unique identifier for the category. |
| `results[].category_name` | The label of the trending product category. |
| `results[].rank` | The current ranking position of the category based on trend momentum. |
| `results[].click_growth_percent` | The percentage change in user clicks for the category. |
| `results[].engagement_growth_percent` | The percentage change in overall user interactions for the category. |
| `results[].save_growth_percent` | The percentage change in pin saves for the category. |
| `results[].parent_category_names[]` | The names of the broader parent categories containing this category. |
| `results[].related_keywords[]` | Search queries frequently associated with the category. |

### Notes

- The region parameter accepts US, CA, or GB+IE, defaulting to US if left empty.
- Multiple age ranges and gender options can be supplied as comma-separated values.
- Leaving age or gender parameters omitted returns data aggregated across all demographic groups.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/trending-product-categories.json`](../../../catalog/models/pinterest/trending-product-categories.json) · Store page: https://www.sandbase.ai/model/pinterest/trending-product-categories
