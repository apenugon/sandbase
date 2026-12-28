# Dongchedi New Car Launches API: pricing, parameters and code examples

`dongchedi/new-cars` · data API · Dongchedi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dongchedi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dongchedi%2Fnew-cars#inspect)

**Price:** $0.068042 per run in this example (actual price may vary) · **Modes:** sync

List newly launched or upcoming car models in China by month, including launch dates, series identifiers, and pricing ranges.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.068042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.068042)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fnew-cars#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dongchedi%2Fnew-cars#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dongchedi/new-cars"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dongchedi/new-cars', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dongchedi/new-cars", {});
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
	result, err := c.Run(ctx, "dongchedi/new-cars", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dongchedi/new-cars` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `month` | string |  | Month as YYYYMM, such as 202611, or upcoming for cars about to launch; this month when left out.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns vehicles released in China during a specified month or marked as upcoming. Users can supply a target month in YYYYMM format or query future releases, with pagination supported across result pages.

### Use cases

- Track new automobile models entering the Chinese market each month.
- Monitor upcoming vehicle releases and projected launch dates.
- Analyze vehicle retail price spans across new automotive series.
- Collect series identifiers and model images for automotive catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dongchedi/new-cars" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `month` | string | No | Month as YYYYMM, such as 202611, or upcoming for cars about to launch; this month when left out. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "new_cars",
  "count": 12,
  "next_page_token": "pt1.Yfy8Cokv6MYkX-sD8VglkILt4khtLpra44XjjmND2Ntd2ibnvOkhuGtGNsoNR7ZogJmQQ_DXR_2E4N19I1YBsIxHYqfnMni5hbLAOEBxqpx_HQUdQxaXblEn0vREGpv2QlFaK0uf-vgQm6b16JPv9J2Lv...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dongchedi",
  "results": [
    {
      "collected_at": "2026-12-27T16:39:13+08:00",
      "currency": "CNY",
      "image_url": "https://p3-dcd.byteimg.com/tos-cn-i-dcdx/55a97dec2d964271b7c26799ae213896~tplv-resize:640:0.png?psm=motor.car_page.go_api",
      "launch_date": "2026-12-25",
      "name": "AION N60",
      "platform": "dongchedi",
      "price_max": 129800,
      "price_min": 109800,
      "price_text": "10.98-12.98万",
      "rank": 1,
      "series_id": "25878",
      "tags": [
        "新增车型"
      ],
      "total_count": 57,
      "url": "https://www.dongchedi.com/auto/series/25878"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token used to retrieve the subsequent page of vehicle records. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].name` | Name of the car model or series. |
| `results[].launch_date` | Official release date of the vehicle in YYYY-MM-DD format. |
| `results[].series_id` | Unique platform identifier for the vehicle series. |
| `results[].price_min` | Minimum price for the vehicle series in the specified currency. |
| `results[].price_max` | Maximum price for the vehicle series in the specified currency. |
| `results[].currency` | Currency code for the price values, such as CNY. |
| `results[].tags[]` | Labels classifying the launch status, such as new series or additional trims. |
| `results[].image_url` | Direct URL to the vehicle display image. |

### Notes

- The month parameter accepts YYYYMM format or the string upcoming; omitting it defaults to the current month.
- Data records begin from July 2026 onward.
- Pagination uses next_page_token passed into page_token on subsequent calls, with the final page omitting next_page_token.

### Pricing

$0.068042 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dongchedi/new-cars.json`](../../../catalog/models/dongchedi/new-cars.json) · Store page: https://www.sandbase.ai/model/dongchedi/new-cars
