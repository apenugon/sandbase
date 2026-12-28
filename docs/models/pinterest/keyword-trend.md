# Pinterest Keyword Trends API: pricing, parameters and code examples

`pinterest/keyword-trend` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fkeyword-trend#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get historical weekly search trend metrics and predictions for specific Pinterest keywords across target regions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fkeyword-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fkeyword-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/keyword-trend", "keyword": "elf on the shelf"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/keyword-trend', {'keyword': 'elf on the shelf'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/keyword-trend", {
  "keyword": "elf on the shelf"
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
	result, err := c.Run(ctx, "pinterest/keyword-trend", sandbase.Params{
		"keyword": "elf on the shelf",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/keyword-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN,…  |
| `keyword` | string | yes | The keyword, case-insensitive, up to 100 characters; outside the US you can use the local wording. Pinterest only tracks some keywords: very broad or very rare ones return an empty result, so try related_keyword_trends…  |

## Details

Retrieve historical search interest metrics and predictive trend volume for a given keyword on Pinterest. Requests require a search keyword string and can accept an optional region code. Results include a chronological list of weekly search popularity scores.

### Use cases

- Analyze seasonal interest spikes for specific holiday products across global regions.
- Compare historical search volumes to plan content schedules around high-demand timeframes.
- Identify declining or emerging search terms to adjust inventory planning.
- Assess regional variations in consumer interest for specific search phrases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/keyword-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "elf on the shelf"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The keyword, case-insensitive, up to 100 characters; outside the US you can use the local wording. Pinterest only tracks some keywords: very broad or very rare ones return an empty result, so try related_keyword_trends to find tracked ones. |
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_trend",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:16:25+00:00",
    "date": "2026-12-24",
    "has_prediction": false,
    "keyword": "elf on the shelf",
    "platform": "pinterest",
    "region": "US",
    "weekly_values": [
      {
        "date": "2025-12-25",
        "is_predicted": false,
        "value": 38
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.keyword` | The queried search term. |
| `results.region` | The geographical region code applied to the trend data. |
| `results.collected_at` | The timestamp marking when the data snapshot was generated. |
| `results.has_prediction` | Indicates whether the dataset contains projected future search interest values. |
| `results.weekly_values[]` | List of weekly search popularity records for the queried keyword. |
| `results.weekly_values[].date` | The start date of the weekly trend interval. |
| `results.weekly_values[].is_predicted` | Indicates whether the specific week value is a forecast rather than observed history. |
| `results.weekly_values[].value` | The relative search popularity metric for that week. |

### Notes

- Keywords must be 100 characters or fewer and are case-insensitive.
- Very broad or rare search terms return empty results because Pinterest tracks only a subset of keywords.
- The region parameter defaults to US when omitted.
- Regional parameters support specific single countries and predefined country groupings.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/keyword-trend.json`](../../../catalog/models/pinterest/keyword-trend.json) · Store page: https://www.sandbase.ai/model/pinterest/keyword-trend
