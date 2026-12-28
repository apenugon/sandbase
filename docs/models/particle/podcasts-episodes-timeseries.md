# Particle Podcasts Episodes Timeseries API: pricing, parameters and code examples

`particle/podcasts-episodes-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-episodes-timeseries#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many episodes discussed a term each week.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episodes-timeseries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episodes-timeseries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-timeseries", "podcast_id": "1T88vwYCcGD71j6IkLI3SQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-timeseries', {'podcast_id': '1T88vwYCcGD71j6IkLI3SQ'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-episodes-timeseries", {
  "podcast_id": "1T88vwYCcGD71j6IkLI3SQ"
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
	result, err := c.Run(ctx, "particle/podcasts-episodes-timeseries", sandbase.Params{
		"podcast_id": "1T88vwYCcGD71j6IkLI3SQ",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-timeseries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about.  |
| `interval` | string |  | Bucket width. Weeks start on Monday; all buckets are UTC-aligned.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Episodes featuring this entity as a speaker or a mention, by slug (elon-musk, openai) or id.  |
| `person_id` | string |  | Episodes where this person speaks, by person slug, entity slug or id. Works when the speaker has no knowledge-graph entity.  |
| `company_id` | string |  | Episodes featuring this company, by slug, domain or id.  |
| `podcast_id` | string |  | Restrict to one show, by slug, id or Apple collection id.  |
| `max_duration` | number |  | Maximum length in seconds.  |
| `min_duration` | number |  | Minimum length in seconds.  |
| `fully_ingested` | boolean |  | Only episodes that reached the terminal ingestion milestone.  |
| `has_transcript` | boolean |  | Only episodes with a completed transcript.  |
| `keyword_search` | string |  | Count episodes whose transcripts contain these terms (quoted phrases exact). Adds per-bucket mention_count. Not combinable with semantic_search.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `semantic_search` | string |  | Count episodes whose transcripts match this meaning, at the search endpoint's threshold. Requires published_after. Not combinable with keyword_search.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

This API returns aggregated, zero-filled time-series buckets of podcast episode counts alongside overall totals for distinct podcasts and episodes. It accepts filters for specific podcasts, entities, people, companies, or transcript search queries across customizable intervals and date ranges.

### Use cases

- Track the publishing frequency and output consistency of a specific podcast show over time.
- Measure the trend of how frequently an entity, person, or company is mentioned across podcast episodes by week or month.
- Monitor weekly episode discussion volumes for a target keyword without paginating raw episode records.
- Evaluate topic trend trajectories using semantic search over defined date windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"podcast_id": "1T88vwYCcGD71j6IkLI3SQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `podcast_id` | string | No | Restrict to one show, by slug, id or Apple collection id. |
| `entity_id` | string | No | Episodes featuring this entity as a speaker or a mention, by slug (elon-musk, openai) or id. |
| `person_id` | string | No | Episodes where this person speaks, by person slug, entity slug or id. Works when the speaker has no knowledge-graph entity. |
| `company_id` | string | No | Episodes featuring this company, by slug, domain or id. |
| `role` | string | No | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about. |
| `keyword_search` | string | No | Count episodes whose transcripts contain these terms (quoted phrases exact). Adds per-bucket mention_count. Not combinable with semantic_search. |
| `semantic_search` | string | No | Count episodes whose transcripts match this meaning, at the search endpoint's threshold. Requires published_after. Not combinable with keyword_search. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `interval` | string | No | Bucket width. Weeks start on Monday; all buckets are UTC-aligned. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `has_transcript` | boolean | No | Only episodes with a completed transcript. |
| `fully_ingested` | boolean | No | Only episodes that reached the terminal ingestion milestone. |
| `min_duration` | number | No | Minimum length in seconds. |
| `max_duration` | number | No | Maximum length in seconds. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "count": 3,
      "start": "2017-01-30"
    }
  ],
  "distinct_podcasts": 1,
  "end": "2026-12-14",
  "interval": "week",
  "start": "2017-01-30",
  "total_episodes": 3063
}
```

### Response fields

| Field | Meaning |
|---|---|
| `buckets[]` | List of zero-filled chronological time buckets covering the requested time range. |
| `buckets[].count` | Number of matching episodes published within this bucket. |
| `buckets[].start` | UTC start date for the bucket formatted as YYYY-MM-DD. |
| `distinct_podcasts` | Total number of unique podcast shows represented across the matching episodes. |
| `end` | End date of the overall timeseries range formatted as YYYY-MM-DD. |
| `interval` | Bucket duration used for the time series aggregation, such as week. |
| `start` | Start date of the overall timeseries range formatted as YYYY-MM-DD. |
| `total_episodes` | Total count of matching episodes found across all buckets in the time range. |

### Notes

- All time buckets are zero-filled and UTC-aligned, with weekly intervals starting on Monday.
- The keyword_search and semantic_search parameters are mutually exclusive, and semantic_search requires published_after to be set.
- To retrieve individual episode records instead of aggregate trend counts, query [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-timeseries.json`](../../../catalog/models/particle/podcasts-episodes-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-timeseries
