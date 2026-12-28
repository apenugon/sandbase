# TikTok Creator Video List Analytics API: pricing, parameters and code examples

`tiktok/creator/video-list-analytics` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fcreator%2Fvideo-list-analytics#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns video records and performance metrics for a TikTok Shop creator within a specific date range. Supports pagination and custom sorting rules.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Fvideo-list-analytics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fcreator%2Fvideo-list-analytics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**Private session data required.** This request sends an account cookie to the API. Keep real cookies out of saved examples, shell history, chats and issues. Skip this call if you only want to inspect the schema.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/creator/video-list-analytics", "cookie": "<cookie>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/creator/video-list-analytics', {'cookie': '<cookie>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/creator/video-list-analytics", {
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
	result, err := c.Run(ctx, "tiktok/creator/video-list-analytics", sandbase.Params{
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

Same call via the path form: `POST /v1/api/tiktok/creator/video-list-analytics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page number, default is the first page `0`  |
| `proxy` |  |  | Optional HTTP proxy address, can be omitted if not used  |
| `rules` | string |  | List sorting rule. Default VIDEO_LIST_PUBLISH_TIME (sorted by publish time)  |
| `cookie` | string | yes | Cookie string of your own logged-in TikTok Shop creator account (from your browser session on the TikTok Shop / Seller Center site). Sent to the upstream for this request only and never stored by SandBase.  |
| `start_date` | string |  | Query start date, formatted as 'MM-DD-YYYY', e.g., '04-01-2025'  |

## Details

Returns a paginated list of videos and performance metrics for a creator account starting from `start_date`. Configure sorting criteria using the `rules` parameter.

### Use cases

- Review creator video performance metrics across specific date ranges.
- Track content metrics over time using paginated query results.
- Sort creator video lists by posting time or other supported ordering rules.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/creator/video-list-analytics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cookie": "<YOUR_TIKTOK_SHOP_COOKIE>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cookie` | string | Yes | Cookie string of your own logged-in TikTok Shop creator account. Used for this request only and never stored |
| `page` | integer | No | Page number, default is the first page `0` |
| `proxy` | string | No | Optional HTTP proxy address, can be omitted if not used |
| `rules` | string | No | List sorting rule. |
| `start_date` | string | No | Query start date, formatted as 'MM-DD-YYYY', e.g., '04-01-2025' |

### Notes

- Requires `cookie` from your own TikTok Shop creator account. The data returned belongs to that account; this API cannot look up other creators. SandBase forwards the cookie for this synchronous request only and does not store it in call history or logs, so async mode and retries are not supported.
- Set `page` to step through results, defaulting to `0`.
- Format `start_date` as 'MM-DD-YYYY'.
- Sort results using `rules`, which defaults to `VIDEO_LIST_PUBLISH_TIME`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

---
Machine-readable: [`catalog/models/tiktok/creator/video-list-analytics.json`](../../../../catalog/models/tiktok/creator/video-list-analytics.json) · Store page: https://www.sandbase.ai/model/tiktok/creator/video-list-analytics
