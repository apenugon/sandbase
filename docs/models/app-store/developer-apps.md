# App Store Apps by Developer API: pricing, parameters and code examples

`app-store/developer-apps` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Fdeveloper-apps#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

List all iOS applications associated with a specific developer in a chosen App Store country storefront.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fdeveloper-apps#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fdeveloper-apps#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/developer-apps", "developer_id": "284882218"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/developer-apps', {'developer_id': '284882218'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/developer-apps", {
  "developer_id": "284882218"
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
	result, err := c.Run(ctx, "app-store/developer-apps", sandbase.Params{
		"developer_id": "284882218",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/developer-apps` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | App Store country, a two-letter code such as us (default), jp or de.  |
| `developer_id` | string | yes | Numeric App Store developer ID, such as 284882218, or the developer's apps.apple.com link; search and profile return it.  |

## Details

This endpoint returns the full catalog of applications associated with a single developer account in a specified country. It requires a numeric developer ID or an App Store developer profile URL. Responses contain application details including bundle IDs, ratings, categories, file sizes, and asset URLs.

### Use cases

- Audit the full application portfolio of a competing mobile software publisher.
- Track version numbers and recent modifications across a developer's catalog.
- Aggregate aggregate review counts and average ratings across all apps from one studio.
- Gather bundle identifiers and storefront links for automated mobile application indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/developer-apps" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"developer_id": "284882218"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `developer_id` | string | Yes | Numeric App Store developer ID, such as 284882218, or the developer's apps.apple.com link; search and profile return it. |
| `country` | string | No | App Store country, a two-letter code such as us (default), jp or de. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "developer_apps",
  "count": 17,
  "platform": "app_store",
  "results": [
    {
      "app_id": "284882215",
      "bundle_id": "com.facebook.Facebook",
      "category": "Social Networking",
      "category_id": "6005",
      "content_rating": "12+",
      "country_code": "US",
      "currency": "USD",
      "description": "Where real people propel your curiosity. Whether you’re thrifting gear, showing reels to that group who gets it, or sharing laughs over fun images reimagined...",
      "developer": "Meta Platforms, Inc.",
      "developer_id": "284882218",
      "file_size_bytes": 577501184,
      "formatted_price": "Free",
      "genre_ids": [
        "6005"
      ],
      "genres": [
        "Social Networking"
      ],
      "icon_url": "https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/e5/3b/aa/e53baaed-2cb9-2fea-c17c-44ae9755e437/Icon-Production-0-0-1x_U007epad-0-1-0-sRGB-85-220.png/512...",
      "is_free": true,
      "min_os": "15.1",
      "name": "Facebook",
      "platform": "app_store",
      "price": 0,
      "rank": 1,
      "rating": 4.53,
      "rating_count": 29961056,
      "rating_scale": 5,
      "released_at": "2019-02-05T08:00:00+00:00",
      "screenshot_urls": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ec/d3/9c/ecd39c66-4b07-f453-c811-6513d6e05e8d/1-iOS-Marketplace.png/320x480bb.jpg"
      ],
      "seller_name": "Meta Platforms, Inc.",
      "seller_url": "http://www.facebook.com/mobile",
      "updated_at": "2026-12-17T10:29:28+00:00",
      "url": "https://apps.apple.com/us/app/facebook/id284882215?uo=4",
      "version": "591.0.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].app_id` | The unique numeric identifier assigned to the application by Apple. |
| `results[].bundle_id` | The reverse-domain bundle identifier of the application. |
| `results[].name` | The display name of the application on the App Store. |
| `results[].rating` | The average user rating score calculated on a five-point scale. |
| `results[].rating_count` | The total count of user ratings submitted for the app in the selected storefront. |
| `results[].version` | The current application release version string. |
| `results[].file_size_bytes` | The total download size of the application package in bytes. |
| `results[].screenshot_urls[]` | Direct URLs to application preview screenshots. |

### Notes

- Accepts either a numeric developer ID or a full apps.apple.com developer profile URL.
- Defaults to the United States (us) store if no country code is specified.
- Setting the limit parameter restricts the response length without fetching additional records.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/developer-apps.json`](../../../catalog/models/app-store/developer-apps.json) · Store page: https://www.sandbase.ai/model/app-store/developer-apps
