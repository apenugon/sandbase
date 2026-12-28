# Pinterest Trending Search Keywords API: pricing, parameters and code examples

`pinterest/trending-keywords` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftrending-keywords#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List trending search terms and keyword growth metrics on Pinterest by geographic region and trend timeframe.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-keywords#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftrending-keywords#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/trending-keywords"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/trending-keywords', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/trending-keywords", {});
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
	result, err := c.Run(ctx, "pinterest/trending-keywords", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/trending-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN,…  |
| `trend_type` | string |  | Which list: growing (fastest-growing, the default), monthly, yearly or seasonal.  |

## Details

This endpoint returns ranked search terms along with weekly, monthly, and yearly search growth metrics on Pinterest. Results can be filtered by specific country or multi-country regional clusters. Users can also select whether to view growing, monthly, yearly, or seasonal keyword trends.

### Use cases

- Identify high-velocity search queries for visual content planning.
- Track seasonal interest spikes across specific geographic regions.
- Compare yearly search volume changes to detect long-term consumer shifts.
- Monitor weekly growth rates to detect newly emerging search topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/trending-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR. |
| `trend_type` | string | No | Which list: growing (fastest-growing, the default), monthly, yearly or seasonal. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_keywords",
  "count": 50,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:19+00:00",
      "date": "2026-12-24",
      "keyword": "christmas eve blessings",
      "monthly_growth_percent": 10001,
      "platform": "pinterest",
      "rank": 1,
      "region": "US",
      "score": 13,
      "seasonality_score": 0.8776,
      "trend_type": "growing",
      "weekly_growth_percent": 10001,
      "yearly_growth_percent": 50
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trending keyword records returned. |
| `results[].keyword` | The trending search phrase. |
| `results[].rank` | The rank position of the search term in the selected trend list. |
| `results[].score` | The relative search volume index score for the keyword. |
| `results[].seasonality_score` | A metric indicating how strongly search volume correlates with recurring seasonal patterns. |
| `results[].weekly_growth_percent` | The percentage change in search volume compared to the previous week. |
| `results[].monthly_growth_percent` | The percentage change in search volume compared to the previous month. |
| `results[].yearly_growth_percent` | The percentage change in search volume compared to the previous year. |
| `results[].region` | The country or region code for the returned search data. |

### Notes

- Defaults to region US and trend_type growing when no parameters are provided.
- Supported trend_type values are growing, monthly, yearly, and seasonal.
- Region inputs accept single countries such as US and MX or combined country groupings like DE+AT+CH and AU+NZ.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/trending-keywords.json`](../../../catalog/models/pinterest/trending-keywords.json) · Store page: https://www.sandbase.ai/model/pinterest/trending-keywords
