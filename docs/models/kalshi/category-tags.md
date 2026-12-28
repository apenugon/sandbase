# Kalshi Tags by Category API: pricing, parameters and code examples

`kalshi/category-tags` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fcategory-tags#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List all Kalshi market tags organized by category without requiring any request parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcategory-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcategory-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/category-tags"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/category-tags', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/category-tags", {});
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
	result, err := c.Run(ctx, "kalshi/category-tags", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/category-tags` with the body above minus `model`.

## Details

This endpoint returns the complete taxonomy of Kalshi market tags grouped under their parent categories, such as Politics, Sports, and Crypto. It requires no inputs or request parameters. Clients can use this data to inspect available topic filters across the platform.

### Use cases

- Populate category navigation menus and filter dropdowns in market dashboards.
- Verify supported tag names before querying specific market segments.
- Map topic taxonomies across prediction platforms for comparative analysis.
- Track newly introduced tags and category expansions over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/category-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_tags",
  "platform": "kalshi",
  "results": {
    "collected_at": "2026-12-27T18:14:44+00:00",
    "platform": "kalshi",
    "tags_by_category": {
      "Business": [],
      "Climate and Weather": [
        "Snow and rain"
      ],
      "Commodities": [
        "Oil & Gas"
      ],
      "Companies": [
        "Earnings & KPIs"
      ],
      "Crypto": [
        "BTC"
      ],
      "Economics": [
        "Inflation & Prices"
      ],
      "Elections": [
        "International elections"
      ],
      "Entertainment": [
        "Music"
      ],
      "Financials": [
        "Company metrics"
      ],
      "Health": [
        "Other diseases"
      ],
      "Mentions": [
        "Earnings"
      ],
      "Politics": [
        "Trump"
      ],
      "Science and Technology": [
        "AI"
      ],
      "Social": [],
      "Sports": [
        "Basketball"
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name executed for the request. |
| `platform` | The target platform name. |
| `results` | The primary data payload containing tag details. |
| `results.collected_at` | The UTC timestamp indicating when the tag list was recorded. |
| `results.platform` | The platform identifier associated with the result set. |
| `results.tags_by_category` | An object containing category names mapped to lists of corresponding tag strings. |
| `results.tags_by_category.Crypto[]` | Specific tags associated with cryptocurrency prediction markets. |
| `results.tags_by_category.Politics[]` | Specific tags associated with political and policy prediction markets. |

### Notes

- No query parameters or request body values are accepted.
- Certain categories may return an empty list if no active tags are presently assigned.
- Tag names are returned as plain text strings.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/category-tags.json`](../../../catalog/models/kalshi/category-tags.json) · Store page: https://www.sandbase.ai/model/kalshi/category-tags
