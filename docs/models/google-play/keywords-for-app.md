# Google Play App Keyword Rankings API: pricing, parameters and code examples

`google-play/keywords-for-app` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fkeywords-for-app#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Get search keyword rankings for an Android application in the Google Play US store using its package name or store URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fkeywords-for-app#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fkeywords-for-app#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/keywords-for-app", "app_id": "com.whatsapp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/keywords-for-app', {'app_id': 'com.whatsapp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/keywords-for-app", {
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
	result, err := c.Run(ctx, "google-play/keywords-for-app", sandbase.Params{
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

Same call via the path form: `POST /v1/api/google-play/keywords-for-app` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_id` | string | yes | The Android package name, such as com.spotify.music, or the app's play.google.com link with ?id=. It is not an Apple numeric ID; anything that is not a package name is rejected before the call runs.  |
| `country` | string |  | Storefront for keywords_for_app. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns keyword rankings for a designated Android app in the Google Play US storefront. Queries require the app package name or its store URL. You can also set an optional limit to restrict the number of ranking rows returned.

### Use cases

- Track search ranking positions for search terms linked to an Android application.
- Audit app store optimization performance for competitor package names in the US market.
- Discover which organic search queries position an application within search results.
- Monitor ranking shifts across top keyword positions over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/keywords-for-app" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "com.whatsapp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | The Android package name, such as com.spotify.music, or the app's play.google.com link with ?id=. It is not an Apple numeric ID; anything that is not a package name is rejected before the call runs. |
| `country` | string | No | Storefront for keywords_for_app. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- The app_id parameter requires an Android package name (such as com.whatsapp) or a play.google.com link with ?id=.
- Only the US storefront is supported; set country to us or leave it blank.
- The limit parameter accepts integers between 1 and 100; values higher than 100 are capped at 100.
- Search result counts are not available for Google Play data.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/keywords-for-app.json`](../../../catalog/models/google-play/keywords-for-app.json) · Store page: https://www.sandbase.ai/model/google-play/keywords-for-app
