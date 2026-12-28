# TikTok Creator Account Insights Overview API: pricing, parameters and code examples

`tiktok/creator/account-insights-overview` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fcreator%2Faccount-insights-overview#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieves performance metrics for a TikTok Shop creator account, including revenue, exposure, clicks, and orders for the specified month.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Faccount-insights-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Faccount-insights-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**Private session data required.** This request sends an account cookie to the API. Keep real cookies out of saved examples, shell history, chats and issues. Skip this call if you only want to inspect the schema.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/creator/account-insights-overview", "cookie": "<cookie>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/creator/account-insights-overview', {'cookie': '<cookie>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/creator/account-insights-overview", {
  "cookie": "<cookie>"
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
	result, err := c.Run(ctx, "tiktok/creator/account-insights-overview", sandbase.Params{
		"cookie": "<cookie>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/creator/account-insights-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `proxy` |  |  | Optional HTTP proxy address. Leave empty if not needed.  |
| `cookie` | string | yes | Cookie string of your own logged-in TikTok Shop creator account (from your browser session on the TikTok Shop / Seller Center site). Sent to the upstream for this request only and never stored by SandBase.  |
| `start_date` | string |  | Query start date in 'MM-DD-YYYY' format, e.g. '04-01-2025'  |

## Details

Query aggregate performance insights for a TikTok Shop creator account using the optional `start_date` parameter.

### Use cases

- Review monthly revenue and order counts for a TikTok Shop creator.
- Track exposure and click metrics across creator accounts.
- Analyze monthly creator performance trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/creator/account-insights-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cookie": "<YOUR_TIKTOK_SHOP_COOKIE>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cookie` | string | Yes | Cookie string of your own logged-in TikTok Shop creator account. Used for this request only and never stored |
| `proxy` | string | No | Optional HTTP proxy address. |
| `start_date` | string | No | Query start date in 'MM-DD-YYYY' format, e.g. '04-01-2025' |

### Notes

- Requires `cookie` from your own TikTok Shop creator account. The data returned belongs to that account; this API cannot look up other creators. SandBase forwards the cookie for this synchronous request only and does not store it in call history or logs, so async mode and retries are not supported.
- `start_date` accepts dates in 'MM-DD-YYYY' format and aggregates data across that entire month.
- Use `proxy` to direct requests through a custom HTTP proxy.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

---
Machine-readable: [`catalog/models/tiktok/creator/account-insights-overview.json`](../../../../catalog/models/tiktok/creator/account-insights-overview.json) · Store page: https://www.sandbase.ai/model/tiktok/creator/account-insights-overview
