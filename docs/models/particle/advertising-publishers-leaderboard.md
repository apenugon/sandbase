# Particle Advertising Publishers Leaderboard API: pricing, parameters and code examples

`particle/advertising-publishers-leaderboard` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fadvertising-publishers-leaderboard#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use for which networks carry the most advertising, or monetise their catalogue most densely.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-publishers-leaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-publishers-leaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publishers-leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publishers-leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/advertising-publishers-leaderboard", {});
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
	result, err := c.Run(ctx, "particle/advertising-publishers-leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/advertising-publishers-leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `metric` | string |  | Metric to rank publishers by. ads_per_active_podcast is monetisation density, where small sub-networks outrank broad catalogues.  |
| `min_active_podcasts` | number |  | Only publishers with at least this many shows that have run an ad.  |

## Details

The Particle Advertising Publishers Leaderboard API returns a ranked list of podcast publishers based on their historical advertising volume and density. It accepts parameters to select the ranking metric, set minimum active podcast thresholds, control page size, and handle pagination cursors.

### Use cases

- Identify podcast networks carrying the highest total ad volume across their catalogues.
- Rank publishers by advertising density to find smaller networks that monetize aggressively.
- Filter for large-scale publishers by establishing minimum active podcast counts.
- Compare sponsor reach and unique advertiser counts across competing publisher networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publishers-leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | Metric to rank publishers by. ads_per_active_podcast is monetisation density, where small sub-networks outrank broad catalogues. |
| `min_active_podcasts` | number | No | Only publishers with at least this many shows that have run an ad. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 766377,
      "ads_per_active_podcast": 1985.4326424870467,
      "coverage": {
        "active_coverage": 0.7766599597585513,
        "active_podcasts": 386,
        "total_podcasts": 497
      },
      "episode_reach": 77677,
      "publisher": {
        "id": "bvj125PtZl0wGlioOSGOS",
        "name": "iHeartPodcasts",
        "slug": "iheartpodcasts"
      },
      "rank": 1,
      "unique_sponsors": 5417
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination token to pass in subsequent requests to retrieve the next page of results. |
| `has_more` | Boolean indicating whether additional records exist beyond the current page. |
| `data[].rank` | Integer position of the publisher on the leaderboard based on the chosen ranking metric. |
| `data[].ad_count` | Total count of advertisements detected across the publisher's catalogue. |
| `data[].ads_per_active_podcast` | Average number of advertisements per active podcast, representing monetization density. |
| `data[].episode_reach` | Total count of distinct episodes that contained advertising across the network. |
| `data[].unique_sponsors` | Total number of distinct sponsoring brands detected across the publisher's shows. |
| `data[].publisher.id` | Unique alphanumeric identifier for the publisher. |
| `data[].publisher.name` | Display name of the publisher or network. |
| `data[].coverage.active_podcasts` | Number of podcasts in the publisher's catalogue that have run at least one advertisement. |

### Notes

- Pagination is managed via the opaque `cursor` field returned in the response, which must be submitted alongside the same initial filters to fetch the next page.
- You can sort by raw ad volume or monetization density using the `metric` parameter (such as `ad_count` or `ads_per_active_podcast`).
- To inspect individual shows or sponsors for a specific network on the leaderboard, query [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows) or [particle/advertising-publisher-sponsors](/apis/particle/advertising-publisher-sponsors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publishers-leaderboard.json`](../../../catalog/models/particle/advertising-publishers-leaderboard.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publishers-leaderboard
