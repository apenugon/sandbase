# Fanqie Novel Ranking Categories API: pricing, parameters and code examples

`fanqie/categories` · data API · Fanqie Novel · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fanqie-novel.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fanqie%2Fcategories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List ranking categories on Fanqie Novel along with their category identifiers and target reader demographics. Accepts an optional limit parameter to cap the number of returned items.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fanqie/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fanqie/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fanqie/categories", {});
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
	result, err := c.Run(ctx, "fanqie/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fanqie/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns all ranking categories available on Fanqie Novel, split by audience segments such as male and female readers. It supplies the category identifiers and names needed to query specific novel charts. Requests require no mandatory parameters, but accept an optional limit to restrict output size.

### Use cases

- Retrieve category identifiers required to query specific Fanqie Novel charts.
- Map available novel genres across male and female reader segments.
- Monitor active ranking classifications across the Fanqie Novel platform.
- Populate genre filter menus in book tracking dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fanqie/categories" \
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
  "action": "categories",
  "count": 74,
  "platform": "fanqie",
  "results": [
    {
      "category_id": "1141",
      "collected_at": "2026-12-27T16:39:34+08:00",
      "gender": "male",
      "list_type": "reading",
      "name": "西方奇幻",
      "platform": "fanqie",
      "rank": 1,
      "url": "https://fanqienovel.com/rank/1_2_1141"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category records returned in the response. |
| `results[].category_id` | The unique identifier for the ranking category. |
| `results[].name` | The display name of the category in Chinese. |
| `results[].gender` | The target reader demographic for the ranking chart, such as male or female. |
| `results[].list_type` | The ranking metric or list classification, such as reading. |
| `results[].rank` | The display order index of the category. |
| `results[].url` | The web address for the category ranking page on Fanqie Novel. |
| `results[].collected_at` | The timestamp showing when the category data was retrieved. |

### Notes

- Omit the limit parameter to retrieve every category available from the platform.
- Setting limit trims the results array to the specified positive integer without fetching additional entries.
- The returned category_id values serve as inputs for category-specific ranking endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fanqie/categories.json`](../../../catalog/models/fanqie/categories.json) · Store page: https://www.sandbase.ai/model/fanqie/categories
