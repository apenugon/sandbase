# Firecrawl Trends Related Queries API: pricing, parameters and code examples

`firecrawl/trends-related-queries` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Ftrends-related-queries#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Keyword research: what else people search alongside a term, and what is newly rising.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-related-queries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-related-queries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-related-queries", "keyword": "pizza"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-related-queries', {'keyword': 'pizza'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/trends-related-queries", {
  "keyword": "pizza"
});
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
	result, err := c.Run(ctx, "firecrawl/trends-related-queries", sandbase.Params{
		"keyword": "pizza",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/trends-related-queries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$.  |
| `time` | string |  | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or…  |
| `keyword` | string | yes | One search term or topic id from suggestions; no commas.  |
| `category` | number |  | Trends category id; 0 is all categories.  |
| `property` | string |  | Which search to measure: web, images, news, youtube or shopping.  |

## Details

This API returns top and rising search queries associated with a specified keyword or topic. It accepts a single search term alongside optional filters for geographical location, category, search property, and time range. Results reflect search behavior patterns from users who searched for the target term rather than pure semantic similarity.

### Use cases

- Identify high-growth keyword opportunities and trending subtopics to guide content creation.
- Discover related brand names and competitor queries that searchers frequently look up alongside your term.
- Track breakout search terms that have grown by more than 5,000% compared to the prior period.
- Analyze geographical or property-specific search patterns across web, news, shopping, or YouTube.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-related-queries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "pizza"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | number | No | Trends category id; 0 is all categories. |
| `geo` | string | No | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$. |
| `keyword` | string | Yes | One search term or topic id from suggestions; no commas. |
| `property` | string | No | Which search to measure: web, images, news, youtube or shopping. |
| `time` | string | No | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or month. Pattern: ^(now 1-H/now 4-H/now 1-d/now 7-d/today 1-m/today 3-m/today 12-m/today 5-y/all/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{4}-[0-9]{2}-[0-9]{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": 0,
  "data_status": "ok",
  "geo": "",
  "keyword": "pizza",
  "observed_at_ms": 1797128262270,
  "property": "web",
  "rising": [
    {
      "breakout": true,
      "explore_url": "https://trends.firecrawl.dev/explore?q=best+hiking+boots&date=today+12-m",
      "formatted_value": "Breakout",
      "query": "best hiking boots",
      "value": 5700
    }
  ],
  "source_url": "https://trends.firecrawl.dev/explore?q=pizza&date=today+12-m",
  "time": "today 12-m",
  "top": [
    {
      "explore_url": "https://trends.firecrawl.dev/explore?q=pizza+near+me&date=today+12-m",
      "formatted_value": "100",
      "query": "pizza near me",
      "value": 100
    }
  ],
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data_status` | Indicates whether query data was successfully returned or flagged due to low search volume. |
| `observed_at_ms` | Unix timestamp in milliseconds when the trend data was observed. |
| `source_url` | URL pointing to the source exploration page for the primary query and parameters. |
| `rising[].query` | The related search phrase identified from user search sessions. |
| `rising[].value` | Growth rate compared to the prior period as a numeric percentage. |
| `rising[].formatted_value` | Display string for query growth, indicating percentage increase or Breakout. |
| `rising[].breakout` | Boolean flag indicating whether the query search growth exceeded 5,000%. |
| `rising[].explore_url` | URL to inspect the specific related query on the Trends Explore page. |
| `top[].value` | Relative popularity score scaled from 0 to 100 rather than an absolute search count. |
| `warnings` | Array of warning objects scoped to endpoints when search volume is insufficient. |

### Notes

- The time parameter accepts preset windows (such as 'now 1-H', 'today 12-m', 'all') or custom date pairs formatted as 'YYYY-MM-DD YYYY-MM-DD' starting from 2004-01-01.
- Low-volume queries return empty lists with scoped warnings, and data_status will indicate 'insufficient_volume' if both top and rising queries lack sufficient search demand.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-related-queries.json`](../../../catalog/models/firecrawl/trends-related-queries.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-related-queries
