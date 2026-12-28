# Pinterest Seasonal Moments API: pricing, parameters and code examples

`pinterest/seasonal-moments` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fseasonal-moments#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List ranked seasonal events and holiday trends on Pinterest with timing milestones like takeoff dates, peak dates, and activity phases.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fseasonal-moments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fseasonal-moments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/seasonal-moments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/seasonal-moments', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/seasonal-moments", {});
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
	result, err := c.Run(ctx, "pinterest/seasonal-moments", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/seasonal-moments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `region` | string |  | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, MX, AR, CO, MX+AR+CO+CL, BR, AU+NZ.  |

## Details

This endpoint returns seasonal moments and holidays tracked on Pinterest for a specified geographic region. Each record contains timeline metrics such as audience takeoff dates, peak activity windows, and trend phases. If omitted, the request defaults to the United States region.

### Use cases

- Schedule campaign timelines to align with when Pinterest user interest begins to rise.
- Monitor which seasonal holidays are currently approaching, rising, or cooling down.
- Compare peak interest lengths across seasonal events to pace advertising schedules.
- Analyze regional timing differences for holidays across supported country groupings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/seasonal-moments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `region` | string | No | Region; US when left out. One of US, CA, GB+IE, DE, DE+AT+CH, FR, IT, ES, IT+ES+PT+GR+MT, SE+DK+FI+NO, NL+BE+LU, MX, AR, CO, MX+AR+CO+CL, BR, AU+NZ. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seasonal_moments",
  "count": 13,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:25+00:00",
      "last_end_date": "2025-12-25",
      "last_start_date": "2025-12-25",
      "name": "christmas",
      "next_date": "2026-12-25",
      "peak_date": "2026-12-07",
      "peak_length_days": 60,
      "phase": "cooldown",
      "platform": "pinterest",
      "rank": 1,
      "takeoff_date": "2026-11-01"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of seasonal moments returned. |
| `results[].name` | Name of the holiday or seasonal moment. |
| `results[].rank` | Popularity ranking of the moment within the selected region. |
| `results[].phase` | Current activity stage of the trend, such as rising, approaching, or cooldown. |
| `results[].takeoff_date` | Date when search and engagement activity starts to accelerate. |
| `results[].peak_date` | Expected or recorded date of highest user activity. |
| `results[].peak_length_days` | Duration in days that activity remains at elevated peak levels. |
| `results[].next_date` | Calendar date for the next occurrence of the event. |

### Notes

- The region parameter defaults to US if not specified.
- Regional filters accept individual country codes like CA or DE, as well as combined markets such as GB+IE, DE+AT+CH, and AU+NZ.
- All timeline milestones use YYYY-MM-DD formatted date strings.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/seasonal-moments.json`](../../../catalog/models/pinterest/seasonal-moments.json) · Store page: https://www.sandbase.ai/model/pinterest/seasonal-moments
