# Kuaishou User Favorites API: pricing, parameters and code examples

`kuaishou/web/user-collect` · data API · Kuaishou · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/kuaishou.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kuaishou%2Fweb%2Fuser-collect#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieves the list of collected or favorited items for a specified Kuaishou account. Supports pagination through cursor tokens to browse older entries.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fweb%2Fuser-collect#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fweb%2Fuser-collect#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kuaishou/web/user-collect", "user_id": "3795214411"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kuaishou/web/user-collect', {'user_id': '3795214411'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kuaishou/web/user-collect", {
  "user_id": "3795214411"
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
	result, err := c.Run(ctx, "kuaishou/web/user-collect", sandbase.Params{
		"user_id": "3795214411",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kuaishou/web/user-collect` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pcursor` | string |  | 作品游标/Post cursor  |
| `user_id` | string | yes | 用户 ID (eid)/User ID (eid)  |

## Details

Retrieve favorite items for an account by providing `user_id`. Use `pcursor` to navigate across paginated result sets.

### Use cases

- Inspect publicly favorited videos from a specific Kuaishou profile.
- Track content preferences and saved media for audience research.
- Collect favorited video lists for archival and monitoring tasks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kuaishou/web/user-collect" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "3795214411"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | — |
| `pcursor` | string | No | — |

### Notes

- Requires `user_id` to identify the account.
- Pass `pcursor` to paginate through subsequent pages of results.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Kuaishou Web Share Short URL](/apis/kuaishou/web/generate-share-short-url): Returns a shareable short URL for a specified Kuaishou video or photo post.
- [Kuaishou User ID Lookup](/apis/kuaishou/web/get-user-id): Resolves a Kuaishou user ID from a provided user share link.
- [Kuaishou Web Hot List](/apis/kuaishou/web/hot-list-v1): Returns the current trending hot list from Kuaishou Web.

---
Machine-readable: [`catalog/models/kuaishou/web/user-collect.json`](../../../../catalog/models/kuaishou/web/user-collect.json) · Store page: https://www.sandbase.ai/model/kuaishou/web/user-collect
