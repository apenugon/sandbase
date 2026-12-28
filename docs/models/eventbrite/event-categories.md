# Eventbrite Event Categories API: pricing, parameters and code examples

`eventbrite/event-categories` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevent-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the predefined event categories used by Eventbrite, including their internal slugs, display names, and rankings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevent-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevent-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/event-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/event-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/event-categories", {});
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
	result, err := c.Run(ctx, "eventbrite/event-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/event-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the standardized list of categories that Eventbrite uses to classify public events. It provides category names, slugs, Chinese localizations, and ranking orders. An optional limit parameter can restrict the number of returned records.

### Use cases

- Retrieve category slug identifiers to filter event search queries.
- Populate category navigation menus or dropdown filters in event aggregators.
- Map external event classification taxonomies to standard Eventbrite categories.
- Display localized category names and descriptions in bilingual event portals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/event-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "event_categories",
  "count": 17,
  "platform": "eventbrite",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:09+00:00",
      "description_zh": "不限类别的全部公开活动。",
      "name": "All Events",
      "name_zh": "全部活动",
      "platform": "eventbrite",
      "rank": 1,
      "slug": "all-events"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of category records returned in the response. |
| `results[].name` | Standard English name of the event category. |
| `results[].slug` | URL-friendly category identifier used when filtering event lists. |
| `results[].rank` | Display order index assigned to the category. |
| `results[].name_zh` | Chinese translated name of the event category. |
| `results[].description_zh` | Chinese description explaining the types of events included in the category. |
| `results[].collected_at` | ISO 8601 timestamp indicating when the category record was retrieved. |

### Notes

- Omitting the limit parameter returns all 17 available categories.
- The limit parameter accepts an integer of 1 or greater to restrict the number of items returned.
- Use the slug field as the category parameter value when querying event listing endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/event-categories.json`](../../../catalog/models/eventbrite/event-categories.json) · Store page: https://www.sandbase.ai/model/eventbrite/event-categories
