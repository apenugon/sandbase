# WeChat MP Mini Program Search API: pricing, parameters and code examples

`wechat-mp/mini-program-search` · data API · WeChat MP · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wechat-mp.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wechat-mp%2Fmini-program-search#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Search for WeChat Mini Programs matching a given keyword query. Returns mini program listings up to a specified limit.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.008334 |
| limit=30 | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334 * Math.ceil(Math.min(30.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Fmini-program-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Fmini-program-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wechat-mp/mini-program-search", "keyword": "科技"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wechat-mp/mini-program-search', {'keyword': '科技'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wechat-mp/mini-program-search", {
  "keyword": "科技"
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
	result, err := c.Run(ctx, "wechat-mp/mini-program-search", sandbase.Params{
		"keyword": "科技",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wechat-mp/mini-program-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. default `30`; range 1–30 |
| `keyword` | string | yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions…  |

## Details

This API searches the WeChat ecosystem for Mini Programs matching a target keyword. It returns public Mini Program listings based on search relevance. Requests require a search keyword and accept an optional row limit.

### Use cases

- Discover competitor Mini Programs active within a target industry.
- Monitor brand representation and official Mini Program names on WeChat.
- Aggregate WeChat Mini Program directories for third-party discovery platforms.
- Perform market research on ecosystem adoption for specific product categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wechat-mp/mini-program-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "科技"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions (search_suggestions), and trend indices (wechat_index). It does not search personal WeChat chats. |
| `limit` | integer | No | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. |

### Notes

- The keyword parameter defines the search query and does not query private chats.
- The limit parameter accepts an integer between 1 and 30, defaulting to 30.
- If no Mini Programs match the search term, an empty result set is returned.

### Pricing

$0.008334 per block of 30 rows: the default 30 rows cost $0.008334, up to 30 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wechat-mp/mini-program-search.json`](../../../catalog/models/wechat-mp/mini-program-search.json) · Store page: https://www.sandbase.ai/model/wechat-mp/mini-program-search
