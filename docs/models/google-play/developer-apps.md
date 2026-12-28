# Google Play Developer Apps API: pricing, parameters and code examples

`google-play/developer-apps` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fdeveloper-apps#inspect)

**Price:** $0.003583 per run in this example (actual price may vary) · **Modes:** sync

List all Google Play applications released by a specific developer using their numeric developer ID or exact store name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fdeveloper-apps#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fdeveloper-apps#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/developer-apps", "developer_id": "5700313618786177705"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/developer-apps', {'developer_id': '5700313618786177705'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/developer-apps", {
  "developer_id": "5700313618786177705"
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
	result, err := c.Run(ctx, "google-play/developer-apps", sandbase.Params{
		"developer_id": "5700313618786177705",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/developer-apps` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |
| `page_token` | string |  | Pagination token: pass back next_page_token from the previous response to get the next page; omit it for the first page. Keep every other parameter unchanged. Tokens last 24 hours and each page is one call.  |
| `developer_id` | string |  | A developer's numeric ID (the developer_id from profile, such as 5700313618786177705) or a developer page link. Give either this or developer_name, not both.  |
| `developer_name` | string |  | The developer name exactly as the store shows it, such as Google LLC. Give either this or developer_id; the numeric ID is more reliable, and the two lookups can return somewhat different lists.  |

## Details

This API retrieves a catalog of Google Play applications associated with a specific publisher. Queries require either a numeric developer ID or an exact developer name. Each entry includes metadata such as package IDs, store URLs, ratings, install counts, and pricing information.

### Use cases

- Audit the complete portfolio of applications released by a competing publisher.
- Monitor install volume and review scores across all tools managed by a single studio.
- Track new software catalog additions from specific Android publishers over time.
- Verify store metadata, categories, and ratings for internal developer accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/developer-apps" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"developer_id": "5700313618786177705"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's nationality. For reviews it does not change which reviews come back: reviews vary only with language, so us and gb return the same reviews for the same language. To compare reviews across markets, change language, not only country. Any two-letter ISO 3166-1 country code is accepted. |
| `developer_id` | string | No | A developer's numeric ID (the developer_id from profile, such as 5700313618786177705) or a developer page link. Give either this or developer_name, not both. |
| `developer_name` | string | No | The developer name exactly as the store shows it, such as Google LLC. Give either this or developer_id; the numeric ID is more reliable, and the two lookups can return somewhat different lists. |
| `language` | string | No | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language. |
| `page_token` | string | No | Pagination token: pass back next_page_token from the previous response to get the next page; omit it for the first page. Keep every other parameter unchanged. Tokens last 24 hours and each page is one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "developer_apps",
  "count": 50,
  "next_page_token": "pt1.Ixl34AanqZZhZkcVsD2Vq5p1pd1pTnFL-G5I-Xs9-Qx_thZ8ks3s76cMvz1eJmSP-TWTiHqeUxLIqDcDqNExBRAyrGusDXDZfZXsQ1iOjo8GLGHnrYJPC4PZAB_aVOsTlZrzGl2dCE-deRr9t_d2xhWbP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_play",
  "results": [
    {
      "app_id": "com.google.android.youtube",
      "category": "Video Players & Editors",
      "collected_at": "2026-12-27T14:51:43+00:00",
      "content_rating": "Teen",
      "currency": "USD",
      "description": "Get the official YouTube app on Android phones and tablets. See what the world is watching -- from the hottest music videos to what’s popular in gaming, fash...",
      "developer": "Google LLC",
      "developer_id": "5700313618786177705",
      "icon_url": "https://play-lh.googleusercontent.com/QNmuZQc9I6Zbe3mWnSr0hycnENqGFCI5p3yE29Hkxtf22T0IWS6zTrpxULLyyjWpB7ONAXDsDQXnXcVWokl3eg",
      "installs": "10,000,000,000+",
      "is_free": true,
      "min_installs": 10000000000,
      "name": "YouTube",
      "platform": "google_play",
      "price": 0,
      "rank": 1,
      "score": 3.8056738,
      "url": "https://play.google.com/store/apps/details?id=com.google.android.youtube"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of application records returned in the current response page. |
| `next_page_token` | The cursor string to pass into the next request to fetch subsequent entries. |
| `pagination.has_more` | A boolean indicating whether additional pages of applications exist. |
| `results[].app_id` | The unique Android package name identifying the application. |
| `results[].name` | The title of the application as displayed on the Google Play store. |
| `results[].score` | The average user rating score on a five-point scale. |
| `results[].installs` | The formatted text representation of the download range shown on the store. |
| `results[].min_installs` | The lower bound integer value for the total number of installations. |
| `results[].is_free` | A boolean indicating if the app is available without an upfront price. |
| `results[].content_rating` | The maturity and age guidance rating assigned to the application. |

### Notes

- Provide either developer_id or developer_name in the query, but do not supply both.
- First pages return up to 50 items when searching by developer_id and up to 20 when using developer_name, while later pages return up to 100 items.
- To retrieve subsequent pages, pass next_page_token into page_token while keeping all other parameters unchanged.
- Developers with no live applications return an empty results list.

### Pricing

$0.003583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/developer-apps.json`](../../../catalog/models/google-play/developer-apps.json) · Store page: https://www.sandbase.ai/model/google-play/developer-apps
