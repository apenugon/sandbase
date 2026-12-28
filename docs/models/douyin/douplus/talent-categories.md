# Douyin DOU+ Talent Categories API: pricing, parameters and code examples

`douyin/douplus/talent-categories` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fdouplus%2Ftalent-categories#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns the Douyin DOU+ talent category directory. Use this endpoint to retrieve category hierarchies for talent discovery and promotional workflows.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fdouplus%2Ftalent-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fdouplus%2Ftalent-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/douplus/talent-categories"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/douplus/talent-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/douplus/talent-categories", {});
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
	result, err := c.Run(ctx, "douyin/douplus/talent-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/douplus/talent-categories` with the body above minus `model`.

## Details

Returns the list of talent categories used by Douyin DOU+. The request takes no parameters, so you send an empty JSON object.

### Use cases

- Fill a category dropdown in a tool that searches for Douyin creators to promote.
- Fetch the valid category names before you filter talents by category.
- Keep a local copy of the DOU+ category names to check user input.
- Show the category list in a creator discovery dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/douplus/talent-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "categoryList": [
      {
        "name": "剧情"
      }
    ]
  },
  "msg": ""
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | Status code of the response. The sample shows `0`. |
| `msg` | Message text. It is an empty string in the sample. |
| `data.categoryList[]` | List of talent categories. Each item is one category. |
| `data.categoryList[].name` | Category name in Chinese, for example `剧情`, `音乐` or `二次元`. |

### Notes

- The response has a flat list of names. It has no IDs and no nested sub-categories.
- Pass a `name` value to [Douyin DOU+ Talents by Category](/apis/douyin/douplus/talents-by-category) to list talents in that category.
- Use [Douyin DOU+ User Search](/apis/douyin/douplus/search-user) when you want to find a specific user instead of browsing by category.

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Douyin DOU+ Promotable Items](/apis/douyin/douplus/promotable-item-list): Returns the promotable video item list for a Douyin account on the DOU+ promotion page.
- [Douyin DOU+ User Search](/apis/douyin/douplus/search-user): Searches for Douyin users in the DOU+ delivery context using a Douyin ID or nickname.
- [Douyin DOU+ Talents by Category](/apis/douyin/douplus/talents-by-category): Returns a list of DOU+ talents filtered by category name or keyword.

---
Machine-readable: [`catalog/models/douyin/douplus/talent-categories.json`](../../../../catalog/models/douyin/douplus/talent-categories.json) · Store page: https://www.sandbase.ai/model/douyin/douplus/talent-categories
