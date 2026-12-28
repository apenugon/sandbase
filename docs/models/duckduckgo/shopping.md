# DuckDuckGo Shopping API: pricing, parameters and code examples

`duckduckgo/shopping` · data API · DuckDuckGo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/duckduckgo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=duckduckgo%2Fshopping#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search DuckDuckGo Shopping by keyword and get product listings with title, price, merchant, rating and link, by region.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=duckduckgo%2Fshopping#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=duckduckgo%2Fshopping#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "duckduckgo/shopping", "q": "airpods"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('duckduckgo/shopping', {'q': 'airpods'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("duckduckgo/shopping", {
  "q": "airpods"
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
	result, err := c.Run(ctx, "duckduckgo/shopping", sandbase.Params{
		"q": "airpods",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/duckduckgo/shopping` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular DuckDuckGo Shopping search. Parameter length can not exceed 500 characters.  |
| `kl` | string |  | Parameter defines the region to use for the DuckDuckGo Shopping search. It sets the stores, the language, and the currency of the products. Region code examples: `us-en` (default) for the United States, `uk-en` for…  |
| `filters` | string |  | Parameter defines the filters to apply, like a brand, a price range, or a store. You can find its value in `filters` of the results: each option has a `value`. To combine filters, apply them one at a time, like on…  |
| `sort_by` | string |  | Parameter defines the sorting order of the results. It defaults to DuckDuckGo's featured order. Available options: `1` - Price: low to high `2` - Price: high to low  |
| `json_restrictor` | string |  | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details.  |
| `next_page_token` | string |  | Parameter defines the next page token. It is used for retrieving the next page of results, like scrolling down on DuckDuckGo Shopping. Up to 30 results are returned per page. The next page token can be found in the the…  |

## Details

Search DuckDuckGo Shopping by keyword and get product listings with title, price, merchant, rating and link, by region.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/duckduckgo/shopping" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "airpods"}'
```

The result is returned in `outputs[0].data` as structured JSON.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular DuckDuckGo Shopping search. Parameter length can not exceed 500 characters. |
| `kl` | string | No | Parameter defines the region to use for the DuckDuckGo Shopping search. It sets the stores, the language, and the currency of the products. Region code examples: `us-en` (default) for the United States, `uk-en` for United Kingdom, or `fr-fr |
| `sort_by` | string | No | Parameter defines the sorting order of the results. It defaults to DuckDuckGo's featured order. Available options: `1` - Price: low to high `2` - Price: high to low |
| `filters` | string | No | Parameter defines the filters to apply, like a brand, a price range, or a store. You can find its value in `filters` of the results: each option has a `value`. To combine filters, apply them one at a time, like on DuckDuckGo: in the results |
| `next_page_token` | string | No | Parameter defines the next page token. It is used for retrieving the next page of results, like scrolling down on DuckDuckGo Shopping. Up to 30 results are returned per page. The next page token can be found in the the API JSON response: `t |
| `json_restrictor` | string | No | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details. |

### Pricing

$0.010 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/duckduckgo/shopping.json`](../../../catalog/models/duckduckgo/shopping.json) · Store page: https://www.sandbase.ai/model/duckduckgo/shopping
