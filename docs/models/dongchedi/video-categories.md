# Dongchedi Video Categories API: pricing, parameters and code examples

`dongchedi/video-categories` · data API · Dongchedi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dongchedi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dongchedi%2Fvideo-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the standard video categories on Dongchedi along with their default display ranks.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fvideo-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fvideo-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dongchedi/video-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dongchedi/video-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dongchedi/video-categories", {});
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
	result, err := c.Run(ctx, "dongchedi/video-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dongchedi/video-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the list of video categories available across the Dongchedi platform. It requires no mandatory parameters, though an optional limit can restrict the number of results. The returned category labels can be used to filter video queries.

### Use cases

- Populate category navigation menus for automotive video dashboards.
- Retrieve valid category labels for downstream video search requests.
- Map external automotive taxonomy tags to Dongchedi video classifications.
- Track changes in category order and naming on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dongchedi/video-categories" \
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
  "action": "video_categories",
  "count": 18,
  "platform": "dongchedi",
  "results": [
    {
      "category": "全部",
      "collected_at": "2026-12-27T16:39:15+08:00",
      "platform": "dongchedi",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed API operation. |
| `count` | Total number of category entries included in the response. |
| `platform` | Platform identifier for the query. |
| `results[]` | Array of category records. |
| `results[].category` | Name of the video category. |
| `results[].collected_at` | ISO 8601 timestamp recording when the category data was retrieved. |
| `results[].platform` | Platform associated with the individual result item. |
| `results[].rank` | Sort order and display priority index of the category. |

### Notes

- Omit the limit parameter to receive all categories.
- The limit parameter accepts an integer of 1 or greater to restrict the number of returned records.
- Category values can be passed into related video discovery endpoints to filter videos by genre.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dongchedi/video-categories.json`](../../../catalog/models/dongchedi/video-categories.json) · Store page: https://www.sandbase.ai/model/dongchedi/video-categories
