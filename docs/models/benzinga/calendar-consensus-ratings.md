# Benzinga Calendar Consensus Ratings API: pricing, parameters and code examples

`benzinga/calendar-consensus-ratings` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/benzinga.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-consensus-ratings#inspect)

**Price:** variable (reference: $0.06) · **Modes:** sync

Use for where analysts stand in aggregate right now on one company.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=benzinga%2Fcalendar-consensus-ratings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=benzinga%2Fcalendar-consensus-ratings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-consensus-ratings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-consensus-ratings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("benzinga/calendar-consensus-ratings", {});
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
	result, err := c.Run(ctx, "benzinga/calendar-consensus-ratings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/benzinga/calendar-consensus-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pagesize` | number |  | Records to return. Limit 1000.  |
| `simplify` | boolean |  | Collapse the aggregate to BUY, HOLD and SELL rather than the five-step scale.  |
| `aggregate_type` | string |  | Whether each rating bucket is reported as a count of analysts or as a percentage of them.  |
| `parameters[date_to]` | string |  | Latest date, YYYY-MM-DD.  |
| `parameters[tickers]` | string |  | Exactly one ticker symbol to aggregate for; the endpoint takes a single ticker, not a list. Call once per company.  |
| `parameters[date_from]` | string |  | Earliest date, YYYY-MM-DD.  |

## Details

The analyst consensus for a ticker as counts per rating bucket, plus consensus price targets. When the call names one ticker and a consensus comes back, source_url beside it is that ticker's public price-target page on benzinga.com, to cite beside the figures; it is absent otherwise. Note this endpoint sits outside the calendar family and takes no page parameter.

### When to use

Use for where analysts stand in aggregate right now on one company. For the individual changes that moved the consensus, use calendar/ratings instead.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-consensus-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `parameters[tickers]` | string | No | Exactly one ticker symbol to aggregate for; the endpoint takes a single ticker, not a list. Call once per company. |
| `parameters[date_from]` | string | No | Earliest date, YYYY-MM-DD. |
| `parameters[date_to]` | string | No | Latest date, YYYY-MM-DD. |
| `simplify` | boolean | No | Collapse the aggregate to BUY, HOLD and SELL rather than the five-step scale. |
| `aggregate_type` | string | No | Whether each rating bucket is reported as a count of analysts or as a percentage of them. |
| `pagesize` | number | No | Records to return. Limit 1000. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[]
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-consensus-ratings.json`](../../../catalog/models/benzinga/calendar-consensus-ratings.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-consensus-ratings
