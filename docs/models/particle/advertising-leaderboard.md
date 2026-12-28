# Particle Advertising Leaderboard API: pricing, parameters and code examples

`particle/advertising-leaderboard` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fadvertising-leaderboard#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use for the biggest podcast advertisers overall, in a period, or on one network.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-leaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-leaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/advertising-leaderboard", {});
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
	result, err := c.Run(ctx, "particle/advertising-leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/advertising-leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `metric` | string |  | Metric to rank by.  |
| `company_id` | string |  | Only sponsors linked to this company.  |
| `publisher_id` | string |  | Only ads on this publisher's shows, by slug or id.  |

## Details

This endpoint returns a ranked list of podcast sponsors ordered by a specified advertising metric across a given timeframe. It accepts optional filters for ranking metrics, publication date windows, parent companies, specific publishers, and pagination options.

### Use cases

- Identify the highest-volume podcast advertisers across the entire podcast industry.
- Track leading sponsors within a specific date range to analyze seasonal campaign spikes.
- Determine top-spending advertisers across a single podcast network or publisher.
- Filter advertising metrics for a specific corporate entity's portfolio of brands.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | Metric to rank by. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `company_id` | string | No | Only sponsors linked to this company. |
| `publisher_id` | string | No | Only ads on this publisher's shows, by slug or id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "rank": 1,
      "sponsor": {
        "ad_count": 376472,
        "company": {
          "domain": "spinquest.com",
          "id": "spinquest.com",
          "name": "Social Gaming Room LLC"
        },
        "episode_reach": 66954,
        "first_seen_at": "2026-02-20T16:52:56Z",
        "id": "kVnC028hX9i7Nnwn4xyYf",
        "last_seen_at": "2026-12-13T16:00:02Z",
        "name": "SpinQuest",
        "podcast_reach": 4770
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string token used to fetch the subsequent page of leaderboard records. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `data[].rank` | The numeric position of the sponsor based on the selected ranking metric. |
| `data[].sponsor.id` | The unique identifier for the sponsor. |
| `data[].sponsor.name` | The display name of the sponsor or brand. |
| `data[].sponsor.ad_count` | The total number of detected advertisements associated with the sponsor during the evaluated window. |
| `data[].sponsor.episode_reach` | The total count of distinct podcast episodes containing ads from this sponsor. |
| `data[].sponsor.podcast_reach` | The total count of distinct podcast shows airing advertisements from this sponsor. |
| `data[].sponsor.first_seen_at` | The ISO 8601 UTC timestamp of the earliest recorded ad detected for this sponsor. |
| `data[].sponsor.company.domain` | The primary web domain representing the parent company linked to the sponsor. |

### Notes

- Date parameters `since` and `until` accept ISO 8601 strings, where bare dates cover the entire UTC day.
- Pagination is cursor-based; when `has_more` is true, pass the `cursor` value along with identical filter parameters to fetch the next page.
- For an unpaginated quick view of the top ten sponsors, use [particle/advertising-leaderboard-preview](/apis/particle/advertising-leaderboard-preview).
- To inspect aggregated network-level placement rankings instead of individual sponsors, use [particle/advertising-publishers-leaderboard](/apis/particle/advertising-publishers-leaderboard).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-leaderboard.json`](../../../catalog/models/particle/advertising-leaderboard.json) · Store page: https://www.sandbase.ai/model/particle/advertising-leaderboard
