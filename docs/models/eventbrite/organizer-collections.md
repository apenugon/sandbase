# Eventbrite Organizer Collections API: pricing, parameters and code examples

`eventbrite/organizer-collections` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-collections#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List public event collections curated by an Eventbrite organizer using their organizer ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-collections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-collections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/organizer-collections", "organizer_id": "33700555037"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/organizer-collections', {'organizer_id': '33700555037'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/organizer-collections", {
  "organizer_id": "33700555037"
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
	result, err := c.Run(ctx, "eventbrite/organizer-collections", sandbase.Params{
		"organizer_id": "33700555037",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/organizer-collections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `organizer_id` | string | yes | Number of the organizer, such as 33700555037, or the organizer's eventbrite.com link.  |

## Details

This endpoint returns public event collections curated by a specific Eventbrite organizer. Each collection record includes titles, descriptions, web URLs, and display images. Provide the organizer ID or profile URL to view the curated groups.

### Use cases

- Display curated event groupings directly on an event discovery portal.
- Analyze how organizers group related events into seasonal or themed tracks.
- Extract direct links to full event collections for event directory listings.
- Track changes in an organizer's public collections over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/organizer-collections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"organizer_id": "33700555037"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `organizer_id` | string | Yes | Number of the organizer, such as 33700555037, or the organizer's eventbrite.com link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "organizer_collections",
  "count": 2,
  "platform": "eventbrite",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:18+00:00",
      "collection_id": "1401959",
      "description": "Get ready to celebrate New Year's Eve aboard one of New York's top Party and/or Luxury Yachts.",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F395104939%2F6486247113%2F1%2Foriginal.20221117-035248?w=2000&auto=format%2Ccompress&q=75&sharp=1...",
      "organizer_id": "33700555037",
      "organizer_name": "BallDrop.com - Find Your New Years Experience",
      "platform": "eventbrite",
      "rank": 1,
      "title": "Best NYC New Year's Eve Cruises",
      "url": "https://www.eventbrite.com/cc/best-nyc-new-years-eve-cruises-1401959"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of collections returned in the response. |
| `results[].collection_id` | The unique identifier for the event collection. |
| `results[].title` | The display title of the collection. |
| `results[].description` | A text summary describing the events included in the collection. |
| `results[].url` | The direct web link to view the collection on Eventbrite. |
| `results[].image_url` | The web address of the cover image associated with the collection. |
| `results[].organizer_id` | The unique identifier of the organizer hosting the collection. |
| `results[].organizer_name` | The public name of the event organizer. |
| `results[].rank` | The numeric display order of the collection on the organizer's page. |

### Notes

- Accepts either a numerical organizer ID or a full Eventbrite organizer URL as organizer_id.
- Returns an empty results array if the organizer has no public collections.
- The limit parameter restricts the maximum count of returned collections.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/organizer-collections.json`](../../../catalog/models/eventbrite/organizer-collections.json) · Store page: https://www.sandbase.ai/model/eventbrite/organizer-collections
