# Package Registry Homebrew Install Rankings API: pricing, parameters and code examples

`package-registry/homebrew-rankings` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fhomebrew-rankings#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List the top installed Homebrew formulae and their installation share over a specified time window.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.06 |
| limit=100 | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fhomebrew-rankings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fhomebrew-rankings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/homebrew-rankings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/homebrew-rankings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/homebrew-rankings", {});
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
	result, err := c.Run(ctx, "package-registry/homebrew-rankings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/homebrew-rankings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `period` | string |  | How long installs are counted over: 30d (default), 90d or 365d.  |

## Details

Retrieve installation counts and overall percentage share for top Homebrew formulae over 30, 90, or 365 days. The endpoint accepts an optional duration period and an item limit up to 100 entries. Each item includes licensing terms, formula URLs, and attribution details.

### Use cases

- Track developer adoption trends for command-line tools on macOS and Linux.
- Identify widely used system libraries and dependencies across the Homebrew ecosystem.
- Benchmark an open-source tool's installation growth against peer packages over 30, 90, or 365 days.
- Generate dashboard widgets showing top utility packages by install count.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/homebrew-rankings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `period` | string | No | How long installs are counted over: 30d (default), 90d or 365d. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "homebrew_rankings",
  "count": 100,
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Data from Homebrew Formulae API (https://formulae.brew.sh). Copyright (c) 2009-present, Homebrew contributors, BSD 2-Clause License.",
      "collected_at": "2026-12-27T14:54:33+00:00",
      "install_count": 677420,
      "license": "BSD-2-Clause",
      "name": "ca-certificates",
      "period_end": "2026-12-27",
      "period_start": "2026-11-27",
      "platform": "package_registry",
      "rank": 1,
      "share_pct": 1.85,
      "source": "homebrew",
      "url": "https://formulae.brew.sh/formula/ca-certificates"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of results returned in the response. |
| `results[].name` | Name of the Homebrew formula. |
| `results[].rank` | Ordinal position of the formula based on install count during the period. |
| `results[].install_count` | Total recorded installations of the formula during the period. |
| `results[].share_pct` | Percentage of total Homebrew installs accounted for by this formula. |
| `results[].period_start` | Beginning date of the analytics window. |
| `results[].period_end` | Ending date of the analytics window. |
| `results[].url` | Web address for the formula details page. |
| `results[].attribution` | Source credit and copyright notice required for redistributing the data. |

### Notes

- The period parameter accepts 30d, 90d, or 365d, with 30d as the default.
- The limit parameter restricts returned rows between 1 and 100, defaulting to 100.
- Dates in period_start and period_end follow the YYYY-MM-DD format.

### Pricing

$0.06 per block of 100 rows: the default 100 rows cost $0.06, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/homebrew-rankings.json`](../../../catalog/models/package-registry/homebrew-rankings.json) · Store page: https://www.sandbase.ai/model/package-registry/homebrew-rankings
