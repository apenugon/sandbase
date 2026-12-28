# TikTok Ad Query Suggestions API: pricing, parameters and code examples

`tiktok/ads/query-suggestions` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fads%2Fquery-suggestions#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns popular or keyword-based ad search suggestions across TikTok. Filter results by target country code, scenario type, and an optional query string.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fquery-suggestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fquery-suggestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/ads/query-suggestions"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/ads/query-suggestions', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/ads/query-suggestions", {});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tiktok/ads/query-suggestions", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/ads/query-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | integer |  | Number of suggestions to return, default 50  |
| `query` | string |  | Input keyword (optional), returns suggestions based on input; popular ones if omitted  |
| `scenario` | integer |  | Scenario type, default 1  |
| `country_code` | string |  | Country code, default US  |

## Details

Retrieves search query recommendations for ad discovery, using optional filters such as `query`, `country_code`, and `scenario`.

### Use cases

- Discover trending keywords for ad campaign targeting.
- Generate keyword autocomplete suggestions for search inputs.
- Identify regional creative themes based on country-specific queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/ads/query-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | integer | No | Number of suggestions to return, default 50 |
| `query` | string | No | Input keyword (optional), returns suggestions based on input; popular ones if omitted |
| `scenario` | integer | No | Scenario type, default 1 |
| `country_code` | string | No | Country code, default US |

### Notes

- If `query` is omitted, the endpoint returns general popular suggestions.
- `country_code` defaults to US.
- `count` defaults to 50 suggestions per call.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok Ad Interactive Analysis](/apis/tiktok/ads/ad-interactive-analysis): Returns audience retention and interaction analytics across video timestamps for a specified ad creative.
- [TikTok Ad Keyframe Analysis](/apis/tiktok/ads/ad-keyframe-analysis): Returns keyframe performance metrics across video ad timestamps for a specified material ID, including retention and conversion figures.
- [TikTok Ad Material Percentile Rankings](/apis/tiktok/ads/ad-percentile): Returns ad performance percentile rankings within the industry for a specific ad material.

---
Machine-readable: [`catalog/models/tiktok/ads/query-suggestions.json`](../../../../catalog/models/tiktok/ads/query-suggestions.json) · Store page: https://www.sandbase.ai/model/tiktok/ads/query-suggestions
