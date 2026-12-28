# Quora Topic Search API: pricing, parameters and code examples

`quora/topics` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Ftopics#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Quora topics by keyword to retrieve topic names, identifiers, URLs, and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Ftopics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Ftopics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/topics", "keyword": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/topics', {'keyword': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/topics", {
  "keyword": "programming"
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
	result, err := c.Run(ctx, "quora/topics", sandbase.Params{
		"keyword": "programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/quora/topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Quora topics matching a query keyword. It provides topic metadata including follower statistics, canonical URLs, unique topic IDs, and thumbnail image links. Results support pagination via page tokens and customizable item limits.

### Use cases

- Identify high-traffic Quora subject categories relevant to specific industry terms.
- Track follower counts across related technology topics over time.
- Map Quora topic identifiers and URLs to internal taxonomy structures.
- Discover niche discussion areas and subtopics for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL. |
| `date_range` | string | No | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and past_year_last_12_months. Right now windows shorter than a year, and any window on questions, can't be fetched: the call returns an error at once and isn't charged, so call again without it. Setting this parameter overrides any legacy time_filter values. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topics",
  "count": 20,
  "next_page_token": "pt1.ec8pftStw_hz5thC7ca2kvcUAZ4oarrVhP6DBnKc8xnZa3f5ke4j1zco2QuGSWY-OQ30U38meIU_Vd4RO4j4hCjbuqfeZC0Y46zKcwRm69CuPKP5rSuouuxLjgb7Sqt5j63k9ADnusC2i8T3svClq7bad...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "follower_count": 5591720,
      "name": "Computer Programming",
      "photo_url": "https://qph.cf2.quoracdn.net/main-thumb-t-785-100-SPdel3dlJbwe69kzHRdC9zraBLeasYX0.jpeg",
      "platform": "quora",
      "topic_id": 788,
      "type": "topic",
      "url": "https://www.quora.com/topic/Computer-Programming"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | The display name of the Quora topic. |
| `results[].topic_id` | The unique numeric identifier for the topic. |
| `results[].url` | The canonical web URL of the topic page. |
| `results[].follower_count` | The total number of Quora users following this topic. |
| `results[].photo_url` | The direct image link for the topic thumbnail. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `next_page_token` | The cursor token to provide in the next request to fetch the next page of results. |

### Notes

- Query terms must be passed using the keyword parameter; searching by direct object URL is not supported.
- Pagination is handled by passing the returned next_page_token into page_token on subsequent calls.
- The limit parameter controls the number of returned rows and accepts values between 1 and 200, defaulting to 20.
- Time window filters shorter than one year are currently unsupported and will cause the request to fail.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/topics.json`](../../../catalog/models/quora/topics.json) · Store page: https://www.sandbase.ai/model/quora/topics
