# Lemon8 User ID from Share Link API: pricing, parameters and code examples

`lemon8/app/user-id` · data API · Lemon8 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lemon8.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemon8%2Fapp%2Fuser-id#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns a Lemon8 user ID extracted from a user profile share link. Input supports long or short sharing URLs copied from the web or app.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemon8%2Fapp%2Fuser-id#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemon8%2Fapp%2Fuser-id#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemon8/app/user-id", "share_text": "https://www.lemon8-app.com/lemon8cars?region=us"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemon8/app/user-id', {'share_text': 'https://www.lemon8-app.com/lemon8cars?region=us'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemon8/app/user-id", {
  "share_text": "https://www.lemon8-app.com/lemon8cars?region=us"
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
	result, err := c.Run(ctx, "lemon8/app/user-id", sandbase.Params{
		"share_text": "https://www.lemon8-app.com/lemon8cars?region=us",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemon8/app/user-id` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `share_text` | string | yes | Share link, supports long links and short links, can be obtained and copied from the share button on the web and APP.  |

## Details

Look up a Lemon8 account identifier using the `share_text` parameter. This endpoint resolves shared profile links into the underlying user ID.

### Use cases

- Resolve shared Lemon8 profile URLs into stable user identifiers.
- Map user links copied from the Lemon8 mobile app to user IDs.
- Automate profile identification from Lemon8 web share links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemon8/app/user-id" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"share_text": "https://www.lemon8-app.com/lemon8cars?region=us"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `share_text` | string | Yes | Share link, supports long links and short links, can be obtained and copied from the share button on the web and APP. |

### Notes

- The `share_text` parameter accepts both long links and short links copied from the Lemon8 app or web interface.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Lemon8 Discover Page Banners](/apis/lemon8/app/discover-banners): Returns the current promotional and featured banners displayed on the Lemon8 discover page.
- [Lemon8 Discover Page Content](/apis/lemon8/app/discover-tab): Returns the main content featured on the Lemon8 discover tab.
- [Lemon8 Discover Editor Picks](/apis/lemon8/app/discover-tab-information-tabs): Returns the Editor's Picks and discover tab information from the Lemon8 mobile app.

---
Machine-readable: [`catalog/models/lemon8/app/user-id.json`](../../../../catalog/models/lemon8/app/user-id.json) · Store page: https://www.sandbase.ai/model/lemon8/app/user-id
