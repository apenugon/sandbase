# Eventbrite Organizer Profiles API: pricing, parameters and code examples

`eventbrite/organizer-detail` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-detail#inspect)

**Price:** $0.002876 per run in this example (actual price may vary) · **Modes:** sync

Get profile information, audience metrics, and event counts for an Eventbrite organizer using their organizer ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/organizer-detail", "organizer_id": "3598289939"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/organizer-detail', {'organizer_id': '3598289939'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/organizer-detail", {
  "organizer_id": "3598289939"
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
	result, err := c.Run(ctx, "eventbrite/organizer-detail", sandbase.Params{
		"organizer_id": "3598289939",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/organizer-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `organizer_id` | string | yes | The organizer's numeric ID, the organizer_id on event rows, or an eventbrite.com/o/ link.  |

## Details

This endpoint returns metadata for an Eventbrite organizer, including biographical text, social links, audience numbers, and upcoming event listings. It accepts a numeric organizer identifier or an Eventbrite organizer profile link. The output provides high-level scale metrics such as total event counts and rounded attendee numbers.

### Use cases

- Evaluate organizer audience size by reviewing follower counts and total attendees.
- Collect official social media links and website domains for event hosts.
- Track the volume of past and upcoming events hosted by specific organizations.
- Audit organizer verification status and tenure for event directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/organizer-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"organizer_id": "3598289939"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `organizer_id` | string | Yes | The organizer's numeric ID, the organizer_id on event rows, or an eventbrite.com/o/ link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "organizer_detail",
  "platform": "eventbrite",
  "results": {
    "attendees_text": "98k",
    "bio": "Art Hearts Fashion is a leading platform for designers and artists to showcase their collections in a contemporary fashion week setting. Our events have been...",
    "event_count": 258,
    "event_urls": [
      "https://www.eventbrite.com/e/new-york-fashion-week-feb-2027-tickets-1750870423569"
    ],
    "followers_text": "7k",
    "hosting_years_text": "10 years",
    "id": "3598289939",
    "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F22408504%2F51775613928%2F2%2Foriginal.png?w=2000&auto=format%2Ccompress&q=75&sharp=10&s=017e7924...",
    "is_verified": false,
    "name": "Art Hearts Fashion",
    "platform": "eventbrite",
    "social_urls": [
      "http://www.artheartsfashion.com/"
    ],
    "upcoming_event_count": 2,
    "url": "https://www.eventbrite.com/o/art-hearts-fashion-3598289939"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the organizer. |
| `results.name` | Display name of the organizer. |
| `results.bio` | Biographical summary provided by the organizer. |
| `results.followers_text` | Rounded count of profile followers as displayed on Eventbrite. |
| `results.attendees_text` | Rounded total count of attendees across the organizer's events. |
| `results.event_count` | Total count of events associated with the organizer. |
| `results.upcoming_event_count` | Number of scheduled upcoming events. |
| `results.event_urls[]` | Web URL for an upcoming or featured event. |
| `results.social_urls[]` | External website or social media URL belonging to the organizer. |
| `results.is_verified` | Indicates whether the organizer profile holds a verified status. |

### Notes

- The organizer_id parameter accepts a raw numeric ID or a full eventbrite.com/o/ URL.
- Audience metrics such as followers_text and attendees_text are returned as rounded display strings.
- Event URLs in the response provide direct links to currently listed upcoming events.

### Pricing

$0.002876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/organizer-detail.json`](../../../catalog/models/eventbrite/organizer-detail.json) · Store page: https://www.sandbase.ai/model/eventbrite/organizer-detail
