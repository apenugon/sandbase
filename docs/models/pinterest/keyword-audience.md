# Pinterest Keyword Audience Demographics API: pricing, parameters and code examples

`pinterest/keyword-audience` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fkeyword-audience#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

Get the age and gender breakdown of users who searched for a specific keyword on Pinterest over the past year.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fkeyword-audience#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fkeyword-audience#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/keyword-audience", "keyword": "home decor"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/keyword-audience', {'keyword': 'home decor'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/keyword-audience", {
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
	result, err := c.Run(ctx, "pinterest/keyword-audience", sandbase.Params{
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

Same call via the path form: `POST /v1/api/pinterest/keyword-audience` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN,…  |
| `keyword` | string | yes | An English keyword (case-insensitive, up to 100 characters). Returns the age and gender split of people who searched it over the past year. A keyword too rare to have data returns an empty result.  |

## Details

This endpoint returns demographic shares for queries searched on Pinterest over a 365-day period, broken down by age bracket and gender. Requests require an English search term and accept an optional country or regional cluster code.

### Use cases

- Analyze the gender and age profile of searchers for target niches.
- Tailor pin design and style toward the primary demographic searching for specific terms.
- Compare demographic distributions for the same keyword across different geographic regions.
- Evaluate whether a search term appeals primarily to younger or older audiences.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/keyword-audience" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "home decor"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | An English keyword (case-insensitive, up to 100 characters). Returns the age and gender split of people who searched it over the past year. A keyword too rare to have data returns an empty result. |
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, PL+RO+HU+SK+CZ, CY+CZ+GR+HU+MT+PL+RO+SK, MX, AR, CO, MX+AR+CO+CL, CR+DO+EC+GT+PE, BR, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_audience",
  "platform": "pinterest",
  "results": {
    "age_distribution": {
      "18-24": 26,
      "25-34": 42,
      "35-44": 15,
      "45-49": 4,
      "50-54": 4,
      "55-64": 5,
      "65+": 5
    },
    "collected_at": "2026-12-27T18:15:30+00:00",
    "date": "2026-12-24",
    "gender_distribution": {
      "female": 80,
      "male": 11,
      "unspecified": 9
    },
    "keyword": "home decor",
    "period_days": 365,
    "platform": "pinterest"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.keyword` | The search term analyzed in the request. |
| `results.period_days` | The number of days covered by the search audience analysis. |
| `results.age_distribution` | The percentage breakdown of searchers across designated age groups. |
| `results.gender_distribution` | The percentage distribution across female, male, and unspecified searchers. |
| `results.date` | The reference date for the audience data calculation. |
| `results.collected_at` | The ISO timestamp when the data was retrieved. |

### Notes

- Keywords are case-insensitive English terms limited to 100 characters.
- The region parameter defaults to US when omitted.
- Keywords with insufficient search volume return empty results.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/keyword-audience.json`](../../../catalog/models/pinterest/keyword-audience.json) · Store page: https://www.sandbase.ai/model/pinterest/keyword-audience
