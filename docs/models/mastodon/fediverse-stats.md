# Mastodon Fediverse Statistics API: pricing, parameters and code examples

`mastodon/fediverse-stats` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ffediverse-stats#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve network-wide metrics for Mastodon, including server counts, total accounts, and active users over time or broken down by category and language.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffediverse-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffediverse-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/fediverse-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/fediverse-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/fediverse-stats", {});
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
	result, err := c.Run(ctx, "mastodon/fediverse-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/fediverse-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | What to count: daily (default, the last 30 days), categories or languages.  |

## Details

This endpoint returns aggregate statistics across the Mastodon ecosystem. Callers can inspect daily totals for the previous 30 days or inspect breakdowns by server categories and languages using the optional kind parameter. Each entry provides account and instance counts to measure network growth.

### Use cases

- Track 30-day active user trends across the Mastodon ecosystem.
- Monitor total server growth to measure network federation expansion.
- Analyze instance adoption by language or topical category.
- Power community dashboards displaying decentralized social network adoption.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/fediverse-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | No | What to count: daily (default, the last 30 days), categories or languages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "fediverse_stats",
  "count": 30,
  "platform": "mastodon",
  "results": [
    {
      "active_user_count": 679986,
      "key": "2026-11-27",
      "kind": "statistics",
      "label": "2026-11-27",
      "platform": "mastodon",
      "rank": 1,
      "server_count": 7070,
      "user_count": 10250537
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of entries returned in the results list. |
| `platform` | The social network platform name associated with the dataset. |
| `results[].key` | The unique identifier or date key for the metric entry. |
| `results[].label` | The human-readable label for the entry, such as the calendar date. |
| `results[].rank` | The numeric position of the record in the sequence. |
| `results[].server_count` | The count of active servers recorded for that interval or group. |
| `results[].user_count` | The total number of registered accounts recorded. |
| `results[].active_user_count` | The number of active users recorded for the entry. |

### Notes

- The kind parameter accepts 'daily', 'categories', or 'languages', defaulting to 'daily'.
- Daily requests return records covering the last 30 days.
- An empty request body applies default settings and returns daily metrics.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/fediverse-stats.json`](../../../catalog/models/mastodon/fediverse-stats.json) · Store page: https://www.sandbase.ai/model/mastodon/fediverse-stats
