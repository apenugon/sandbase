# Google Ads Transparency Search Suggestions API: pricing, parameters and code examples

`google/ads-transparency-search-suggest` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-search-suggest#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Search for advertiser and domain suggestions from the Google Ads Transparency Center using a keyword query.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-search-suggest#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-search-suggest#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-search-suggest", "keyword": "nike"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-search-suggest', {'keyword': 'nike'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-search-suggest", {
  "keyword": "nike"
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
	result, err := c.Run(ctx, "google/ads-transparency-search-suggest", sandbase.Params{
		"keyword": "nike",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-search-suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Optional: keep only names that have run ads in this region, a two-letter country code; all regions when left out. Any two-letter ISO 3166-1 country code is accepted.  |
| `keyword` | string | yes | Words in the advertiser's name or domain, such as nike, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |
| `advertiser_country` | string |  | Optional: keep only advertisers based in this country, a two-letter code such as US, GB or DE; all countries when left out. Any two-letter ISO 3166-1 country code is accepted.  |

## Details

This endpoint returns matching advertiser profiles and domains for a specified keyword. It accepts a search query along with optional geographic filters for advertiser headquarters and ad targeting regions. Results provide advertiser identifiers, verification states, estimated ad volumes, and profile links.

### Use cases

- Locate advertiser IDs for brands running campaigns across Google networks.
- Filter advertiser suggestions by organization location or target advertising region.
- Identify verified advertiser accounts matching specific business names.
- Retrieve matching domains to use as input identifiers for detailed ad queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-search-suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "nike"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words in the advertiser's name or domain, such as nike, up to 100 characters. |
| `advertiser_country` | string | No | Optional: keep only advertisers based in this country, a two-letter code such as US, GB or DE; all countries when left out. Any two-letter ISO 3166-1 country code is accepted. |
| `country` | string | No | Optional: keep only names that have run ads in this region, a two-letter country code; all regions when left out. Any two-letter ISO 3166-1 country code is accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_suggest",
  "count": 200,
  "next_page_token": "pt1.kpBNtl74tqcUSw0TMESLxrQYcJsp2ew4nQ-1_37ww93p4shv02lTS0vR45yJddXZI84rBUhLwlvc53YxmZE4Ce_OJ4vskqpH4j71-54s20kCRFAKXIR1YC6mGCn6ypvNAEFUHKlx-F2UuJnJHaK_lkfnj...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_ads_transparency",
  "results": [
    {
      "ad_count_max": 1,
      "ad_count_min": 1,
      "advertiser_id": "AR06641858037806006273",
      "advertiser_name": "Nike",
      "collected_at": "2026-12-27T14:50:52+00:00",
      "country_code": "KE",
      "is_verified": false,
      "keyword": "Nike",
      "platform": "google_ads_transparency",
      "rank": 1,
      "type": "advertiser",
      "url": "https://adstransparency.google.com/advertiser/AR06641858037806006273"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token string passed into page_token to retrieve the subsequent page of results. |
| `pagination.has_more` | Boolean flag indicating whether additional result pages remain. |
| `results[].advertiser_id` | Unique identifier assigned to the advertiser on the Google Ads Transparency Center. |
| `results[].advertiser_name` | Registered display name of the advertiser. |
| `results[].country_code` | Two-letter ISO 3166-1 country code where the advertiser is registered. |
| `results[].is_verified` | Indicates whether Google has verified the identity of the advertiser. |
| `results[].ad_count_min` | Lower estimate of active ads associated with the advertiser. |
| `results[].ad_count_max` | Upper estimate of active ads associated with the advertiser. |
| `results[].type` | Result classification indicating an advertiser or a domain. |
| `results[].url` | Web address for the advertiser's page on the Google Ads Transparency Center. |

### Notes

- Pass next_page_token into page_token while keeping other parameters identical to advance through pages.
- The keyword parameter accepts query strings up to 100 characters.
- Country filters accept standard two-letter ISO 3166-1 country codes.
- The final page of results omits the next_page_token property.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-search-suggest.json`](../../../catalog/models/google/ads-transparency-search-suggest.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-search-suggest
