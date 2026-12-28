# Lemon8 Discover Page Content API: pricing, parameters and code examples

`lemon8/app/discover-tab` · data API · Lemon8 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lemon8.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemon8%2Fapp%2Fdiscover-tab#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns the main content featured on the Lemon8 discover tab. Retrieve trending recommendations and highlighted posts directly from the app feed.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemon8%2Fapp%2Fdiscover-tab#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemon8%2Fapp%2Fdiscover-tab#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemon8/app/discover-tab"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemon8/app/discover-tab', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemon8/app/discover-tab", {});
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
	result, err := c.Run(ctx, "lemon8/app/discover-tab", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemon8/app/discover-tab` with the body above minus `model`.

## Details

Returns the content featured on the Lemon8 discover tab as a list in `data`, plus paging flags and impression IDs. It needs no input parameters.

### Use cases

- Pull the current discover feed to see which posts Lemon8 recommends.
- Check the discover tab on a schedule to track which featured content appears over time.
- Collect post entries from the feed, then look up each one with a post details call.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemon8/app/discover-tab" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [],
  "has_more": false,
  "impr_id": "0",
  "session_impr_id": "0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | List of featured discover tab items. The sample response returns an empty list, so check its length before reading items. |
| `has_more` | Boolean flag that shows whether more items are available after this response. It is `false` in the sample response. |
| `impr_id` | Impression ID string for this response. The sample value is `"0"`. |
| `session_impr_id` | Impression ID string for the session. The sample value is `"0"`. |

### Notes

- The request body is an empty object: send `{}`.
- The `data` list can come back empty, so handle that case in your code.
- To get full details for a post found in the feed, call [Lemon8 Post Details](/apis/lemon8/app/post-detail).
- For promotional banners on the same page, use [Lemon8 Discover Page Banners](/apis/lemon8/app/discover-banners).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Lemon8 Discover Page Banners](/apis/lemon8/app/discover-banners): Returns the current promotional and featured banners displayed on the Lemon8 discover page.
- [Lemon8 Discover Editor Picks](/apis/lemon8/app/discover-tab-information-tabs): Returns the Editor's Picks and discover tab information from the Lemon8 mobile app.
- [Lemon8 Hot Search Keywords](/apis/lemon8/app/hot-search-keywords): Returns trending search keywords and topics currently popular on Lemon8.

---
Machine-readable: [`catalog/models/lemon8/app/discover-tab.json`](../../../../catalog/models/lemon8/app/discover-tab.json) · Store page: https://www.sandbase.ai/model/lemon8/app/discover-tab
