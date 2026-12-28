# Dianping Must-Eat List Cities API: pricing, parameters and code examples

`dianping/must-eat-cities` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-eat-cities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List domestic and international cities featured on Dianping's Must-Eat List (必吃榜) for a selected year. Accepts an optional list year and an optional result limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-eat-cities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-eat-cities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/must-eat-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-eat-cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/must-eat-cities", {});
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
	result, err := c.Run(ctx, "dianping/must-eat-cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/must-eat-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | integer |  | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Returns all cities included in Dianping's Must-Eat List across domestic and overseas locations for a designated edition. Each record contains city identifiers, names, pinyin representations, and the count of featured shops. You can optionally filter by list year or restrict the total number of entries returned.

### Use cases

- Obtain city IDs to query specific Must-Eat restaurant entries across target regions.
- Track the annual expansion of Dianping's food guide across domestic and international markets.
- Identify trending or newly added culinary destinations based on annual list classifications.
- Compare the volume of featured dining establishments between different cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-eat-cities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `year` | integer | No | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other years are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "must_eat_cities",
  "count": 264,
  "platform": "dianping",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:31+00:00",
      "id": "255",
      "is_hot": false,
      "is_new": true,
      "is_overseas": false,
      "name": "阿坝",
      "pinyin": "aba",
      "platform": "dianping",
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
| `count` | Total number of city records returned in the response. |
| `results[].id` | Unique city identifier used as city_id when querying list details. |
| `results[].name` | City name displayed in Chinese. |
| `results[].pinyin` | Romanized Pinyin representation of the city name. |
| `results[].is_overseas` | Flag indicating whether the location is outside mainland China, including Hong Kong, Macau, and Taiwan. |
| `results[].is_new` | Flag indicating whether the city is a new addition to the selected year's list. |
| `results[].is_hot` | Flag indicating whether the city is categorized as a popular or hot destination. |
| `results[].shop_count` | Number of restaurants featured on the Must-Eat List for this city in the given year. |
| `results[].rank` | Position of the city in the alphabetical Pinyin sorting order. |
| `results[].year` | Edition year of the Must-Eat List. |

### Notes

- Supported values for the year parameter are 2026, 2025, 2024, 2022, and 2021 (no 2023 edition exists).
- A single call returns all cities for the selected year without pagination.
- The limit parameter accepts integers of 1 or greater to restrict the number of rows returned.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-eat-cities.json`](../../../catalog/models/dianping/must-eat-cities.json) · Store page: https://www.sandbase.ai/model/dianping/must-eat-cities
