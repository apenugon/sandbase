# Particle Advertising Episode API: pricing, parameters and code examples

`particle/advertising-episode` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fadvertising-episode#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use for exactly who advertised in one episode, with the offer and where in the episode the read sits.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-episode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fadvertising-episode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-episode", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-episode', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/advertising-episode", {
  "id": "3YghED6frj1YbGrSP9GfGl"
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
	result, err := c.Run(ctx, "particle/advertising-episode", sandbase.Params{
		"id": "3YghED6frj1YbGrSP9GfGl",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/advertising-episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id.  |

## Details

This API returns detected advertisement spots for a specific podcast episode, including sponsor details, company information, promotional offers, and ad placement timings. It requires an episode slug or unique identifier as input. Network self-promotions are excluded from the results.

### Use cases

- Identify which commercial brands sponsored a specific episode and which discount codes or deals were offered.
- Analyze ad placement patterns, comparing pre-roll timing, read lengths, and delivery formats.
- Verify whether scheduled pre-recorded sponsor spots aired at the correct timestamps in the audio file.
- Track competitor ad campaigns and promotional pricing structures across specific podcast releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "company": {
        "description": "Prediction market company",
        "domain": "kalshi.com",
        "id": "kalshi.com",
        "name": "Kalshi",
        "slug": "kalshi"
      },
      "created_at": "2026-12-13T16:52:16.58285Z",
      "duration_seconds": 37.91,
      "end_seconds": 38.001,
      "id": "1MrMEKc0ARtbc0FQoCJPCI",
      "offer_description": "Use code CUP26 to get $10 when you trade 10",
      "placement_type": "PRE_ROLL",
      "podcast": {
        "id": "1y1TfWipIGOfQlcxhBihDl",
        "image_url": "https://d3t3ozftmdmh3i.cloudfront.net/staging/podcast_uploaded_nologo/41537142/41537142-1733839651218-b3b3fbc2960ba.jpg",
        "popularity": 0.8838886761138772,
        "slug": "the-goonerverse",
        "title": "The Goonerverse Podcast"
      },
      "product": "Prediction market platform (event contract trading)",
      "read_type": "PRE_RECORDED",
      "sponsor_id": "4XNLX5WwYl3SPiG1JauOO1",
      "sponsor_name": "Kalshi",
      "sponsor_url": "kalshi.com/regulatory",
      "start_seconds": 0.091,
      "url": "https://radar.particle.pro/podcasts/the-goonerverse/episodes/give-them-credit-arsenal-4-1-bournemouth?t=0.1"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].company.name` | The commercial brand or company associated with the ad read. |
| `data[].offer_description` | Details of the promo code, trial offer, or discount condition mentioned in the ad read. |
| `data[].placement_type` | Slot location of the ad within the episode audio, such as PRE_ROLL. |
| `data[].read_type` | Delivery classification of the ad, such as PRE_RECORDED. |
| `data[].start_seconds` | Point in time where the advertisement begins, measured in fractional seconds from the start of the audio. |
| `data[].end_seconds` | Point in time where the advertisement concludes, measured in fractional seconds from the start of the audio. |
| `data[].duration_seconds` | Total duration of the ad read in seconds. |
| `data[].sponsor_url` | Target landing page, call-to-action link, or vanity URL provided by the sponsor. |
| `has_more` | Boolean flag indicating whether there are additional advertisement records available. |

### Notes

- The request accepts either an episode slug or an episode ID in the `id` parameter.
- Internal network promos are excluded from detection; only paid or commercial sponsorships are listed.
- Pagination is indicated by the `has_more` boolean flag.
- To look up the overarching episode details, use [particle/podcasts-episode](/apis/particle/podcasts-episode), or check [particle/advertising-sponsor](/apis/particle/advertising-sponsor) for broader sponsor metrics.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-episode.json`](../../../catalog/models/particle/advertising-episode.json) · Store page: https://www.sandbase.ai/model/particle/advertising-episode
