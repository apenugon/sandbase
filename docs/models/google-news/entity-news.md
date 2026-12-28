# Google News Articles by Entity API: pricing, parameters and code examples

`google-news/entity-news` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Fentity-news#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List Google News articles about a specific person, company, or location using a Google entity ID. Filter stories by country edition and language code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fentity-news#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fentity-news#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/entity-news", "entity_id": "/m/0dl567"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/entity-news', {'entity_id': '/m/0dl567'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/entity-news", {
  "entity_id": "/m/0dl567"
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
	result, err := c.Run(ctx, "google-news/entity-news", sandbase.Params{
		"entity_id": "/m/0dl567",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/entity-news` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Google News edition, a two-letter country code such as us (default), gb or jp; editions lists them.  |
| `language` | string |  | Language of the edition, such as en or pt-BR; by default the first one editions lists for the country.  |
| `entity_id` | string | yes | Google entity ID, such as /m/0dl567 (Taylor Swift) or /g/11c...; Google Trends and Wikidata list it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

Retrieve news coverage tied to a single entity without name collisions. The endpoint requires a Google entity ID and accepts optional geographic and language settings. Each response yields up to 20 articles along with pagination tokens for loading additional pages.

### Use cases

- Track media coverage for public figures or executives without keyword ambiguity.
- Monitor news mentions and press reports for target corporations and competitors.
- Collect reporting tied to specific geographic locations, organizations, or landmarks.
- Supply reputation monitoring dashboards with entity-verified news streams.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/entity-news" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "/m/0dl567"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | Google entity ID, such as /m/0dl567 (Taylor Swift) or /g/11c...; Google Trends and Wikidata list it. |
| `country` | string | No | Google News edition, a two-letter country code such as us (default), gb or jp; editions lists them. |
| `language` | string | No | Language of the edition, such as en or pt-BR; by default the first one editions lists for the country. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "entity_news",
  "count": 20,
  "next_page_token": "pt1.Zfj1J9gRTZd7nwhmvDWJUrKzQY8_7oIrg4IKRhz_9qMtqOeS8ws8h2F8mL5A0F3hKijfydBeXeMZ2HNFQlssQiKrWOMAsWd-hJQmuVq0BKHISdZy0M4NFaOmCkJaqMUOmyBOoOcX201TNY0CKq1oJpUsg...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_news",
  "results": [
    {
      "country_code": "US",
      "id": "CBMiW0FVX3lxTE1EOUN4U1VZZkxLeW1UNDc1Z3BLd1NkZTZBcUp0aVBNSm9Wc2FRNHoxU2E4SnktYkpoZUE5czJ0ZHREa1EtbGZJTzcwNFB6bmpPODlYVi1tcUM1ekk",
      "image_url": "https://ichef.bbci.co.uk/news/1024/branded_news/6309/live/86dcc020-fef6-11f1-857b-116d6e26972c.jpg",
      "language": "en-US",
      "platform": "google_news",
      "published_at": "2026-12-26T23:51:05+00:00",
      "publisher_url": "https://www.bbc.com/news/articles/cmd773pyq2pyo",
      "rank": 1,
      "related_count": 0,
      "source": "BBC",
      "source_domain": "bbc.com",
      "source_url": "https://www.bbc.com",
      "title": "Quiz of the Year 2026, Part 3: Who asked Taylor Swift and Travis Kelce to say 'I do'?",
      "total_count": 36,
      "url": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE1EOUN4U1VZZkxLeW1UNDc1Z3BLd1NkZTZBcUp0aVBNSm9Wc2FRNHoxU2E4SnktYkpoZUE5czJ0ZHREa1EtbGZJTzcwNFB6bmpPODlYVi1t..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token used to fetch the subsequent page of articles. |
| `pagination.has_more` | Boolean flag indicating whether more result pages exist. |
| `results[].id` | Unique identifier for the article record. |
| `results[].title` | Headline of the news article. |
| `results[].source` | Name of the reporting news outlet or media organization. |
| `results[].source_domain` | Domain name of the news provider. |
| `results[].publisher_url` | Direct URL to the article on the original news website. |
| `results[].published_at` | UTC timestamp indicating when the article appeared online. |
| `results[].rank` | Position of the article within the current result set. |

### Notes

- Provide a Google entity ID such as /m/0dl567 or /g/11c... found in Google Trends or Wikidata.
- Each page contains up to 20 article records.
- Provide next_page_token as page_token on the following call while keeping all other parameters unchanged.
- The final page omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/entity-news.json`](../../../catalog/models/google-news/entity-news.json) · Store page: https://www.sandbase.ai/model/google-news/entity-news
