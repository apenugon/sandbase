# TikTok Keyword Search Deep Link API: pricing, parameters and code examples

`tiktok/app-v3/open-app-to-keyword-search` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fapp-v3%2Fopen-app-to-keyword-search#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns a TikTok share link that directs users to search results for a specified keyword inside the TikTok mobile application.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fopen-app-to-keyword-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fopen-app-to-keyword-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/app-v3/open-app-to-keyword-search", "keyword": "openai"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/app-v3/open-app-to-keyword-search', {'keyword': 'openai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/app-v3/open-app-to-keyword-search", {
  "keyword": "openai"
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
	result, err := c.Run(ctx, "tiktok/app-v3/open-app-to-keyword-search", sandbase.Params{
		"keyword": "openai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/app-v3/open-app-to-keyword-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Keyword  |

## Details

Returns a TikTok short share link that opens the search results for a keyword in the TikTok mobile app. It needs one input: the `keyword` to search for.

### Use cases

- Put a TikTok search link behind a button in a marketing email so readers land on results for your campaign keyword.
- Add a QR code or link on a product page that opens TikTok results for a brand name.
- Build a list of tappable topic links in a web app that send mobile users straight into TikTok search.
- Share a keyword search link in a chat or social post without asking people to type the query.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/app-v3/open-app-to-keyword-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "openai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "keyword": "openai",
  "short_url": "https://www.tiktok.com/t/ZP9ytc66mBWv8-IYMhN/",
  "status": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `keyword` | The keyword you sent. The response echoes it back so you can match the link to the request. |
| `short_url` | The TikTok share link for the keyword search. Opening it on a phone with the app installed should lead to the search results for that keyword. |
| `status` | Status code of the result. The value `0` appears in this successful response. |

### Notes

- Send the search text in the `keyword` parameter. It is the only required input.
- Each call returns a new `short_url` value, so store the link if you want to reuse it.
- To get the search results as data instead of a link, call [TikTok Search](/apis/tiktok/app-v3/general-search-result) or [TikTok Video Keyword Search](/apis/tiktok/app-v3/video-search-result).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok LIVE Status](/apis/tiktok/app-v3/check-live-room-online): Check whether a TikTok LIVE room is currently live by room ID.
- [TikTok Room Online Status Batch](/apis/tiktok/app-v3/check-live-room-online-batch): Returns the online availability status for multiple TikTok broadcast rooms in a single request.
- [TikTok Content Translation](/apis/tiktok/app-v3/content-translate): Translates provided text content into a designated target language.

---
Machine-readable: [`catalog/models/tiktok/app-v3/open-app-to-keyword-search.json`](../../../../catalog/models/tiktok/app-v3/open-app-to-keyword-search.json) · Store page: https://www.sandbase.ai/model/tiktok/app-v3/open-app-to-keyword-search
