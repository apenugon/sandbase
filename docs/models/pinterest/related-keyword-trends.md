# Pinterest Related Search Trends API: pricing, parameters and code examples

`pinterest/related-keyword-trends` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Frelated-keyword-trends#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up search terms related to a specified keyword along with their weekly relative search volume over time. Filter results by demographic details such as region, age group, and gender.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Frelated-keyword-trends#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Frelated-keyword-trends#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/related-keyword-trends", "keyword": "home decor"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/related-keyword-trends', {'keyword': 'home decor'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/related-keyword-trends", {
  "keyword": "home decor"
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
	result, err := c.Run(ctx, "pinterest/related-keyword-trends", sandbase.Params{
		"keyword": "home decor",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/related-keyword-trends` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `age` | string |  | Age groups, comma-separated: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64, 65+. Leave it out for all ages.  |
| `gender` | string |  | Genders, comma-separated: female, male, unspecified. Leave it out for all genders.  |
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN,…  |
| `keyword` | string | yes | An English keyword (case-insensitive, up to 100 characters). Returns the related searches (usually 5), each with its weekly trend; the keyword's own trend is not included.  |

## Details

This endpoint returns top searches related to an input keyword and provides historical weekly trend values for each related term. It accepts an English search term up to 100 characters and supports optional segmentation by region, age group, and gender. The returned dataset excludes the trend for the seed keyword itself and lists ranked related terms.

### Use cases

- Identify rising search queries connected to a primary topic for content planning.
- Compare seasonal search interest patterns across related product categories.
- Analyze demographic preferences by filtering related search trends by age group and gender.
- Discover localized search behavior by segmenting related terms across specific countries and regional clusters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/related-keyword-trends" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "home decor"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | An English keyword (case-insensitive, up to 100 characters). Returns the related searches (usually 5), each with its weekly trend; the keyword's own trend is not included. |
| `age` | string | No | Age groups, comma-separated: 18-24, 25-34, 35-44, 45-49, 50-54, 55-64, 65+. Leave it out for all ages. |
| `gender` | string | No | Genders, comma-separated: female, male, unspecified. Leave it out for all genders. |
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_keyword_trends",
  "count": 5,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:29+00:00",
      "has_prediction": false,
      "keyword": "bedroom inspirations",
      "platform": "pinterest",
      "rank": 1,
      "weekly_values": [
        {
          "date": "2025-12-25",
          "is_predicted": false,
          "value": 49
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of related keyword trends returned in the response. |
| `results[].keyword` | The related search phrase identified for the queried term. |
| `results[].rank` | The relative position of the related search term among the results. |
| `results[].has_prediction` | Indicates whether the term includes forecasted trend figures. |
| `results[].weekly_values[].date` | The starting date of the weekly measurement interval in YYYY-MM-DD format. |
| `results[].weekly_values[].value` | The relative search volume index for the week on a scale up to 100. |
| `results[].weekly_values[].is_predicted` | Specifies if the search volume number for this week is a forecast rather than historical data. |

### Notes

- The input keyword must be an English string up to 100 characters.
- The target keyword's own trend data is omitted from the output.
- The region defaults to US if omitted from the request.
- Age and gender filters accept comma-separated lists of predefined categories.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/related-keyword-trends.json`](../../../catalog/models/pinterest/related-keyword-trends.json) · Store page: https://www.sandbase.ai/model/pinterest/related-keyword-trends
