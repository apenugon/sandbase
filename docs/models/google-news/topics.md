# Google News Home Page Topics API: pricing, parameters and code examples

`google-news/topics` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Ftopics#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Lists the active news sections, standard topic categories, and featured story identifiers from a specific Google News home page edition.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftopics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Ftopics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/topics", {});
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
	result, err := c.Run(ctx, "google-news/topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Two-letter code of the edition, such as us, gb or jp, from editions. Default us. Pairs not listed are rejected before any charge. Supported countries: US, GB, CN, HK, TW, JP, KR, SG, DE, FR, ES, IT, NL, RU, BR, PT, MX,…  |
| `language` | string |  | Language of the edition, such as en, ja or zh-TW, paired with the country as in editions. Left out, the country's first language is used.  |

## Details

Retrieves the main news categories, their web and RSS links, and current top story identifiers displayed on a Google News home page. You select an edition using a country code and language code. An optional limit parameter restricts the total count of returned topic entries.

### Use cases

- Discover active topic identifiers to fetch category-specific news feeds.
- Retrieve current top story identifiers directly from the home page front banner.
- Monitor how different regional editions categorize and rank news sections.
- Collect official RSS and web URLs for national and international topic feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/topics" \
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
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topics",
  "count": 9,
  "platform": "google_news",
  "results": [
    {
      "country_code": "US",
      "featured_story_ids": [
        "CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2pvd2RETEVoRTlqWC03d3dsQzhTZ0FQAQ"
      ],
      "id": "CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE",
      "language": "en-US",
      "platform": "google_news",
      "rank": 1,
      "rss_url": "https://news.google.com/rss/topics/CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE?hl=en-US&gl=US&ceid=US%3Aen",
      "standard_topic": "nation",
      "title": "U.S.",
      "url": "https://news.google.com/topics/CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE?hl=en-US&gl=US&ceid=US%3Aen"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the platform. |
| `count` | The total number of topic records returned in the results array. |
| `platform` | The news service platform name. |
| `results[].id` | Unique topic identifier used to query articles inside this category. |
| `results[].title` | Display title of the news topic or section. |
| `results[].standard_topic` | Standardized category name for the topic, such as nation or world, if applicable. |
| `results[].featured_story_ids[]` | Unique identifier for a prominent story highlighted within this topic. |
| `results[].rank` | Position of the topic on the home page. |
| `results[].url` | Direct web link to view the topic on Google News. |
| `results[].rss_url` | Direct link to the RSS feed for this topic. |

### Notes

- The country parameter defaults to 'us' if omitted.
- Language and country inputs must match an accepted regional edition pair.
- The limit parameter must be an integer of 1 or greater and only caps the maximum number of items in the returned list.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/topics.json`](../../../catalog/models/google-news/topics.json) · Store page: https://www.sandbase.ai/model/google-news/topics
