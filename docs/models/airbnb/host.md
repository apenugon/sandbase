# Airbnb Host Profiles API: pricing, parameters and code examples

`airbnb/host` · data API · Airbnb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/airbnb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=airbnb%2Fhost#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up public host profile details, ratings, and listing references using an Airbnb host ID or user profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fhost#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fhost#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airbnb/host", "url": "https://www.airbnb.com/users/show/506220867"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('airbnb/host', {'url': 'https://www.airbnb.com/users/show/506220867'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("airbnb/host", {
  "url": "https://www.airbnb.com/users/show/506220867"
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
	result, err := c.Run(ctx, "airbnb/host", sandbase.Params{
		"url": "https://www.airbnb.com/users/show/506220867",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/airbnb/host` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host…  |

## Details

This endpoint returns public metadata for an Airbnb host, including their bio, languages spoken, superhost status, overall rating, and review counts. It requires a valid host profile URL or numeric host identifier. The response also includes a sample list of property URLs managed by the host.

### Use cases

- Verify superhost badges and aggregate ratings for specific property operators.
- Evaluate host portfolio scale by reading total listing counts and associated property links.
- Extract host biographical text and spoken languages for hospitality research.
- Monitor reputation metrics like review volumes and scores across multi-unit operators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/airbnb/host" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.airbnb.com/users/show/506220867"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host identifiers are not interchangeable. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "host",
  "platform": "airbnb",
  "results": {
    "avatar_url": "https://a0.muscache.com/im/pictures/user/User/original/5880a965-c340-46b5-a4fa-da2cf076ecba.jpeg",
    "id": "506220867",
    "is_superhost": false,
    "languages": [
      "English"
    ],
    "listing_count": 4,
    "listing_urls": [
      "https://www.airbnb.com/rooms/854065432551935839"
    ],
    "name": "Riya",
    "platform": "airbnb",
    "rating": 4.81,
    "rating_scale": 5,
    "review_count": 116,
    "text": "I along with my friend jagriti manage this property . We love being in mountains but miss the luxury and comfort of plains , so we built around on the model ...",
    "url": "https://www.airbnb.com/users/show/506220867"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numerical identifier for the Airbnb host account. |
| `results.name` | The public display name of the host. |
| `results.is_superhost` | Boolean indicator showing whether the host holds Superhost status. |
| `results.languages[]` | Languages listed by the host in their profile settings. |
| `results.listing_count` | The total number of listings managed by the host. |
| `results.listing_urls[]` | Web addresses for properties operated by this host, capped at 10 items. |
| `results.rating` | The average review rating score across the host's listings. |
| `results.review_count` | The total count of reviews accumulated by the host. |
| `results.text` | The public bio or description provided on the host's profile. |

### Notes

- Accepts either a full user profile URL formatted as /users/show/<host_id> or a raw numeric host ID.
- Host IDs and room property IDs are not interchangeable.
- The listing_urls array returns at most 10 property URLs even when listing_count is higher.
- The joined_at timestamp may be absent on certain profile requests.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/airbnb/host.json`](../../../catalog/models/airbnb/host.json) · Store page: https://www.sandbase.ai/model/airbnb/host
