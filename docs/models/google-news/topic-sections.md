# Google News Topic Sections API: pricing, parameters and code examples

`google-news/topic-sections` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Ftopic-sections#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the sections available under a specific Google News topic. Provide either a standard topic name or a unique topic identifier along with optional country and language settings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftopic-sections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftopic-sections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/topic-sections", "topic": "business"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/topic-sections', {'topic': 'business'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/topic-sections", {
  "topic": "business"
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
	result, err := c.Run(ctx, "google-news/topic-sections", sandbase.Params{
		"topic": "business",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/topic-sections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `topic` | string |  | One of world, nation, business, technology, entertainment, sports, science, health; give topic or topic_id.  |
| `country` | string |  | Google News edition, a two-letter country code such as us (default), gb or jp; editions lists them.  |
| `language` | string |  | Language of the edition, such as en or pt-BR; by default the first one editions lists for the country.  |
| `topic_id` | string |  | Google News topic ID (CAAq...) or its link, instead of topic.  |

## Details

This endpoint returns the subsections associated with a designated Google News topic, including their names, section IDs, and web URLs. Requests require either a predefined topic name or a Google News topic ID. Users can also specify the target country edition and language to localize the returned sections.

### Use cases

- Discover section identifiers to query granular news feeds such as Economy or Markets within Business.
- Map out the navigational category hierarchy of Google News for specific countries and languages.
- Detect whether a section serves as the latest news feed for a given topic.
- Extract direct Google News section URLs for external navigation links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/topic-sections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic": "business"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Google News edition, a two-letter country code such as us (default), gb or jp; editions lists them. |
| `language` | string | No | Language of the edition, such as en or pt-BR; by default the first one editions lists for the country. |
| `topic` | string | No | One of world, nation, business, technology, entertainment, sports, science, health; give topic or topic_id. |
| `topic_id` | string | No | Google News topic ID (CAAq...) or its link, instead of topic. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_sections",
  "count": 6,
  "platform": "google_news",
  "results": [
    {
      "collected_at": "2026-12-27T14:51:24+00:00",
      "country_code": "US",
      "id": "CAQqKggAKiYICiIgQ0JBU0Vnb0lMMjB2TURsek1XWVNBbVZ1R2dKVlV5Z0FQAQ",
      "is_latest": true,
      "language": "en-US",
      "platform": "google_news",
      "rank": 1,
      "title": "Latest",
      "topic_id": "CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx6TVdZU0FtVnVHZ0pWVXlnQVAB",
      "url": "https://news.google.com/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx6TVdZU0FtVnVHZ0pWVXlnQVAB/sections/CAQqKggAKiYICiIgQ0JBU0Vnb0lMMjB2TURsek1XWVNBbVZ1R2dKVlV5Z0FQ..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of section items returned in the response. |
| `results[].id` | Unique identifier of the section, usable in downstream section news queries. |
| `results[].title` | Display title of the section, such as Latest, Economy, or Markets. |
| `results[].rank` | Display order rank of the section within the parent topic. |
| `results[].is_latest` | Boolean indicator showing if this entry represents the real-time latest section. |
| `results[].topic_id` | Identifier of the parent topic containing this section. |
| `results[].url` | Web link pointing to the section on Google News. |
| `results[].collected_at` | Timestamp indicating when the section information was retrieved. |

### Notes

- Provide either topic (such as world, business, or sports) or topic_id; topic_id accepts raw IDs or full URLs.
- Country codes default to us and accept two-letter ISO codes; language defaults to the primary language of the specified edition.
- The limit parameter accepts positive integers (≥1) and truncates the response list without fetching additional records.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/topic-sections.json`](../../../catalog/models/google-news/topic-sections.json) · Store page: https://www.sandbase.ai/model/google-news/topic-sections
