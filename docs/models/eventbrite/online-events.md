# Eventbrite Online Events API: pricing, parameters and code examples

`eventbrite/online-events` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fonline-events#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List public virtual events on Eventbrite with options to filter by category and search keywords.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fonline-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fonline-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/online-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/online-events', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/online-events", {});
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
	result, err := c.Run(ctx, "eventbrite/online-events", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/online-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Only events that match these words, 1 to 100 characters; leave it out for all.  |
| `category` | string |  | Only one category, such as music or business; event_categories lists them all. Every category by default.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns public online events listed on Eventbrite, including dates, schedules, categories, and direct links. It accepts optional filters for specific categories, search keywords, and pagination tokens. Each query retrieves up to 20 events per page.

### Use cases

- Aggregate upcoming virtual seminars and talks across multiple subject areas.
- Monitor industry-specific webinars by querying target categories like business or technology.
- Track scheduled online workshops matching specific keywords.
- Build a discovery directory for remote training courses and certifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/online-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only one category, such as music or business; event_categories lists them all. Every category by default. |
| `keyword` | string | No | Only events that match these words, 1 to 100 characters; leave it out for all. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "online_events",
  "count": 20,
  "next_page_token": "pt1.w-dVEPH5ha7T03wydht5RMNA6_me6guRX5pi3-K8-YGPFIsUV_yAxuc3kLTU9-PhAaWWavas1_GCKkDijW3ZO_qxyq_2BjDPTYA6JX8Rhg3sf857pvLcciaQAeE7vdV1ZwZ1S9ateZ9cwE0rWXvhiBZ1v...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "eventbrite",
  "results": [
    {
      "collected_at": "2026-12-27T18:14:12+00:00",
      "end_date": "2026-12-31",
      "end_time": "12:00",
      "id": "1062624200589",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F897461463%2F1359178008293%2F1%2Foriginal.20241112-183313?crop=focalpoint&fit=crop&auto=format%2C...",
      "is_cancelled": false,
      "is_online": true,
      "language": "en-us",
      "organizer_id": "91288979793",
      "platform": "eventbrite",
      "published_at": "2024-10-28T15:29:59+00:00",
      "rank": 1,
      "start_date": "2026-12-31",
      "start_time": "00:00",
      "summary": "Join Gentell’s comprehensive Wound Certification Course designed for healthcare professionals seeking to enhance their wound care knowledge.",
      "tags": [
        "Medical"
      ],
      "tickets_url": "https://www.eventbrite.com/checkout-external?eid=1062624200589",
      "timezone": "America/New_York",
      "title": "Gentell Wound Certification Course",
      "url": "https://www.eventbrite.com/e/gentell-wound-certification-course-tickets-1062624200589"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier for the event on Eventbrite. |
| `results[].title` | The name or headline of the event. |
| `results[].summary` | A brief synopsis describing the event. |
| `results[].start_date` | The calendar date when the event begins in YYYY-MM-DD format. |
| `results[].start_time` | The local start time for the event. |
| `results[].timezone` | The time zone identifier associated with the event schedule. |
| `results[].tags[]` | Subject category or topic labels assigned to the event. |
| `results[].tickets_url` | The web address for accessing registration and checkout. |
| `next_page_token` | The pagination cursor token to retrieve the subsequent page of results. |

### Notes

- Each request returns a maximum of 20 results per page.
- To retrieve the next page, pass the next_page_token value into page_token while keeping all other parameters unchanged.
- When the final page of results is reached, next_page_token is omitted from the response.
- The keyword parameter accepts search strings between 1 and 100 characters in length.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/online-events.json`](../../../catalog/models/eventbrite/online-events.json) · Store page: https://www.sandbase.ai/model/eventbrite/online-events
