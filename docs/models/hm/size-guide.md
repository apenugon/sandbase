# H&M Size Guide API: pricing, parameters and code examples

`hm/size-guide` · data API · H&M · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/h-m.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hm%2Fsize-guide#inspect)

**Price:** $0.03 per call · **Modes:** sync

Return the H&M size guide shown on a product page: measurement tables (chest, waist, hip, inside leg, etc.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hm%2Fsize-guide#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hm%2Fsize-guide#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hm/size-guide", "article_code": "1353272003"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hm/size-guide', {'article_code': '1353272003'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hm/size-guide", {
  "article_code": "1353272003"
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
	result, err := c.Run(ctx, "hm/size-guide", sandbase.Params{
		"article_code": "1353272003",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hm/size-guide` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `locale` | string |  | Storefront locale in <language>_<country> form controlling the language and size systems of the guide. Verified values: 'en_us' (US sizes, inch and cm) and 'ko_kr' (Korean text and KR sizes). Other H&M storefront… default `"en_us"` |
| `article_code` | string | yes | 10-digit H&M article code (e.g. '1347416001'); one code per call. Use hits[*].id from search_products or article_code from the Korean listing endpoints.  |

## Details

Return the H&M size guide shown on a product page: measurement tables (chest, waist, hip, inside leg, etc.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "hm/size-guide", "article_code": "1353272003"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `article_code` | string | Yes | 10-digit H&M article code (e.g. '1347416001'); one code per call. Use hits[*].id from search_products or article_code from the Korean listing endpoints. |
| `locale` | string | No | Storefront locale in <language>_<country> form controlling the language and size systems of the guide. Verified values: 'en_us' (US sizes, inch and cm) and 'ko_kr' (Korean text and KR sizes). Other H&M storefront locales |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hm/size-guide.json`](../../../catalog/models/hm/size-guide.json) · Store page: https://www.sandbase.ai/model/hm/size-guide
