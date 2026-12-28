# App Store Top Charts API: pricing, parameters and code examples

`app-store/top-chart` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Ftop-chart#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

List top-ranking applications from the App Store by chart type, device, and category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Ftop-chart#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Ftop-chart#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/top-chart"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/top-chart', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/top-chart", {});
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
	result, err := c.Run(ctx, "app-store/top-chart", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/top-chart` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chart` | string |  | Which chart: top_free (default), top_paid or top_grossing.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `device` | string |  | Device the chart is for: iphone (default), ipad or mac.  |
| `country` | string |  | Selects the App Store storefront for search, profile, and reviews using a lowercase two-letter country code such as us, cn, or jp. The default is us. It changes the storefront being queried, not the account region or…  |
| `category_id` | string |  | App Store category number, such as 6014 for games, 6005 for social networking or 6015 for finance; omit it for the overall chart.  |

## Details

This endpoint returns ranked App Store chart entries for iPhone, iPad, or Mac. Callers can filter by country storefront, category identifier, and chart style such as free, paid, or grossing lists. The response provides up to 100 entries with rank numbers, ratings, pricing, and version metadata.

### Use cases

- Track competitor positions across regional App Store leaderboards.
- Identify rising applications within specific categories like utilities or social networking.
- Compare top grossing apps across iPhone, iPad, and Mac platforms.
- Collect user rating scores and review counts for prominent store titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/top-chart" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | App Store category number, such as 6014 for games, 6005 for social networking or 6015 for finance; omit it for the overall chart. |
| `chart` | string | No | Which chart: top_free (default), top_paid or top_grossing. |
| `country` | string | No | Selects the App Store storefront for search, profile, and reviews using a lowercase two-letter country code such as us, cn, or jp. The default is us. It changes the storefront being queried, not the account region or EveryInfra billing. Any two-letter ISO 3166-1 country code is accepted. |
| `device` | string | No | Device the chart is for: iphone (default), ipad or mac. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_chart",
  "count": 100,
  "platform": "app_store",
  "results": [
    {
      "app_id": "6753807741",
      "bundle_id": "com.fireapps.marquis.YapExperience",
      "category": "Utilities",
      "content_rating": "4+",
      "currency": "USD",
      "description": "Frenzy is the free social app ONLY for your BFFs.\n\nShare pics, create your digital scrapbook, raise virtual pets, play daily games and much more.\n\nNo followe...",
      "developer": "Fire Apps Ltd",
      "developer_id": "1844600114",
      "formatted_price": "Free",
      "genres": [
        "Utilities"
      ],
      "icon_url": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/8c/23/10/8c2310d3-525e-eb9e-078d-133eb2ba93cc/AppIcon-0-0-1x_U007ephone-0-1-0-0-85-220.png/512x512bb.jpg",
      "min_os": "18.0",
      "name": "frenzy - friends only",
      "platform": "app_store",
      "price": 0,
      "rank": 1,
      "rating": 4.8,
      "rating_count": 39879,
      "rating_scale": 5,
      "released_at": "2025-12-12T08:00:00+00:00",
      "seller_name": "Fire Apps Ltd",
      "updated_at": "2026-12-24T06:24:59+00:00",
      "url": "https://apps.apple.com/us/app/frenzy-friends-only/id6753807741?uo=4",
      "version": "1.117.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of records returned in the response list. |
| `results[].rank` | Position of the application within the specified leaderboard. |
| `results[].app_id` | Unique numeric identifier assigned by the App Store. |
| `results[].name` | Display title of the application. |
| `results[].rating` | Average user rating score on a five-point scale. |
| `results[].rating_count` | Total number of user ratings submitted for the app. |
| `results[].price` | Numeric cost of the app in the local storefront currency. |
| `results[].updated_at` | ISO 8601 timestamp of the most recent modification to the app. |

### Notes

- The chart parameter supports top_free, top_paid, and top_grossing, defaulting to top_free.
- The device parameter accepts iphone, ipad, or mac, with iphone as the default.
- The country parameter accepts two-letter ISO 3166-1 storefront codes such as us, cn, or jp.
- The limit parameter caps the returned items up to a maximum of 100 entries per request.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/top-chart.json`](../../../catalog/models/app-store/top-chart.json) · Store page: https://www.sandbase.ai/model/app-store/top-chart
