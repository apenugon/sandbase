# Pinterest Trending Topics API: pricing, parameters and code examples

`pinterest/trending-topics` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftrending-topics#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List current trending topics on Pinterest by geographic region, including monthly growth metrics, related keywords, and sample image links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/trending-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/trending-topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/trending-topics", {});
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
	result, err := c.Run(ctx, "pinterest/trending-topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/trending-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE.  |

## Details

This endpoint returns ranked trending topics from Pinterest along with monthly growth percentages, related search terms, and historical activity metrics. Queries can specify regional locations such as the United States, Canada, or Great Britain and Ireland. When no region is specified, the endpoint defaults to United States data.

### Use cases

- Track emerging fashion and home decor styles to plan seasonal product inventory.
- Discover related keywords to optimize search metadata for marketing campaigns.
- Analyze weekly time-series counts to measure interest cycles for DIY and craft ideas.
- Compare monthly growth percentages to identify fast-rising search themes across regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/trending-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_topics",
  "count": 10,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:22+00:00",
      "description": "Blazer outfit styling is trending with cropped and oversized cuts, soft pastels and neutral tailoring and polished looks pairing with skirts, jeans and layer...",
      "id": "526757752525225607",
      "image_urls": [
        "https://i.pinimg.com/originals/b0/64/26/b064266f79a4f1c87ff893e48f248d1f.jpg"
      ],
      "interest_ids": [
        "948967005229"
      ],
      "monthly_growth_percent": 30,
      "platform": "pinterest",
      "rank": 1,
      "related_keywords": [
        "oversized blazer outfit"
      ],
      "time_series": [
        {
          "count": 3,
          "date": "2026-10-01"
        }
      ],
      "title": "Blazer Outfit Styling"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The headline name of the trending topic. |
| `results[].rank` | The numeric ranking position of the trending topic. |
| `results[].monthly_growth_percent` | The percentage change in topic popularity over the prior month. |
| `results[].description` | A summary describing the visual aesthetic or theme of the trend. |
| `results[].related_keywords[]` | Associated search phrases connected to the topic. |
| `results[].image_urls[]` | URLs pointing to example images that represent the trend. |
| `results[].time_series[].date` | The recording date for the historical volume measurement. |
| `results[].time_series[].count` | The relative activity metric recorded on the given date. |

### Notes

- The region parameter accepts one of US, CA, or GB+IE.
- Leaving the region parameter empty defaults the results to US.
- The count field shows the total number of topic records returned in the results array.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/trending-topics.json`](../../../catalog/models/pinterest/trending-topics.json) · Store page: https://www.sandbase.ai/model/pinterest/trending-topics
