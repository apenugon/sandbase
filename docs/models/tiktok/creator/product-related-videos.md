# TikTok Product Related Videos API: pricing, parameters and code examples

`tiktok/creator/product-related-videos` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fcreator%2Fproduct-related-videos#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns videos linked to a specified product alongside interaction metrics like counts for likes, comments, and shares. Supports date-based filtering using product and video identifiers.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Fproduct-related-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Fproduct-related-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**Private session data required.** This request sends an account cookie to the API. Keep real cookies out of saved examples, shell history, chats and issues. Skip this call if you only want to inspect the schema.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/creator/product-related-videos", "cookie": "<cookie>", "item_id": "7350810998023949599", "product_id": "1732108663255959373"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/creator/product-related-videos', {'cookie': '<cookie>', 'item_id': '7350810998023949599', 'product_id': '1732108663255959373'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/creator/product-related-videos", {
  "cookie": "<cookie>",
  "item_id": "7350810998023949599",
  "product_id": "1732108663255959373"
});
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
	result, err := c.Run(ctx, "tiktok/creator/product-related-videos", sandbase.Params{
		"cookie": "<cookie>",
		"item_id": "7350810998023949599",
		"product_id": "1732108663255959373",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/creator/product-related-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `proxy` |  |  | Optional HTTP Proxy Address  |
| `cookie` | string | yes | Cookie string of your own logged-in TikTok Shop creator account (from your browser session on the TikTok Shop / Seller Center site). Sent to the upstream for this request only and never stored by SandBase.  |
| `item_id` | string | yes | Video ID  |
| `product_id` | string | yes | Product ID  |
| `start_date` | string |  | Query Start Date, e.g. '04-01-2025'  |

## Details

Retrieve all videos linked to a specific product by supplying `product_id` and `item_id`. You can also filter results by calendar month using `start_date`.

### Use cases

- Analyze promotional effectiveness across creator videos featuring the same product.
- Monitor engagement metrics such as likes, comments, and shares on sponsored videos.
- Compare performance differences across creator campaigns for a specific item.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/creator/product-related-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cookie": "<YOUR_TIKTOK_SHOP_COOKIE>", "item_id": "7350810998023949599", "product_id": "1732108663255959373"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cookie` | string | Yes | Cookie string of your own logged-in TikTok Shop creator account. Used for this request only and never stored |
| `item_id` | string | Yes | Video ID |
| `product_id` | string | Yes | Product ID |
| `proxy` | string | No | Optional HTTP Proxy Address |
| `start_date` | string | No | Query Start Date, e.g. '04-01-2025' |

### Notes

- Requires `cookie` from your own TikTok Shop creator account. The data returned belongs to that account; this API cannot look up other creators. SandBase forwards the cookie for this synchronous request only and does not store it in call history or logs, so async mode and retries are not supported.
- `start_date` expects a date formatted like '04-01-2025' and defaults to that calendar month.
- Both `product_id` and `item_id` are required to query related video data.
- An optional HTTP proxy can be configured via `proxy`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

---
Machine-readable: [`catalog/models/tiktok/creator/product-related-videos.json`](../../../../catalog/models/tiktok/creator/product-related-videos.json) · Store page: https://www.sandbase.ai/model/tiktok/creator/product-related-videos
