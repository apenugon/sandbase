# Google Play App Competitors API: pricing, parameters and code examples

`google-play/competitors` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fcompetitors#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

List competitor application package IDs and keyword overlap metrics for a specified Android app in the US Google Play store.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fcompetitors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fcompetitors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/competitors", "app_id": "com.whatsapp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/competitors', {'app_id': 'com.whatsapp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/competitors", {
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
	result, err := c.Run(ctx, "google-play/competitors", sandbase.Params{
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

Same call via the path form: `POST /v1/api/google-play/competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_id` | string | yes | The Android package name of the app whose competitors you want, such as com.spotify.music, or its play.google.com link with ?id=. An Apple numeric ID or anything else that is not a package name is rejected before the…  |
| `country` | string |  | Storefront for competitors. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns competitor package identifiers and keyword overlap scores for an app on Google Play. It requires an Android package name or a Play Store URL and targets the United States storefront. Responses contain package IDs and overlap scores rather than app titles.

### Use cases

- Identify competing Android apps based on shared search keywords in the US store.
- Track search keyword overlap metrics against competing package identifiers.
- Benchmark keyword commonality between target apps and market rivals.
- Collect competitor package IDs to feed into automated app store intelligence pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/competitors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "com.whatsapp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | The Android package name of the app whose competitors you want, such as com.spotify.music, or its play.google.com link with ?id=. An Apple numeric ID or anything else that is not a package name is rejected before the call runs. |
| `country` | string | No | Storefront for competitors. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Accepts a standard Android package name like com.whatsapp or a full play.google.com URL containing the id parameter.
- Coverage is limited strictly to the US storefront; omit the country parameter or pass us.
- The limit parameter accepts an integer from 1 to 100, and larger values are automatically capped at 100.
- Results contain package IDs and keyword metrics rather than app display names.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/competitors.json`](../../../catalog/models/google-play/competitors.json) · Store page: https://www.sandbase.ai/model/google-play/competitors
