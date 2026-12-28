# Google News Top Headlines API: pricing, parameters and code examples

`google-news/top-headlines` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Ftop-headlines#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List current top stories from the Google News home page for a designated country and language edition.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftop-headlines#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftop-headlines#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/top-headlines"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/top-headlines', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/top-headlines", {});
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
	result, err := c.Run(ctx, "google-news/top-headlines", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/top-headlines` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX,…  |
| `language` | string |  | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns front-page top stories for a regional Google News edition. Users select the edition using country and language pairs, with the country defaulting to the United States. Each entry includes headline details, original publisher metadata, and alternative coverage of the event.

### Use cases

- Track leading national and international headlines in real time.
- Monitor how different media outlets cover the same breaking news event.
- Feed current front-page stories into automated intelligence dashboards.
- Analyze which publisher domains appear most frequently on regional news homepages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/top-headlines" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX, AR, CL, CO, CA, AU, NZ, IN, ID, MY, TH, VN, PH, TR, PL, SE, NO, CH, AT, BE, IE, SA, AE, EG, IL, ZA, NG, UA, CZ, GR, RO. |
| `language` | string | No | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_headlines",
  "count": 20,
  "next_page_token": "pt1.v8wXxnl_CReaAFmRItD5ILBuLb-EqYYWpTFOOgimfJtDeGrLGbx4_rGtVEdVqN-mLVMuo6BiCw_nw1zF2xVQFx5DJZwCerL5yWO1lrB0VBs4VnTW3jI5gG4fixLfq_ZmB2QNet0izGCqs7KfSE3fSb_ux...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_news",
  "results": [
    {
      "country_code": "US",
      "id": "CBMinAFBVV95cUxPRnJhMG1zLXhrNGh5bzBQV0pJaXhPakVyenZuam9JY3dNRmdkQU9SanZBaTFjaTZSSmppTzd5SzhwcTFuMGx6RlpPUENlUVRaaGpleUE5S2dadnJYQzNILWowNkJMQ05oZUhQV0Z1NU9Ya...",
      "language": "en-US",
      "platform": "google_news",
      "published_at": "2026-12-27T12:14:57+00:00",
      "rank": 1,
      "related_articles": [
        {
          "id": "CBMiZ0FVX3lxTE5hNFdKUEpUTEUwQmpCY3R2TldvdkFqTTJwd1ZWek9oUFBUS2QwWk5TZm9sdWNqWndWR2JBdmM3Q1lxYUJKajVyV0ZqM0hJVmZJWWptSkJqVElpc3NFc3kzZkNaUUVVYkE",
          "source_name": "CNN",
          "title": "US flexes military muscle as Trump weighs potential Cuba attack",
          "url": "https://news.google.com/rss/articles/CBMiZ0FVX3lxTE5hNFdKUEpUTEUwQmpCY3R2TldvdkFqTTJwd1ZWek9oUFBUS2QwWk5TZm9sdWNqWndWR2JBdmM3Q1lxYUJKajVyV0ZqM0hJVmZJWWptSkJq..."
        }
      ],
      "related_count": 4,
      "source": "Al Jazeera",
      "source_domain": "aljazeera.com",
      "source_url": "https://www.aljazeera.com",
      "title": "Why have US lawmakers warned Trump over attacking Cuba?",
      "total_count": 38,
      "url": "https://news.google.com/rss/articles/CBMinAFBVV95cUxPRnJhMG1zLXhrNGh5bzBQV0pJaXhPakVyenZuam9JY3dNRmdkQU9SanZBaTFjaTZSSmppTzd5SzhwcTFuMGx6RlpPUENlUVRaaGpleUE5..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Headline title of the featured news article. |
| `results[].url` | Google News link that redirects to the original article. |
| `results[].source` | Name of the news organization reporting the story. |
| `results[].source_domain` | Website domain of the reporting source. |
| `results[].published_at` | UTC timestamp showing when the article appeared. |
| `results[].related_articles[].title` | Headline title of an alternative article reporting on the same story. |
| `results[].related_articles[].source_name` | Name of the media outlet covering the related story. |
| `results[].total_count` | Total count of articles present in the edition feed. |
| `next_page_token` | Identifier to pass into subsequent calls to retrieve the next page of results. |

### Notes

- The country parameter defaults to us, and the language defaults to the primary language of that country.
- Country and language inputs must form a valid regional edition pair.
- Each page contains up to 20 articles, with roughly 30 stories available in total.
- To access subsequent records, pass next_page_token into page_token while keeping all other parameters identical.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/top-headlines.json`](../../../catalog/models/google-news/top-headlines.json) · Store page: https://www.sandbase.ai/model/google-news/top-headlines
