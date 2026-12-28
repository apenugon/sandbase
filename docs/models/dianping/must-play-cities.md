# Dianping Must-Play List Cities API: pricing, parameters and code examples

`dianping/must-play-cities` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-play-cities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List destination cities included in Dianping's Must-Play List along with their city identifiers and featured venue counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-play-cities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-play-cities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/must-play-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-play-cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/must-play-cities", {});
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
	result, err := c.Run(ctx, "dianping/must-play-cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/must-play-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | integer |  | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns all cities featured on Dianping's Must-Play List for attractions, sights, and leisure spots. It supplies city IDs, Chinese names, pinyin, and the count of recognized venues for each city. Users can optionally request previous list years or restrict the number of entries returned.

### Use cases

- Retrieve valid city IDs required to query specific venues on Dianping's Must-Play List.
- Compare the count of featured attractions and activities across different cities.
- Identify which destinations are categorized as overseas or domestic on the platform.
- Analyze annual destination additions by comparing city counts across supported years.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-play-cities" \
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
  "action": "must_play_cities",
  "count": 230,
  "platform": "dianping",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:36+00:00",
      "id": "57",
      "is_hot": false,
      "is_new": false,
      "is_overseas": false,
      "name": "阿拉善",
      "pinyin": "alashan",
      "platform": "dianping",
      "rank": 1,
      "shop_count": 4,
      "year": 2026
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of cities returned in the response. |
| `results[].id` | The unique city identifier used to query city-level lists. |
| `results[].name` | The standard name of the city in Chinese. |
| `results[].pinyin` | The romanized pinyin name of the city. |
| `results[].is_overseas` | Whether Dianping classifies the city as an overseas destination, which includes Hong Kong, Macau, and Taiwan. |
| `results[].shop_count` | The total number of attractions or venues included on the Must-Play List for that city. |
| `results[].rank` | The display order index of the city, sorted alphabetically by pinyin. |
| `results[].year` | The release year of the Must-Play List edition. |

### Notes

- The optional year parameter only accepts 2026, 2025, or 2021 for this endpoint.
- One call returns every city on the list for the given year without pagination.
- Setting limit truncates the returned array to that maximum count.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-play-cities.json`](../../../catalog/models/dianping/must-play-cities.json) · Store page: https://www.sandbase.ai/model/dianping/must-play-cities
