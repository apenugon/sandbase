# Google Play Similar Apps API: pricing, parameters and code examples

`google-play/similar-apps` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fsimilar-apps#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

List applications that Google Play suggests as similar to a given Android app package.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fsimilar-apps#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fsimilar-apps#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/similar-apps", "app_id": "com.whatsapp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/similar-apps', {'app_id': 'com.whatsapp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/similar-apps", {
  "app_id": "com.whatsapp"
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
	result, err := c.Run(ctx, "google-play/similar-apps", sandbase.Params{
		"app_id": "com.whatsapp",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/similar-apps` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `app_id` | string | yes | The Android package name from the ?id= value of a Play Store URL, such as com.example.app. It is not an Apple App Store numeric ID. Pass the package name, not the full Play URL.  |
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |
| `page_token` | string |  | Pagination token: pass back next_page_token from the previous response to get the next page; omit it for the first page. Keep every other parameter unchanged. Tokens last 24 hours and each page is one call.  |

## Details

This endpoint returns the list of similar applications shown on a target app's Google Play store listing. It requires an Android package name and supports optional country and language filtering. Results include up to 50 apps per page ordered by store relevance.

### Use cases

- Identify direct store competitors displayed on an application's listing page.
- Monitor shifts in algorithmic recommendations across different country storefronts.
- Benchmark review scores and install tiers against closely related apps.
- Discover market alternatives within specific app categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/similar-apps" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "com.whatsapp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | The Android package name from the ?id= value of a Play Store URL, such as com.example.app. It is not an Apple App Store numeric ID. Pass the package name, not the full Play URL. |
| `country` | string | No | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's nationality. For reviews it does not change which reviews come back: reviews vary only with language, so us and gb return the same reviews for the same language. To compare reviews across markets, change language, not only country. Any two-letter ISO 3166-1 country code is accepted. |
| `language` | string | No | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language. |
| `page_token` | string | No | Pagination token: pass back next_page_token from the previous response to get the next page; omit it for the first page. Keep every other parameter unchanged. Tokens last 24 hours and each page is one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "similar_apps",
  "count": 50,
  "next_page_token": "pt1.9NgP2Haow-PLwcaux6rFfiFhmyBB9Yck1jOE6InHZ988QBpr55O3eXrUJrhsc9ACNmjc-vDsDC_hiLdq7bTEDVM-NoOEmhGFkeajxyXvCx3k8jCAlBpY90BmHubl5UmkMMkFuYYfkN-f2Qs3HqMz2LvVm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_play",
  "results": [
    {
      "app_id": "com.facebook.katana",
      "category": "Social",
      "collected_at": "2026-12-27T14:51:43+00:00",
      "content_rating": "Teen",
      "currency": "USD",
      "description": "Where real people propel your curiosity. Whether you’re thrifting gear, showing reels to that group who gets it, or sharing laughs over fun images reimagined...",
      "developer": "Meta Platforms, Inc.",
      "icon_url": "https://play-lh.googleusercontent.com/12KEJDhgk6oyE1VgmfCuFzFrQripZ_endElbvEhU1rZawQgV3RI-v3II8fDslI1sdC_WKBkmtxS3jxuIihk33Q",
      "installs": "10,000,000,000+",
      "is_free": true,
      "min_installs": 10000000000,
      "name": "Facebook",
      "platform": "google_play",
      "price": 0,
      "rank": 1,
      "score": 4.562788,
      "url": "https://play.google.com/store/apps/details?id=com.facebook.katana"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].app_id` | The Android package identifier of the suggested app. |
| `results[].name` | The display name of the suggested app. |
| `results[].developer` | The name of the app developer or publisher. |
| `results[].rank` | The position of the app in the recommendation list starting from 1. |
| `results[].score` | The average star rating out of 5. |
| `results[].installs` | The formatted install range displayed on Google Play. |
| `results[].min_installs` | The numerical lower bound of total installs. |
| `results[].category` | The primary store category assigned to the app. |
| `next_page_token` | The token to provide as page_token to retrieve the next page of results. |

### Notes

- Provide the Android package name in app_id rather than a full URL or numeric store identifier.
- Pass next_page_token into page_token to fetch additional pages while keeping all other query parameters unchanged.
- If an app has no suggestions on Google Play, the results array will be empty.
- The country parameter defaults to us and language defaults to en.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/similar-apps.json`](../../../catalog/models/google-play/similar-apps.json) · Store page: https://www.sandbase.ai/model/google-play/similar-apps
