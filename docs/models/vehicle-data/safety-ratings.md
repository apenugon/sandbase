# Vehicle Data Crash Safety Ratings API: pricing, parameters and code examples

`vehicle-data/safety-ratings` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fsafety-ratings#inspect)

**Price:** $0.02302 per run in this example (actual price may vary) · **Modes:** sync

List NHTSA 5-Star Safety Ratings, driver-assistance evaluations, and curb weights for vehicles sold in the United States. Filter results by make, model, model year, body style, and minimum overall star score.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.02302 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.02302)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fsafety-ratings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fsafety-ratings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/safety-ratings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/safety-ratings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/safety-ratings", {});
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
	result, err := c.Run(ctx, "vehicle-data/safety-ratings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/safety-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `model` | string |  | Model name such as F-150 or CAMRY; part of the name works.  |
| `body_style` | string |  | Body style words such as SUV, 4 DR or 2 DR.  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `min_overall_stars` | integer |  | Lowest overall rating to keep, a whole number from 1 to 5.  |

## Details

This API provides official NHTSA crash safety scores, including frontal, side, rollover, and overall star ratings along with rollover probability percentages. It also returns driver-assistance test outcomes, curb weight in pounds, and drive train configuration. Users can query by model year, manufacturer, model name, body style, or minimum star threshold.

### Use cases

- Compare safety metrics and star ratings across competing SUV models for car shopping tools.
- Filter vehicle inventories to display only models that meet or exceed a specific overall crash rating.
- Evaluate rollover risk fractions and curb weights for automotive insurance risk assessments.
- Verify whether specific car trims include driver-assistance systems that meet official performance criteria.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/safety-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `body_style` | string | No | Body style words such as SUV, 4 DR or 2 DR. |
| `make` | string | No | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `min_overall_stars` | integer | No | Lowest overall rating to keep, a whole number from 1 to 5. |
| `model` | string | No | Model name such as F-150 or CAMRY; part of the name works. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "safety_ratings",
  "count": 20,
  "next_page_token": "pt1.NA_S3t0r_jjU6mI3ZITJyiejlqnAE8pXuePBtivZdBIOaFGI9q2brUT0CIEC3iTreobtV-KtHC8qO6e2c_7876poVWCKvzFV9S1pnSngswfqAFTG2Xo59PQWmfVDxNbJzLap0WTkSyf2RVuy3C1W1IELw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public 5-Star Safety Ratings (NCAP) data from U.S. DOT NHTSA SaferCar dataset (https://static.nhtsa.gov/nhtsa/downloads/Safercar/).",
      "body_style": "SUV",
      "collected_at": "2026-12-27T14:59:15+00:00",
      "curb_weight_lb": 3509,
      "data_updated_at": "2026-08-07",
      "drive_train": "AWD",
      "fcw_evaluation": "Meets Performance Criteria",
      "frontal_crash_stars": 5,
      "ldw_evaluation": "Meets Performance Criteria",
      "license": "US-Public-Domain",
      "make": "ACURA",
      "model": "ADX",
      "model_year": 2026,
      "overall_stars": 5,
      "platform": "vehicle_data",
      "rank": 1,
      "rollover_possibility": 0.155,
      "rollover_stars": 4,
      "side_crash_stars": 5,
      "source": "nhtsa_ncap",
      "total_count": 17313,
      "vehicle_type": "MPV"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].make` | The vehicle manufacturer name. |
| `results[].model` | The vehicle model name. |
| `results[].model_year` | The four-digit model year of the tested vehicle. |
| `results[].overall_stars` | The overall vehicle safety rating from one to five stars. |
| `results[].frontal_crash_stars` | The frontal barrier crash test rating from one to five stars. |
| `results[].side_crash_stars` | The side crash test rating from one to five stars. |
| `results[].rollover_stars` | The rollover resistance rating from one to five stars. |
| `results[].rollover_possibility` | The estimated risk of rollover expressed as a decimal fraction. |
| `results[].curb_weight_lb` | The weight of the vehicle in pounds without passengers or cargo. |
| `results[].fcw_evaluation` | The performance evaluation result for forward collision warning equipment. |

### Notes

- Pagination delivers up to 20 results per call; provide next_page_token into page_token to retrieve subsequent pages.
- Model year queries for safety ratings begin at 2010 and extend up to 2035.
- Unperformed or unrated test categories have no values assigned in the result item.

### Pricing

$0.02302 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/safety-ratings.json`](../../../catalog/models/vehicle-data/safety-ratings.json) · Store page: https://www.sandbase.ai/model/vehicle-data/safety-ratings
