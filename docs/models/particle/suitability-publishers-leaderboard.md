# Particle Suitability Publishers Leaderboard API: pricing, parameters and code examples

`particle/suitability-publishers-leaderboard` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fsuitability-publishers-leaderboard#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use for the safest or riskiest networks to buy, or the most broadly placeable.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fsuitability-publishers-leaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fsuitability-publishers-leaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publishers-leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publishers-leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/suitability-publishers-leaderboard", {});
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
	result, err := c.Run(ctx, "particle/suitability-publishers-leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/suitability-publishers-leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `metric` | string |  | safest by SAFE share, riskiest by UNSAFE share, most_placeable by SAFE plus LIMITED share, most_analyzed by analysed count.  |
| `min_analyzed_podcasts` | number |  | Only publishers with at least this many analysed shows.  |

## Details

The Particle Suitability Publishers Leaderboard API returns ranked lists of podcast publishers based on content suitability metrics, such as safety tier breakdowns and placeability shares. It accepts ranking criteria, threshold filters for analyzed show counts, page limits, and pagination cursors. Each record includes publisher details, catalog analysis coverage, and specific tier percentages.

### Use cases

- Identify podcast publishers with the highest proportion of brand-safe inventory for advertising buys.
- Screen and flag publishers with high shares of unsafe or sensitive content to maintain brand protection.
- Benchmark network suitability breakdowns across publishers that meet a minimum analyzed catalog threshold.
- Find broadly placeable networks that maximize ad reach across safe and limited suitability tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publishers-leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | safest by SAFE share, riskiest by UNSAFE share, most_placeable by SAFE plus LIMITED share, most_analyzed by analysed count. |
| `min_analyzed_podcasts` | number | No | Only publishers with at least this many analysed shows. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "coverage": {
        "analyzed_coverage": 1,
        "analyzed_podcasts": 6,
        "quality": "HIGH",
        "total_podcasts": 6
      },
      "metric_value": 1,
      "publisher": {
        "id": "24RSebZm6XMaAhNMuLOug",
        "name": "Mira Business FM",
        "slug": "mira-business-fm"
      },
      "rank": 1,
      "tier_breakdown": {
        "limited": 0,
        "limited_share": 0,
        "placeable_share": 1,
        "safe": 6,
        "safe_share": 1,
        "sensitive": 0,
        "sensitive_share": 0,
        "unsafe": 0,
        "unsafe_share": 0
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional pages of results are available. |
| `data[].rank` | The numeric position of the publisher on the leaderboard for the selected metric, starting at 1. |
| `data[].metric_value` | The quantitative value used to rank the publisher, typically expressed as a ratio between 0 and 1 or an absolute count. |
| `data[].publisher.id` | The unique identifier of the podcast publisher. |
| `data[].publisher.name` | The display name of the podcast publisher. |
| `data[].coverage.analyzed_coverage` | The proportion of total podcasts analyzed for the publisher, expressed as a decimal ratio between 0 and 1. |
| `data[].coverage.quality` | The qualitative assessment of analysis coverage reliability, such as 'HIGH'. |
| `data[].tier_breakdown.safe_share` | The share of the publisher's analyzed podcasts categorized as safe, represented as a decimal fraction from 0 to 1. |
| `data[].tier_breakdown.placeable_share` | The combined share of podcasts categorized as safe or limited, represented as a decimal fraction from 0 to 1. |

### Notes

- Supported ranking metrics for the `metric` parameter include `safest`, `riskiest`, `most_placeable`, and `most_analyzed`.
- Pagination is handled via an opaque `cursor` string; pass the cursor back with the exact same filter parameters to fetch subsequent pages.
- Use `min_analyzed_podcasts` to exclude publishers with small sample sizes that may skew leaderboard percentages.
- To inspect catalog-level suitability details for a specific publisher found on the leaderboard, use the [particle/suitability-publisher](/apis/particle/suitability-publisher) endpoint.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publishers-leaderboard.json`](../../../catalog/models/particle/suitability-publishers-leaderboard.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publishers-leaderboard
