# App Store Top Chart Rankings API: pricing, parameters and code examples

`app-store/top-charts` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Ftop-charts#inspect)

**Price:** $0.01 per call · **Modes:** sync

List top free and premium app rankings from the Apple App Store based on country, platform, and category. Filter results by specific device types, category codes, or age brackets.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Ftop-charts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Ftop-charts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/top-charts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/top-charts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/top-charts", {});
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
	result, err := c.Run(ctx, "app-store/top-charts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/top-charts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `age` | string |  | Parameter defines the age band of the Kids chart. Available options: 0 - All kids 10000 - Ages 5 & under 10001 - Ages 6-8 10002 - Ages 9-11 **Parameter can only be used when category_id is 36.**  |
| `chart` | string |  | Parameter defines the chart to get. It defaults to top-free. Available options: top-free - Top free (default) top-paid - Top paid  |
| `country` | string |  | Parameter defines the country of the App Store to get the chart from. It's a two-letter country code (e.g., us (default) for the United States, gb for the United Kingdom, or fr for France). Head to the [Apple…  |
| `platform` | string |  | Parameter defines the device platform of the chart. It defaults to iphone. Available options: iphone - iPhone (default) ipad - iPad mac - Mac vision - Apple Vision Pro watch - Apple Watch tv - Apple TV  |
| `category_id` | string |  | Parameter defines the category of the chart. It defaults to 36 for all apps (e.g., 6016 for Entertainment, 6014 for Games, or 7001 for Action games). Head to the [Apple Categories](https://serpapi.com/apple-categories)…  |

## Details

This endpoint returns ranked lists of applications from the Apple App Store, including developer names, ratings, review counts, and bundle identifiers. Queries accept options for chart types, hardware platforms, regional store codes, and category IDs. An age parameter filters charts dedicated to children when querying all categories.

### Use cases

- Monitor App Store rank fluctuations for competitor titles across various international regions.
- Identify trending applications on hardware devices such as Apple Watch or Apple TV.
- Track leading titles in specific app genres such as games or entertainment.
- Assess rankings for children's software across designated age brackets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/top-charts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chart` | string | No | Parameter defines the chart to get. It defaults to top-free. Available options: top-free - Top free (default) top-paid - Top paid |
| `country` | string | No | Parameter defines the country of the App Store to get the chart from. It's a two-letter country code (e.g., us (default) for the United States, gb for the United Kingdom, or fr for France). Head to the [Apple Regions](https://serpapi.com/apple-regions) page for a full list of supported Apple regions. |
| `platform` | string | No | Parameter defines the device platform of the chart. It defaults to iphone. Available options: iphone - iPhone (default) ipad - iPad mac - Mac vision - Apple Vision Pro watch - Apple Watch tv - Apple TV |
| `category_id` | string | No | Parameter defines the category of the chart. It defaults to 36 for all apps (e.g., 6016 for Entertainment, 6014 for Games, or 7001 for Action games). Head to the [Apple Categories](https://serpapi.com/apple-categories) page for a full list of supported Apple categories. |
| `age` | string | No | Parameter defines the age band of the Kids chart. Available options: 0 - All kids 10000 - Ages 5 & under 10001 - Ages 6-8 10002 - Ages 9-11 **Parameter can only be used when category_id is 36.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "search_metadata": {
    "apple_top_charts_url": "https://apps.apple.com/us/iphone/charts/36?chart=top-free",
    "created_at": "2026-12-27 18:30:12 UTC",
    "id": "6b315934f89c97fa1a1d8b9b",
    "json_endpoint": "https://serpapi.com/searches/rPizPaYkL9j3ihTbNJWiDp896XJQsnp87xUK9MRQzRs/6b315934f89c97fa1a1d8b9b.json",
    "markdown_endpoint": "https://serpapi.com/searches/rPizPaYkL9j3ihTbNJWiDp896XJQsnp87xUK9MRQzRs/6b315934f89c97fa1a1d8b9b.md",
    "prettify_html_file": "https://serpapi.com/searches/rPizPaYkL9j3ihTbNJWiDp896XJQsnp87xUK9MRQzRs/6b315934f89c97fa1a1d8b9b.prettify",
    "processed_at": "2026-12-27 18:30:12 UTC",
    "raw_html_file": "https://serpapi.com/searches/rPizPaYkL9j3ihTbNJWiDp896XJQsnp87xUK9MRQzRs/6b315934f89c97fa1a1d8b9b.html",
    "status": "Success",
    "total_time_taken": 0.05
  },
  "search_parameters": {
    "category_id": "36",
    "chart": "top-free",
    "country": "us",
    "engine": "apple_top_charts",
    "platform": "iphone"
  },
  "top_charts": [
    {
      "age_rating": "13+",
      "bundle_id": "com.fireapps.marquis.YapExperience",
      "developer": {
        "name": "Fire Apps Ltd"
      },
      "id": 6753807741,
      "link": "https://apps.apple.com/us/app/frenzy-friends-only/id6753807741",
      "logo": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/8c/23/10/8c2310d3-525e-eb9e-078d-133eb2ba93cc/AppIcon-0-0-1x_U007ephone-0-1-0-0-85-220.png/1024x1024Ico...",
      "rating": 4.8,
      "rating_count": "40K",
      "reviews": 40000,
      "serpapi_product_link": "https://serpapi.com/search.json?country=us&engine=apple_product&product_id=6753807741",
      "serpapi_reviews_link": "https://serpapi.com/search.json?country=us&engine=apple_reviews&product_id=6753807741",
      "snippet": "pics, scrapbook, pets for bffs",
      "title": "frenzy - friends only"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `top_charts[]` | List of ranked applications matching the query filters. |
| `top_charts[].title` | Name of the application. |
| `top_charts[].id` | Unique numeric identifier assigned to the application by Apple. |
| `top_charts[].bundle_id` | Bundle identifier string of the app. |
| `top_charts[].developer.name` | Name of the developer or organization. |
| `top_charts[].rating` | Average user rating score out of five stars. |
| `top_charts[].reviews` | Total count of user ratings submitted for the app. |
| `top_charts[].age_rating` | Content age rating assigned to the app. |
| `top_charts[].snippet` | Short promotional tagline or summary describing the app. |

### Notes

- The country parameter requires a standard two-letter regional code such as us or gb.
- The age parameter functions only when category_id is set to 36.
- Supported platform values include iphone, ipad, mac, vision, watch, and tv.
- The chart parameter defaults to top-free when omitted.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/top-charts.json`](../../../catalog/models/app-store/top-charts.json) · Store page: https://www.sandbase.ai/model/app-store/top-charts
