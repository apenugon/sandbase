# TikTok Ads Library Ad Details API: pricing, parameters and code examples

`tiktok-ads-library/ad-details` · data API · TikTok Ads Library · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok-ads-library.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok-ads-library%2Fad-details#inspect)

**Price:** $0.03 per call · **Modes:** sync

Get detailed information about a specific ad including advertiser info, targeting (location, age, gender), and creative assets.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok-ads-library%2Fad-details#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok-ads-library%2Fad-details#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok-ads-library/ad-details", "ad_id": "1880398616261842"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok-ads-library/ad-details', {'ad_id': '1880398616261842'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok-ads-library/ad-details", {
  "ad_id": "1880398616261842"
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
	result, err := c.Run(ctx, "tiktok-ads-library/ad-details", sandbase.Params{
		"ad_id": "1880398616261842",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok-ads-library/ad-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lang` | string |  | Language code for the response (e.g. 'en-US', 'fr-FR', 'de-DE') one of: `en-US`, `fr-FR`, `de-DE`; default `"en-US"` |
| `ad_id` | string | yes | The ad ID (from search_ads results, e.g. '1867460299162625')  |

## Details

Get detailed information about a specific ad including advertiser info, targeting (location, age, gender), and creative assets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "tiktok-ads-library/ad-details", "ad_id": "1880398616261842"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ad_id` | string | Yes | The ad ID (from search_ads results, e.g. '1867460299162625') |
| `lang` | string | No | Language code for the response (e.g. 'en-US', 'fr-FR', 'de-DE') One of: `en-US`, `fr-FR`, `de-DE`. |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok-ads-library/ad-details.json`](../../../catalog/models/tiktok-ads-library/ad-details.json) · Store page: https://www.sandbase.ai/model/tiktok-ads-library/ad-details
