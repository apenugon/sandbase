# Google News Outlet Articles API: pricing, parameters and code examples

`google-news/publication-news` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Fpublication-news#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List recent news articles from a specific media domain, filtered by keyword, edition, and time window.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fpublication-news#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fpublication-news#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/publication-news", "domain": "reuters.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/publication-news', {'domain': 'reuters.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/publication-news", {
  "domain": "reuters.com"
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
	result, err := c.Run(ctx, "google-news/publication-news", sandbase.Params{
		"domain": "reuters.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/publication-news` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string | yes | A publisher's main domain such as reuters.com.  |
| `country` | string |  | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX,…  |
| `keyword` | string |  | Only this publisher's news that contains these words, up to 150 characters. Optional.  |
| `language` | string |  | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `time_window` | string |  | Only articles from this period: hour, day, week, month or year. Leave it out for no time limit.  |

## Details

Retrieve articles from a designated news domain with optional filtering by topic keyword, edition country, and time window. Results include article headlines, redirect URLs, source details, and counts of related coverage. Each page provides up to 20 articles from the indexed feed.

### Use cases

- Track newly released stories from a specific media outlet on a scheduled basis.
- Monitor how a particular news source covers a target brand or topic using keyword filters.
- Archive news reporting from targeted regional editions of an international newspaper.
- Measure outlet story velocity across specific time windows such as the past day or week.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/publication-news" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "reuters.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | A publisher's main domain such as reuters.com. |
| `country` | string | No | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX, AR, CL, CO, CA, AU, NZ, IN, ID, MY, TH, VN, PH, TR, PL, SE, NO, CH, AT, BE, IE, SA, AE, EG, IL, ZA, NG, UA, CZ, GR, RO. |
| `keyword` | string | No | Only this publisher's news that contains these words, up to 150 characters. Optional. |
| `language` | string | No | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `time_window` | string | No | Only articles from this period: hour, day, week, month or year. Leave it out for no time limit. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication_news",
  "count": 20,
  "next_page_token": "pt1.1Wqn1OPTTpKGV4RJD-JtsnKzW5pRc3QOClUHoUmYGoZs9JyYwgTUoLO6p3WwhdKsgKPtGJKdZBrWErNe9hLhiOXFlWtJqrnw-72Sv8FLLknh6eNfpOBGYV6qgZ1I19yrUx9mXe3jFOBFp7f9TDs6QX0nl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_news",
  "results": [
    {
      "country_code": "US",
      "id": "CBMipwFBVV95cUxOTThmc2ZfRFFUeHhhR01pbnRjRTVDOGxyUkp0bmROUEJZWlBWaVczbTZhb3hUZ0txVnRIa2lQZHNfWVE5T2laNXFsNnhiU2x3WXNrdU1wbEZPcHZjLU1OS05Nem1MVHU1ZGNDRU5tdmdjZ...",
      "language": "en-US",
      "platform": "google_news",
      "published_at": "2026-12-27T13:41:37+00:00",
      "rank": 1,
      "related_count": 0,
      "source": "Reuters",
      "source_domain": "reuters.com",
      "source_url": "https://www.reuters.com",
      "title": "Israel's central bank governor Amir Yaron announces his resignation",
      "total_count": 100,
      "url": "https://news.google.com/rss/articles/CBMipwFBVV95cUxOTThmc2ZfRFFUeHhhR01pbnRjRTVDOGxyUkp0bmROUEJZWlBWaVczbTZhb3hUZ0txVnRIa2lQZHNfWVE5T2laNXFsNnhiU2x3WXNrdU1w..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of articles returned in the current page. |
| `next_page_token` | Token to pass into the subsequent request for the next page of results. |
| `pagination.has_more` | True if additional pages of articles exist. |
| `results[].title` | Headline of the news article. |
| `results[].url` | Google News link that redirects to the article on the source website. |
| `results[].published_at` | Timestamp indicating when the article was released, formatted in UTC. |
| `results[].source_domain` | Root domain of the news organization. |
| `results[].related_count` | Total number of additional articles covering the same story from other sources. |
| `results[].total_count` | Total number of matching articles available across the entire feed. |

### Notes

- Each request delivers up to 20 articles, with a maximum cap of 100 articles total across all pages.
- To retrieve the next page, pass next_page_token into page_token while keeping all other query parameters unchanged.
- Filter stories by time interval by setting time_window to hour, day, week, month, or year.
- The country and language parameters must correspond to a valid paired edition, with country defaulting to us.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/publication-news.json`](../../../catalog/models/google-news/publication-news.json) · Store page: https://www.sandbase.ai/model/google-news/publication-news
