# Particle Suitability Guest API: pricing, parameters and code examples

`particle/suitability-guest` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fsuitability-guest#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use for what kind of shows a guest tends to appear on, in brand-safety terms.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fsuitability-guest#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fsuitability-guest#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-guest", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-guest', {'id': 'ryan-day'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/suitability-guest", {
  "id": "ryan-day"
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
	result, err := c.Run(ctx, "particle/suitability-guest", sandbase.Params{
		"id": "ryan-day",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/suitability-guest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

The Particle Suitability Guest API returns brand-safety tier distributions and flagged content categories for the podcast shows a person has appeared on. It aggregates exposure across lifetime appearances and the trailing 90 days. The endpoint requires an identifier such as a person slug, knowledge-graph entity slug, or encoded person ID.

### Use cases

- Evaluate whether a prospective guest frequently appears on brand-safe or sensitive podcasts before booking them.
- Screen podcast influencers for alignment with corporate brand-safety and content guidelines.
- Detect recent shifts in a guest's media circuit by comparing 90-day tier exposure against lifetime trends.
- Identify common sensitive topics like profanity or military conflict associated with the shows a guest visits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-guest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "lifetime": {
    "tier_distribution": [
      {
        "distinct_podcasts": 4,
        "episodes": 7,
        "tier": "LIMITED"
      }
    ]
  },
  "notes": "This response measures the guest's exposure across the shows they have appeared on. The brand-safety tier of a show reflects the show's overall content profi...",
  "recent_90d": {
    "tier_distribution": [
      {
        "distinct_podcasts": 3,
        "episodes": 4,
        "tier": "SAFE"
      }
    ],
    "window_start": "2026-09-15T15:43:04.209288921Z"
  },
  "top_categories": [
    {
      "code": "crime_harmful_acts",
      "podcasts": 10,
      "prevalence": "INCIDENTAL",
      "treatment": "DOCUMENTARY"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `lifetime.tier_distribution[].tier` | The brand-safety classification tier assigned to the shows, such as SAFE, LIMITED, or SENSITIVE. |
| `lifetime.tier_distribution[].distinct_podcasts` | The total count of unique podcast shows matching this suitability tier that the guest has appeared on. |
| `lifetime.tier_distribution[].episodes` | The cumulative number of total episodes across the matching podcasts in this suitability tier. |
| `notes` | Contextual explanation detailing how show-level brand-safety exposure is calculated for the guest. |
| `recent_90d.window_start` | An ISO 8601 UTC timestamp indicating the start of the 90-day rolling evaluation window. |
| `recent_90d.tier_distribution[].distinct_podcasts` | The count of unique podcast shows in this suitability tier where the guest appeared over the last 90 days. |
| `top_categories[].code` | The identifier code for the flagged content category, such as crime_harmful_acts or obscenity_profanity. |
| `top_categories[].podcasts` | The number of podcasts featuring the guest that triggered this content category flag. |
| `top_categories[].prevalence` | The frequency rating of the flagged category across those shows, such as INCIDENTAL or OCCASIONAL. |
| `top_categories[].treatment` | The editorial style or framing of the flagged content, such as DOCUMENTARY or EDITORIAL. |

### Notes

- The required `id` parameter accepts a human-readable person slug (for example, `ryan-day`), a knowledge-graph slug, or an encoded person identifier.
- Data reflects the aggregate content profiles of the host shows rather than direct safety ratings of the individual guest.
- To retrieve specific episodes or appearances by the guest, use [particle/people-guest-appearances](/apis/particle/people-guest-appearances) or inspect host shows via [particle/suitability-show](/apis/particle/suitability-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-guest.json`](../../../catalog/models/particle/suitability-guest.json) · Store page: https://www.sandbase.ai/model/particle/suitability-guest
