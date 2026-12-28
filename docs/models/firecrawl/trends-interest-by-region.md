# Firecrawl Trends Interest by Region API: pricing, parameters and code examples

`firecrawl/trends-interest-by-region` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Ftrends-interest-by-region#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Where a term is most popular: top states, countries, metros or cities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-interest-by-region#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-interest-by-region#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-interest-by-region", "keywords": ["pizza"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-interest-by-region', {'keywords': ['pizza']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/trends-interest-by-region", {
  "keywords": [
    "pizza"
  ]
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
	result, err := c.Run(ctx, "firecrawl/trends-interest-by-region", sandbase.Params{
		"keywords": []any{"pizza"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/trends-interest-by-region` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$.  |
| `time` | string |  | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or…  |
| `category` | number |  | Trends category id; 0 is all categories.  |
| `keywords` | array | yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale.  |
| `property` | string |  | Which search to measure: web, images, news, youtube or shopping.  |
| `resolution` | string |  | Breakdown level; defaults to 's for the geo. country: worldwide only. region: inside a country. metro: US Nielsen DMA (US or a US state). city: anywhere (the only option inside a US metro or a non-US region). Falls…  |

## Details

This API returns geographic search interest breakdowns for one to five search terms or topics across countries, regions, metros, or cities. Requests require at least one keyword and can be filtered by geographic scope, search property, category, time window, and geographic resolution. Single-term results normalize values on a 0 to 100 scale based on the top-ranking area, while multi-term queries report each term's percentage share of regional searches.

### Use cases

- Identify which US states or metro areas show the highest relative search interest for a specific product.
- Compare the regional market penetration of competing brand names across worldwide countries.
- Determine top-performing cities or regions before deploying localized marketing campaigns.
- Assess geographic demand variations between YouTube and standard web search for a topic.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-interest-by-region" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["pizza"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | number | No | Trends category id; 0 is all categories. |
| `geo` | string | No | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$. |
| `keywords` | array<string> | Yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale. |
| `property` | string | No | Which search to measure: web, images, news, youtube or shopping. |
| `resolution` | string | No | Breakdown level; defaults to 's for the geo. country: worldwide only. region: inside a country. metro: US Nielsen DMA (US or a US state). city: anywhere (the only option inside a US metro or a non-US region). Falls back to a coarser level when the requested one has no data. |
| `time` | string | No | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or month. Pattern: ^(now 1-H/now 4-H/now 1-d/now 7-d/today 1-m/today 3-m/today 12-m/today 5-y/all/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{4}-[0-9]{2}-[0-9]{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": 0,
  "data_status": "ok",
  "geo": "",
  "keywords": [
    "pizza"
  ],
  "observed_at_ms": 1797239254984,
  "property": "web",
  "regions": [
    {
      "geo_code": "PR",
      "geo_name": "Puerto Rico",
      "has_data": [
        true
      ],
      "values": [
        100
      ]
    }
  ],
  "requested_resolution": "country",
  "resolution": "country",
  "source_url": "https://trends.firecrawl.dev/explore?q=pizza&date=today+12-m",
  "time": "today 12-m",
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data_status` | Status string for the query results, such as "ok" or "insufficient_volume". |
| `keywords[]` | Search term or topic identifier included in the comparison. |
| `requested_resolution` | The geographic granularity requested in the input, such as "country", "region", "metro", or "city". |
| `resolution` | The actual geographic granularity returned after any necessary fallback due to low data volume. |
| `regions[].geo_code` | Geographic identifier for the location, such as an ISO country or regional code. |
| `regions[].geo_name` | Full display name of the country, region, metro, or city. |
| `regions[].has_data[]` | Array of booleans corresponding to each keyword indicating whether sufficient search activity was recorded in the area. |
| `regions[].values[]` | Array of integer values (0 to 100) representing the relative search interest for each keyword in that location. |

### Notes

- Accepts 1 to 5 terms in `keywords`; values reflect relative proportion of searches within each location rather than absolute search counts.
- Valid `resolution` options depend strictly on `geo`: `metro` breakdowns only exist in the US, and unsupported combinations return an `invalid_input` error.
- If the requested resolution lacks data, the API automatically falls back to a coarser level (e.g., city to metro to region); if all levels lack data, `regions` is empty and `data_status` is `insufficient_volume`.
- To analyze query trajectory over dates rather than geography, query [firecrawl/trends-interest-over-time](/apis/firecrawl/trends-interest-over-time).
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-interest-by-region.json`](../../../catalog/models/firecrawl/trends-interest-by-region.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-interest-by-region
