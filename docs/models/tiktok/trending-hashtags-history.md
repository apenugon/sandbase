# TikTok Trending Hashtag History API: pricing, parameters and code examples

`tiktok/trending-hashtags-history` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Ftrending-hashtags-history#inspect)

**Price:** $0.001209 per run in this example (actual price may vary) · **Modes:** sync

Retrieve historical snapshots of trending TikTok hashtags across countries, industries, and custom date ranges.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Ftrending-hashtags-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Ftrending-hashtags-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/trending-hashtags-history"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/trending-hashtags-history', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/trending-hashtags-history", {});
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
	result, err := c.Run(ctx, "tiktok/trending-hashtags-history", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/trending-hashtags-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Market of the list, default US: AE, AR, AU, BR, CA, CO, DE, EG, ES, FR, GB, ID, IL, IT, JP, KR, MX, MY, PH, SA, SG, TH, TR, TW, US, VN or ZA. Other values return 422.  |
| `end_date` | string |  | Last day to include, YYYY-MM-DD (Beijing date), compared with snapshot_date; that day is included and it cannot be before start_date. Without it, up to today.  |
| `industry` | string |  | Industry of the list, using the same names as trending_hashtags (education, travel, food and so on). Without it, the snapshots of every industry stored for this market and period come back, each row naming its industry.  |
| `page_token` | string |  | Leave empty for the first 50 snapshots; for the next page, pass next_page_token from the previous response with the same other parameters.  |
| `start_date` | string |  | First day to include, YYYY-MM-DD (Beijing date), compared with snapshot_date; that day is included. Without it, from the earliest snapshot. The earliest snapshots are from 2026-12-03, when only 3 were saved; from…  |
| `time_window` | string |  | Period the list covers: 7d (default), 30d or 90d, as in trending_hashtags.  |

## Details

This endpoint returns past snapshots of top-ranking TikTok hashtags along with video counts, view metrics, and daily trend indices. Queries can be filtered by country code, industry category, time window, and date boundaries.

### Use cases

- Track the lifecycle and popularity decline of seasonal hashtags across specific industries.
- Analyze historical engagement metrics like views and video counts for market research.
- Compare regional hashtag performance between different country markets over time.
- Monitor historical ranking shifts for specific topic tags across 7-day, 30-day, or 90-day spans.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/trending-hashtags-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Market of the list, default US: AE, AR, AU, BR, CA, CO, DE, EG, ES, FR, GB, ID, IL, IT, JP, KR, MX, MY, PH, SA, SG, TH, TR, TW, US, VN or ZA. Other values return 422. |
| `end_date` | string | No | Last day to include, YYYY-MM-DD (Beijing date), compared with snapshot_date; that day is included and it cannot be before start_date. Without it, up to today. |
| `industry` | string | No | Industry of the list, using the same names as trending_hashtags (education, travel, food and so on). Without it, the snapshots of every industry stored for this market and period come back, each row naming its industry. |
| `page_token` | string | No | Leave empty for the first 50 snapshots; for the next page, pass next_page_token from the previous response with the same other parameters. |
| `start_date` | string | No | First day to include, YYYY-MM-DD (Beijing date), compared with snapshot_date; that day is included. Without it, from the earliest snapshot. The earliest snapshots are from 2026-12-03, when only 3 were saved; from 2026-12-04 each saved list has one snapshot a day. |
| `time_window` | string | No | Period the list covers: 7d (default), 30d or 90d, as in trending_hashtags. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_hashtags_history",
  "count": 50,
  "next_page_token": "pt1.wS0rzNy7nmN2Iziw1bnU0sDL-CGwgp61loQ2ksdLVC8pInu_uT8pQWp6A90t73O9c9yr4-scPofkfsEQ8Sw9tIg-L4EKtBwriUp8Cxfu_v5sCzz0ROktQ6nsMNcQGSxZnIp69FV-C8ZoHYCCBHGWKFpAa...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tiktok",
  "results": [
    {
      "collected_at": "2026-12-03T13:04:23+00:00",
      "country": "US",
      "hashtag_count": 3,
      "industry": "household",
      "platform": "tiktok",
      "snapshot_date": "2026-12-03",
      "time_window": "7d",
      "top_hashtags": [
        {
          "hashtag_id": "7415820094837948446",
          "hashtag_name": "tiktokshopholidayhaul",
          "platform": "tiktok",
          "rank": 1,
          "trend": [
            {
              "date": "2026-11-25",
              "value": 0
            }
          ],
          "url": "https://www.tiktok.com/tag/tiktokshopholidayhaul",
          "video_count": 72026,
          "view_count": 174885775
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination token required to fetch the next batch of snapshots. |
| `results[].snapshot_date` | The date when the snapshot was recorded, formatted as YYYY-MM-DD. |
| `results[].industry` | The industry category for the snapshot entries. |
| `results[].country` | The two-letter country code representing the regional market. |
| `results[].top_hashtags[].hashtag_name` | The name of the hashtag. |
| `results[].top_hashtags[].rank` | The leaderboard rank position of the hashtag for that snapshot. |
| `results[].top_hashtags[].view_count` | The total view count accumulated by videos using the hashtag. |
| `results[].top_hashtags[].video_count` | The total count of videos associated with the hashtag. |
| `results[].top_hashtags[].trend[].value` | The relative trend index score on a specific date within the trend window. |

### Notes

- Dates must follow the YYYY-MM-DD format based on Beijing time.
- Each page provides up to 50 snapshots, paginated using next_page_token.
- The country field strictly requires an allowed two-letter market code; other values return an HTTP 422 error.
- Valid time_window options are limited to 7d, 30d, and 90d.

### Pricing

$0.001209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok/trending-hashtags-history.json`](../../../catalog/models/tiktok/trending-hashtags-history.json) · Store page: https://www.sandbase.ai/model/tiktok/trending-hashtags-history
