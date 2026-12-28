# Pinterest Pin Engagement Metrics API: pricing, parameters and code examples

`pinterest/pin-stats` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fpin-stats#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up engagement metrics for a specific Pinterest pin using its thread identifier. Returns save, comment, and tried counts alongside collection timestamps.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fpin-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fpin-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/pin-stats", "thread_id": "4044782853829353152"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/pin-stats', {'thread_id': '4044782853829353152'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/pin-stats", {
  "thread_id": "4044782853829353152"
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
	result, err := c.Run(ctx, "pinterest/pin-stats", sandbase.Params{
		"thread_id": "4044782853829353152",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/pin-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `thread_id` | string | yes | The Pin's thread_id, carried by every Pin row (search, pin, board_pins and the other Pin lists), including rows with an e1_ ID.  |

## Details

This endpoint retrieves engagement counts for an individual Pinterest pin. It requires a pin thread ID and outputs interaction numbers, including total saves and comments. It also reports the exact timestamp when the engagement data was captured.

### Use cases

- Track the total save volume and popularity of specific pins over time.
- Benchmark pin engagement levels across different marketing campaigns.
- Monitor user interactions through comment and tried counts.
- Feed raw engagement numbers into social media analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/pin-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"thread_id": "4044782853829353152"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `thread_id` | string | Yes | The Pin's thread_id, carried by every Pin row (search, pin, board_pins and the other Pin lists), including rows with an e1_ ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "pin_stats",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:14:58+00:00",
    "comment_count": 0,
    "platform": "pinterest",
    "save_count": 420,
    "thread_id": "4044782853829353152",
    "tried_count": 0
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation executed by the endpoint. |
| `platform` | The social media platform name. |
| `results.collected_at` | The ISO 8601 UTC timestamp indicating when the statistics were captured. |
| `results.comment_count` | The total number of comments submitted on the pin. |
| `results.platform` | The platform name associated with the returned results. |
| `results.save_count` | The total number of times the pin was saved by users. |
| `results.thread_id` | The unique thread identifier for the requested pin. |
| `results.tried_count` | The number of users who marked that they tried the pin. |

### Notes

- Requires a pin thread ID string, which is present across search, pin, and board pin listing endpoints.
- Accepts standard numeric thread IDs as well as IDs starting with the e1_ prefix.
- Returns a single metric record per request without pagination.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/pin-stats.json`](../../../catalog/models/pinterest/pin-stats.json) · Store page: https://www.sandbase.ai/model/pinterest/pin-stats
