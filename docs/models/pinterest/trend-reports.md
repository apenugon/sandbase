# Pinterest Trend Reports API: pricing, parameters and code examples

`pinterest/trend-reports` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftrend-reports#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve curated Pinterest trend reports containing trending topics, descriptions, related search terms, and sample pin identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrend-reports#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrend-reports#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/trend-reports"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/trend-reports', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/trend-reports", {});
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
	result, err := c.Run(ctx, "pinterest/trend-reports", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/trend-reports` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE.  |

## Details

This endpoint returns trending editorial reports and visual themes from Pinterest for a specified territory. It accepts an optional region parameter to tailor localized trend rankings and keywords.

### Use cases

- Identify emerging design, fashion, and lifestyle themes across specific regions.
- Extract popular search terms linked to curated visual topics.
- Gather sample pin identifiers for content curation and market research.
- Track changes in regional search trends over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/trend-reports" \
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
  "action": "trend_reports",
  "count": 4,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:21+00:00",
      "description": "Less scroll, more soul. Make this the year of scrapbooks, vinyl records, and creative hobbies that are full of charm. Embrace the beauty of hard copy by writ...",
      "id": "7a419966-cb64-430a-889a-4a71c995321d",
      "image_urls": [
        "https://i.pinimg.com/originals/40/0f/0a/400f0a61a01d7b2316129289181b8ff0.jpg"
      ],
      "keywords": [
        "journal ideas"
      ],
      "keywords_by_region": {
        "CA": [
          "analog bag"
        ],
        "GB+IE": [
          "fiction books worth reading"
        ],
        "US": [
          "journal ideas"
        ]
      },
      "pin_ids": [
        "871516965424249794"
      ],
      "platform": "pinterest",
      "rank": 1,
      "title": "Your Analog Year Vision Board"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trend reports returned in the response. |
| `results[].id` | The unique identifier of the trend report. |
| `results[].title` | The headline of the trend report. |
| `results[].description` | A summary detailing the theme and visual focus of the trend. |
| `results[].rank` | The position of the report within the trend list. |
| `results[].keywords[]` | Search terms linked to the overall trend. |
| `results[].keywords_by_region` | Lists of related search queries broken down by country code. |
| `results[].image_urls[]` | Direct links to representative preview images for the report. |
| `results[].pin_ids[]` | Identifiers of individual pins associated with the trend. |

### Notes

- The region parameter accepts US, CA, or GB+IE, and defaults to US when omitted.
- Each report entry provides search keywords segmented across multiple regional markets.
- Optional fields like start_date and topic_ids appear only on select trend reports.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/trend-reports.json`](../../../catalog/models/pinterest/trend-reports.json) · Store page: https://www.sandbase.ai/model/pinterest/trend-reports
