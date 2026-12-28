# Meituan Must-Eat List Cities API: pricing, parameters and code examples

`meituan/must-eat-cities` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-eat-cities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List all domestic and international cities featured on the current year's Meituan Must-Eat List along with their city identifiers and restaurant counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-eat-cities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-eat-cities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/must-eat-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/must-eat-cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/must-eat-cities", {});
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
	result, err := c.Run(ctx, "meituan/must-eat-cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/meituan/must-eat-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Retrieve the complete directory of cities included in the current year's Meituan Must-Eat List, covering both domestic and overseas locations. Each record provides the Meituan city identifier, city names, pinyin, status flags, and the number of featured dining spots. Requests require no input by default, though an optional limit parameter can restrict the number of entries returned.

### Use cases

- Obtain Meituan city identifiers to query restaurant rankings for individual cities.
- Track newly added or trending food destinations included in the latest annual guide.
- Evaluate the geographic distribution of recognized dining establishments across different regions.
- Map domestic versus international culinary hotspots recognized on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/must-eat-cities" \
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
  "action": "must_eat_cities",
  "count": 264,
  "platform": "meituan",
  "results": [
    {
      "collected_at": "2026-12-27T08:42:07+00:00",
      "id": "319",
      "is_hot": false,
      "is_new": true,
      "is_overseas": false,
      "name": "阿坝",
      "pinyin": "aba",
      "platform": "meituan",
      "rank": 1,
      "shop_count": 12,
      "year": 2026
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of cities returned in the response. |
| `results[].id` | Meituan city identifier used for city-specific restaurant queries. |
| `results[].name` | City name in simplified Chinese. |
| `results[].pinyin` | Romanized pinyin transcription of the city name. |
| `results[].is_overseas` | True if the location is outside mainland China, which includes Hong Kong, Macau, and Taiwan. |
| `results[].is_new` | True if the city is newly added to this year's list. |
| `results[].is_hot` | True if the city is marked as a popular destination. |
| `results[].shop_count` | Number of restaurants in this city featured on the current year's list. |
| `results[].year` | Edition year of the Must-Eat List. |

### Notes

- Returns the complete list of roughly 260 cities in a single call without pagination.
- Setting the optional limit parameter trims the output array to the specified count but does not fetch additional data.
- City identifiers are specific to Meituan and serve as the city_id parameter for restaurant-level endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/must-eat-cities.json`](../../../catalog/models/meituan/must-eat-cities.json) · Store page: https://www.sandbase.ai/model/meituan/must-eat-cities
