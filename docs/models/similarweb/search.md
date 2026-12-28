# Similarweb Domain Traffic and Overview API: pricing, parameters and code examples

`similarweb/search` · data API · Similarweb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/similarweb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=similarweb%2Fsearch#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up estimated traffic metrics, engagement rates, and category rankings for a target domain.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=similarweb%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=similarweb%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/search", "keyword": "facebook.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('similarweb/search', {'keyword': 'facebook.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("similarweb/search", {
  "keyword": "facebook.com"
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
	result, err := c.Run(ctx, "similarweb/search", sandbase.Params{
		"keyword": "facebook.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/similarweb/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | Specifies the target domain to analyze (such as example.com) rather than a general search keyword query. Depending on the action selected, this parameter retrieves traffic overviews for search, lists similar sites for…  |

## Details

This API returns estimated web traffic, ranking positions, and audience breakdowns for a specified website. It requires a domain name in the keyword parameter and accepts an optional limit parameter to cap the number of returned records.

### Use cases

- Compare estimated monthly visits and engagement rates across competitor websites.
- Inspect traffic acquisition channels including direct, organic search, and social shares.
- Identify the primary geographic regions contributing traffic to a target domain.
- Review organic search keywords alongside their estimated cost-per-click metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/similarweb/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "facebook.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the target domain to analyze (such as example.com) rather than a general search keyword query. Depending on the action selected, this parameter retrieves traffic overviews for search, lists similar sites for competitors, or extracts domain visitor profiles for audience. Returned metrics are third-party estimations and do not reflect internal GA4 analytics measurements. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 1,
  "platform": "similarweb",
  "results": [
    {
      "avg_visit_duration": "00:10:35",
      "bounce_rate": 0.29615929620941245,
      "category": "computers_electronics_and_technology/social_networks_and_online_communities",
      "category_rank": 1,
      "company_employees_min": 10001,
      "company_founded": 2004,
      "company_hq_city": "Menlo Park",
      "company_hq_country": "US",
      "company_name": "Facebook",
      "competitors": [
        "instagram.com"
      ],
      "country_rank": 4,
      "global_rank": 3,
      "id": "facebook.com",
      "monthly_visits": 10973230544,
      "name": "facebook.com",
      "pages_per_visit": 12.75,
      "platform": "similarweb",
      "snapshot_date": "2026-11-01T00:00:00+00:00",
      "social_distribution": [
        {
          "icon": "https://site-images.similarcdn.com/image?url=youtube.com&t=2&s=1&h=e117fb09ba0a34dee9830863bf927d29fc864e342583a36a667bf12346e88e20",
          "name": "Youtube",
          "visitsShare": 0.3494934656007094
        }
      ],
      "text": "log into facebook to start sharing and connecting with your friends, family, and people you know.",
      "top_countries": [
        {
          "countryAlpha2Code": "US",
          "countryAlpha2CodeRaw": "US",
          "countryUrlCode": "united-states",
          "visitsShare": 0.2432709270561507,
          "visitsShareChange": -0.011064674496784721
        }
      ],
      "top_keywords": [
        {
          "cpc": 1.22,
          "estimatedValue": null,
          "name": "facebook",
          "volume": null
        }
      ],
      "top_referrals": [
        {
          "domain": "",
          "icon": "",
          "isAvailable": true,
          "isLocked": true,
          "visitsShare": 0.2065880278870938
        }
      ],
      "traffic_sources": [
        {
          "isHigher": null,
          "percentage": 0.6717190441295816,
          "rank": 1,
          "source": "direct"
        }
      ],
      "url": "https://www.similarweb.com/website/facebook.com"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].global_rank` | Estimated global traffic rank position of the domain. |
| `results[].monthly_visits` | Estimated total number of visits to the domain in the last measured month. |
| `results[].avg_visit_duration` | Average time spent on the website per session formatted as hours, minutes, and seconds. |
| `results[].bounce_rate` | Estimated proportion of visits where the user leaves after viewing only one page. |
| `results[].pages_per_visit` | Average number of distinct pages viewed per visit. |
| `results[].top_countries[].visitsShare` | Fraction of overall domain traffic originating from the specified country. |
| `results[].traffic_sources[].percentage` | Fraction of domain visits delivered by the specific acquisition channel. |
| `results[].competitors[]` | Domain name identified as a direct market competitor. |

### Notes

- Supply a root domain such as example.com in the keyword parameter rather than general search queries.
- The limit parameter restricts the maximum number of items returned in the results list.
- Fields such as company metadata, referral sources, and contact details can be omitted on domains with sparse data.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/similarweb/search.json`](../../../catalog/models/similarweb/search.json) · Store page: https://www.sandbase.ai/model/similarweb/search
