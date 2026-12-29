# DataForSEO Google Categories for Keywords API: pricing, parameters and code examples

`dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fcategories_for_keywords%2Flive#inspect)

**Price:** variable (reference: $0.01224) · **Modes:** sync

Map up to 100 keywords to Google product and service category codes to group and analyze keyword lists by topic.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.01224**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fcategories_for_keywords%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fcategories_for_keywords%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live", "keywords": ["running shoes", "laptop"], "language_code": "en"}'
```

**Python** ([sdk/python](../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live', {'keywords': ['running shoes', 'laptop'], 'language_code': 'en'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live", {
  "keywords": [
    "running shoes",
    "laptop"
  ],
  "language_code": "en"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live", sandbase.Params{
		"keywords": []any{"running shoes", "laptop"},
		"language_code": "en",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keywords` | array |  |   |
| `language_code` | string |  |   |

## Details

This API maps keywords to Google product and service category codes. Send a `keywords` array (up to 100 items) and a `language_code`. It returns one entry per keyword with a list of numeric category codes.

### Use cases

- Group a large keyword list into topic buckets by sharing category codes.
- Check which product categories a keyword such as `laptop` belongs to before building a product ad campaign.
- Find keywords in a list that fall outside the category you target.
- Prepare input for category-based keyword research by collecting the codes that appear most often.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["running shoes", "laptop"], "language_code": "en"}'
```

The result is returned in `outputs[0]`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keywords` | array | No |  |
| `language_code` | string | No |  |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "status_code": 20000,
  "status_message": "Ok.",
  "tasks": [
    {
      "data": {
        "api": "dataforseo_labs",
        "function": "categories_for_keywords",
        "keywords": [
          "running shoes"
        ],
        "language_code": "en",
        "se_type": "google"
      },
      "id": "11030828-2190-0587-0000-2e8d646e9918",
      "path": [
        "v3"
      ],
      "result": [
        {
          "items": [
            {
              "categories": [
                13616
              ],
              "keyword": "running shoes"
            }
          ],
          "items_count": 2,
          "language_code": "en"
        }
      ],
      "result_count": 1,
      "status_code": 20000,
      "status_message": "Ok.",
      "time": "0.0817 sec."
    }
  ],
  "tasks_count": 1,
  "tasks_error": 0,
  "time": "0.0882 sec.",
  "version": "0.1.20261022"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `tasks[].result[].items[].keyword` | The keyword from your request that this row describes. |
| `tasks[].result[].items[].categories` | List of numeric Google category codes assigned to the keyword. For example, `running shoes` returns `13616`, `13605` and `10014`. |
| `tasks[].result[].items_count` | Number of keyword rows in the result. |
| `tasks[].result[].language_code` | Language code the categories were matched for. |
| `tasks[].data.keywords` | Echo of the keywords you sent in the request. |
| `tasks[].id` | Unique ID of the task. |
| `status_code / tasks[].status_code` | Status code for the whole response and for each task. `20000` means the call succeeded. |
| `tasks_count / tasks_error` | Number of tasks in the response and how many of them returned an error. |

### Notes

- Pass `keywords` as a JSON array of strings. The array accepts at most 100 items.
- The response gives category codes only, with no category names. Match the codes yourself against a Google category list.
- Read results from `tasks[0].result[0].items`. Each task holds one `result` object.

### Pricing

Billed at the actual cost of each call, about $0.01224 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live.json`](../../../../../../../catalog/models/dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/dataforseo_labs/google/categories_for_keywords/live
