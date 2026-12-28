# Bilibili Creator Unavailable Dates API: pricing, parameters and code examples

`bilibili/huahuo/upper-busy-time` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-busy-time#inspect)

**Price:** $0.006 per call · **Modes:** sync

List booked and unavailable schedule dates for a Bilibili creator using their member ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-busy-time#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-busy-time#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-busy-time", "mid": 26947053}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-busy-time', {'mid': 26947053})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-busy-time", {
  "mid": 26947053
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-busy-time", sandbase.Params{
		"mid": 26947053,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-busy-time` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mid` | integer | yes | Mid.  |

## Details

This API returns calendar dates when a specific Bilibili content creator is booked or unavailable for collaborations. It requires the creator's unique member ID (`mid`) as an input parameter. The result contains timestamps and source identifiers for each scheduled block.

### Use cases

- Check creator availability before planning brand sponsorship campaigns.
- Coordinate multi-creator video production schedules by identifying open calendar windows.
- Integrate creator booking timelines into internal influencer management tools.
- Filter out occupied talent when establishing project delivery deadlines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-busy-time" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mid": 26947053}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mid` | integer | Yes | Mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "date": "2026-12-31 00:00:00",
    "source": 1
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | List of unavailable date entries for the specified creator. |
| `[].date` | Timestamp indicating the date and time when the creator is unavailable. |
| `[].source` | Numeric code indicating the origin or classification of the schedule conflict. |

### Notes

- Pass the target creator UID as an integer in the mid parameter.
- Dates are formatted as YYYY-MM-DD HH:mm:ss.
- Returns an empty array if the creator has no recorded unavailable dates.
- The response does not use pagination and outputs all unavailable dates directly.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-busy-time.json`](../../../../catalog/models/bilibili/huahuo/upper-busy-time.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-busy-time
