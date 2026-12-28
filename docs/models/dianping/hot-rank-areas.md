# Dianping Hot Ranking Areas API: pricing, parameters and code examples

`dianping/hot-rank-areas` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fhot-rank-areas#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List geographic districts and neighborhoods available for a specific Dianping hot ranking using its ranking key.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fhot-rank-areas#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fhot-rank-areas#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<rank_key>` with the `rank_key` from Dianping shop details before running these examples.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/hot-rank-areas", "rank_key": "<rank_key>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/hot-rank-areas', {'rank_key': '<rank_key>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/hot-rank-areas", {
  "rank_key": "<rank_key>"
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
	result, err := c.Run(ctx, "dianping/hot-rank-areas", sandbase.Params{
		"rank_key": "<rank_key>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/hot-rank-areas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `rank_key` | string | yes | Which hot ranking: the rank_key from shop_detail or hot_rank_areas, a key of 16 to 128 letters and digits, or a ranking link containing rankKey=. Other forms are rejected before any charge.  |
| `parent_id` | string |  | Optional, hot_rank_areas only: the area_id of a district whose has_children is true, to list its business areas. Leave it out, or pass -1, for the districts.  |

## Details

This endpoint returns the geographical breakdown of a Dianping hot ranking. It requires a ranking key and accepts an optional parent district identifier to explore deeper neighborhoods. Each returned entry provides the distinct ranking key needed to pull hot merchant rankings for that specific area.

### Use cases

- Discover all district and neighborhood boundaries available for a specific city leaderboard.
- Obtain area-specific ranking keys to query localized hot merchant rankings.
- Verify whether an administrative district contains subordinate commercial zones before drilling down.
- Organize city-wide Dianping rankings by geographical hierarchy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/hot-rank-areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rank_key` | string | Yes | Which hot ranking: the rank_key from shop_detail or hot_rank_areas, a key of 16 to 128 letters and digits, or a ranking link containing rankKey=. Other forms are rejected before any charge. |
| `parent_id` | string | No | Optional, hot_rank_areas only: the area_id of a district whose has_children is true, to list its business areas. Leave it out, or pass -1, for the districts. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hot_rank_areas",
  "count": 10,
  "platform": "dianping",
  "results": [
    {
      "area_id": "-1",
      "collected_at": "2026-12-27T08:38:51+00:00",
      "is_selected": false,
      "name": "全部行政区",
      "platform": "dianping",
      "rank": 1,
      "rank_key": "416bf15a617af089dbdf3b527a39873864d8acadd74fe416da09a4c05d7f8e51"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed API action. |
| `count` | The number of area entries returned in the response. |
| `platform` | The platform name for the returned data. |
| `results[].area_id` | The identifier of the district or neighborhood, where -1 represents all districts combined. |
| `results[].name` | The name of the district or neighborhood. |
| `results[].rank_key` | The ranking key corresponding to this specific area, used to fetch its hot ranking list. |
| `results[].has_children` | True when the district can be broken down further into sub-areas using its area_id as parent_id. |
| `results[].is_selected` | Indicates whether this area is currently selected in the source context. |
| `results[].rank` | The display sequence order of the area in the list. |
| `results[].collected_at` | The timestamp when the ranking area data was recorded. |

### Notes

- Pass a 16 to 128 character alphanumeric key or a full ranking URL containing rankKey= in rank_key.
- Omit parent_id or pass -1 to inspect top-level districts; provide a district area_id to inspect its sub-neighborhoods.
- All areas return in a single call without pagination; setting limit only truncates the output list.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/hot-rank-areas.json`](../../../catalog/models/dianping/hot-rank-areas.json) · Store page: https://www.sandbase.ai/model/dianping/hot-rank-areas
