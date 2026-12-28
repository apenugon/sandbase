# Google News Story Coverage API: pricing, parameters and code examples

`google-news/story-coverage` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Fstory-coverage#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List news articles from multiple media outlets covering a specific story using its story identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fstory-coverage#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Fstory-coverage#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/story-coverage", "story_id": "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/story-coverage', {'story_id': 'CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/story-coverage", {
  "story_id": "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ"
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
	result, err := c.Run(ctx, "google-news/story-coverage", sandbase.Params{
		"story_id": "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/story-coverage` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX,…  |
| `language` | string |  | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used.  |
| `story_id` | string | yes | A story ID from featured_story_ids in topics, or a news.google.com/stories link. IDs expire as the news moves on.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns articles from various news outlets that cover a single developing story. It requires a story identifier or link, with optional country and language settings to specify the regional edition. Responses provide headlines, destination links, source domains, and release timestamps.

### Use cases

- Compare headlines and editorial angles across multiple media outlets reporting on the same event.
- Track the total number of news organizations covering a developing news topic.
- Aggregate direct links and source domains for reporting on major events.
- Inspect how regional editions report on international stories across different countries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/story-coverage" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"story_id": "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `story_id` | string | Yes | A story ID from featured_story_ids in topics, or a news.google.com/stories link. IDs expire as the news moves on. |
| `country` | string | No | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX, AR, CL, CO, CA, AU, NZ, IN, ID, MY, TH, VN, PH, TR, PL, SE, NO, CH, AT, BE, IE, SA, AE, EG, IL, ZA, NG, UA, CZ, GR, RO. |
| `language` | string | No | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "story_coverage",
  "count": 20,
  "next_page_token": "pt1.ou04BlvuQYV-2Z1lqgv7T82dcEfyi339vwLIBhBXqxklqdJlXWFXR7JY8vK77AWW4mIX5-ef5laAUF0_aniWtsHXCOF01AY2Q_ZKWmF0yQNdIzi5jz2x-ageWgZyutK1WsRCwrwZ2QgCTqpaDmlf2GOaT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_news",
  "results": [
    {
      "country_code": "US",
      "id": "CBMitwFBVV95cUxPS1JZaGtITFFid2VERjlocDFyOG50Y09YZ2ZPbEZSNUNzYWM3c0tSVVJrakhUbjNPRWlNckVXd1dwMmNFb2Izc0RKZTZXU2dSd01pcW1DRmNEMVhKTE9lTWR1eGZsb3Y1SUJUYUxNa2Q4T...",
      "image_url": "https://media-cldnry.s-nbcnews.com/image/upload/t_fit-1500w,f_auto,q_auto:best/rockcms/2026-12/261221-weather-usa-rs-e6a9bf.jpg",
      "language": "en-US",
      "platform": "google_news",
      "published_at": "2026-12-21T11:40:00+00:00",
      "publisher_count": 51,
      "publisher_url": "https://www.nbcnews.com/weather/winter-weather/christmas-travel-chaos-powerful-snow-storms-hail-tornadoes-rcna615751",
      "rank": 1,
      "related_count": 0,
      "source": "NBC News",
      "source_domain": "nbcnews.com",
      "source_url": "https://www.nbcnews.com",
      "story_id": "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2l2NnZITkVoR1RSeGVnaTlybUx5Z0FQAQ",
      "story_title": "Google News - News about travel • Christmas - Overview",
      "title": "Millions face Christmas travel chaos as snowstorms, hail and tornadoes sweep through the U.S.",
      "total_count": 53,
      "url": "https://news.google.com/rss/articles/CBMitwFBVV95cUxPS1JZaGtITFFid2VERjlocDFyOG50Y09YZ2ZPbEZSNUNzYWM3c0tSVVJrakhUbjNPRWlNckVXd1dwMmNFb2Izc0RKZTZXU2dSd01pcW1D..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of article items returned in the current page. |
| `next_page_token` | Token used to fetch the subsequent page of results. |
| `results[].title` | The headline of the article. |
| `results[].url` | The Google News link that redirects to the original article. |
| `results[].source` | The name of the news organization. |
| `results[].source_domain` | The web domain of the news organization. |
| `results[].published_at` | The UTC timestamp indicating when the article appeared. |
| `results[].publisher_count` | The total number of distinct news outlets covering the story. |
| `results[].story_title` | The overarching headline or topic assigned to the story cluster. |
| `results[].total_count` | The total number of articles tracked for this story. |

### Notes

- Supply story_id as an alphanumeric identifier from featured topic stories or as a full news.google.com/stories URL.
- Story identifiers expire over time as news cycles advance.
- To access further results, pass next_page_token into page_token on the subsequent call with all other parameters unchanged.
- Each page returns up to 20 articles, with roughly 50 total articles available per story.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/story-coverage.json`](../../../catalog/models/google-news/story-coverage.json) · Store page: https://www.sandbase.ai/model/google-news/story-coverage
