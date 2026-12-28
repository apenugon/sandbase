# Particle Podcasts Mentions Timeseries API: pricing, parameters and code examples

`particle/podcasts-mentions-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-mentions-timeseries#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use for how mentions of a person or company trend by day, week or month, optionally within one show or network.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-mentions-timeseries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-mentions-timeseries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-mentions-timeseries", "entity_id": "6f4FefbjfX4Nll78K0yAMB"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-mentions-timeseries', {'entity_id': '6f4FefbjfX4Nll78K0yAMB'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-mentions-timeseries", {
  "entity_id": "6f4FefbjfX4Nll78K0yAMB"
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
	result, err := c.Run(ctx, "particle/podcasts-mentions-timeseries", sandbase.Params{
		"entity_id": "6f4FefbjfX4Nll78K0yAMB",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-mentions-timeseries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | Constrain how the entity participates.  |
| `interval` | string |  | Bucket width. Weeks start on Monday; all buckets are UTC-aligned.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Entity slug or id.  |
| `company_id` | string |  | Company slug, domain or id.  |
| `podcast_id` | string |  | Only mentions inside one show.  |
| `include_ads` | boolean |  | Count mentions inside ad reads too.  |
| `publisher_id` | string |  | Only mentions on one publisher's shows.  |
| `published_after` | string |  | Only episodes published on or after this date. Omit for all time.  |
| `published_before` | string |  | Only episodes published on or before this date. Defaults to now.  |

## Details

This API returns aggregated timeseries buckets tracking podcast mentions of a specific entity or company over time, alongside total counts across the queried period. Requests require either an entity identifier (`entity_id`) or company identifier (`company_id`), with optional filters for show, publisher, language, participant role, and date intervals. All timeseries periods are zero-filled and aligned to UTC.

### Use cases

- Track public interest in an executive or public figure over time across weekly or monthly intervals.
- Measure brand mention volume before and after a major product launch or PR event.
- Compare how often a competitor is discussed on specific publisher networks versus industry-wide podcasts.
- Analyze historical guest appearances and conversational mentions without paginating individual episode records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-mentions-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "6f4FefbjfX4Nll78K0yAMB"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | No | Entity slug or id. |
| `company_id` | string | No | Company slug, domain or id. |
| `podcast_id` | string | No | Only mentions inside one show. |
| `publisher_id` | string | No | Only mentions on one publisher's shows. |
| `role` | string | No | Constrain how the entity participates. |
| `include_ads` | boolean | No | Count mentions inside ad reads too. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `published_after` | string | No | Only episodes published on or after this date. Omit for all time. |
| `published_before` | string | No | Only episodes published on or before this date. Defaults to now. |
| `interval` | string | No | Bucket width. Weeks start on Monday; all buckets are UTC-aligned. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "episode_count": 3,
      "mention_count": 6,
      "podcast_count": 2,
      "start": "2018-12-17"
    }
  ],
  "distinct_podcasts": 1187,
  "end": "2026-12-14",
  "entity": {
    "description": "American football coach",
    "id": "4cdLogADQpwycpL",
    "image_url": "https://cdn.particle.pro/url/media/kge/m/012prkxg/b82bbd339278b8b08ea24279bd88117104fe47ee2810df6f8d4e1766485ffc20",
    "name": "Ryan Day",
    "slug": "ryan-day",
    "type": {
      "name": "Person",
      "slug": "person"
    },
    "wikipedia_url": "https://en.wikipedia.org/wiki/Ryan_Day"
  },
  "interval": "week",
  "start": "2018-12-17",
  "total_episodes": 13625,
  "total_mentions": 55199
}
```

### Response fields

| Field | Meaning |
|---|---|
| `buckets[]` | List of contiguous, zero-filled time intervals within the requested date range. |
| `buckets[].start` | The starting date of the time bucket in YYYY-MM-DD format. |
| `buckets[].mention_count` | The total number of spoken mentions occurring within this bucket. |
| `buckets[].episode_count` | The number of unique podcast episodes containing at least one mention during this bucket. |
| `buckets[].podcast_count` | The number of distinct podcast shows mentioning the target during this bucket. |
| `distinct_podcasts` | The total count of distinct podcast shows that mentioned the entity across the full query range. |
| `total_episodes` | The aggregate number of unique episodes containing mentions across the entire time range. |
| `total_mentions` | The aggregate count of all mentions recorded across the entire queried period. |
| `entity.name` | The resolved display name of the matched person or entity. |
| `interval` | The time aggregation unit used for the buckets, such as 'week'. |

### Notes

- Returned buckets are zero-filled, UTC-aligned, and capped at a maximum of 1,000 buckets per request.
- Weekly intervals start on Monday and date filter parameters (`published_after`, `published_before`) accept standard date strings.
- To inspect the individual mention contexts, timestamps, and episode IDs aggregate into these counts, query [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-mentions-timeseries.json`](../../../catalog/models/particle/podcasts-mentions-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-mentions-timeseries
