# Eventbrite Popular Organizers by City API: pricing, parameters and code examples

`eventbrite/top-organizers` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Ftop-organizers#inspect)

**Price:** $0.023041 per run in this example (actual price may vary) · **Modes:** sync

List popular event organizers and their follower counts for a specified city. Provide a formatted city slug to retrieve ranked organizer profiles and audience numbers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.023041 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.023041)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ftop-organizers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ftop-organizers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/top-organizers", "city": "ny--new-york"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/top-organizers', {'city': 'ny--new-york'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/top-organizers", {
  "city": "ny--new-york"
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
	result, err := c.Run(ctx, "eventbrite/top-organizers", sandbase.Params{
		"city": "ny--new-york",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/top-organizers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | The city as Eventbrite writes it, such as ny--new-york or united-kingdom--london.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns top-ranked Eventbrite organizers in a selected city alongside their follower totals. It requires a city slug identifier and accepts an optional limit parameter. Responses include organizer names, profile URLs, ranks, and image links.

### Use cases

- Identify prominent event hosts in specific metropolitan markets for partnership outreach.
- Track organizer follower metrics across cities to benchmark brand awareness.
- Populate local event directories with top organizer profiles and direct links.
- Monitor regional event market leaders and changes in local popularity rankings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/top-organizers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ny--new-york"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | The city as Eventbrite writes it, such as ny--new-york or united-kingdom--london. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_organizers",
  "count": 8,
  "platform": "eventbrite",
  "results": [
    {
      "city": "ny--new-york",
      "follower_count": 19323,
      "id": "26211846473",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F68751525%2F300246151266%2F2%2Foriginal.jpg?h=100&w=100&auto=format%2Ccompress&q=75&sharp=10&s=54...",
      "name": "UBS Special Events",
      "platform": "eventbrite",
      "rank": 1,
      "url": "https://www.eventbrite.com/o/ubs-special-events-26211846473"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of organizer records returned in the response. |
| `results[].id` | The unique numeric identifier for the organizer. |
| `results[].name` | The display name of the organizer. |
| `results[].rank` | The popularity ranking position of the organizer in the specified city. |
| `results[].follower_count` | The total number of users following the organizer. |
| `results[].city` | The city slug identifier where the organizer operates. |
| `results[].url` | The direct link to the organizer's profile page on Eventbrite. |
| `results[].image_url` | The image URL for the organizer's profile logo or photo. |

### Notes

- The city parameter requires Eventbrite's hyphenated slug format, such as ny--new-york or united-kingdom--london.
- The endpoint returns approximately 8 top organizers per city query.
- The limit parameter caps the number of results returned, but it does not fetch additional pages beyond the standard result set.

### Pricing

$0.023041 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/top-organizers.json`](../../../catalog/models/eventbrite/top-organizers.json) · Store page: https://www.sandbase.ai/model/eventbrite/top-organizers
