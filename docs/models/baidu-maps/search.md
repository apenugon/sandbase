# Baidu Maps Place Search API: pricing, parameters and code examples

`baidu-maps/search` · data API · Baidu Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=baidu-maps%2Fsearch#inspect)

**Price:** $0.007209 per run in this example (actual price may vary) · **Modes:** sync

Search Baidu Maps for businesses and locations by city and keyword. Returns names, addresses, phone numbers, categories, opening hours, and geographic coordinates.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=baidu-maps%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=baidu-maps%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-maps/search", "city": "广州", "keyword": "美容"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('baidu-maps/search', {'city': '广州', 'keyword': '美容'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("baidu-maps/search", {
  "city": "广州",
  "keyword": "美容"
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
	result, err := c.Run(ctx, "baidu-maps/search", sandbase.Params{
		"city": "广州",
		"keyword": "美容",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/baidu-maps/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | City in China, written in Chinese characters; county-level cities work too.  |
| `keyword` | string | yes | What to look for, written in Chinese characters, such as the words for beauty salon or Starbucks, up to 200 characters.  |
| `district` | string |  | Only one district of the city, written in Chinese characters. Leave it out for the whole city.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns place and merchant details from Baidu Maps matching a query keyword within a specified city. Results contain location names, street addresses, phone numbers, business categories, operating hours, photos, and coordinates in GCJ-02 and BD-09 formats. Searches can also be narrowed to a specific municipal district.

### Use cases

- Extract merchant addresses and contact numbers for local market research across Chinese cities.
- Locate commercial venues and amenities within a selected city district.
- Map business locations using GCJ-02 and BD-09 spatial coordinates.
- Collect business operating hours and category tags for point-of-interest databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/baidu-maps/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "广州", "keyword": "美容"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | City in China, written in Chinese characters; county-level cities work too. |
| `keyword` | string | Yes | What to look for, written in Chinese characters, such as the words for beauty salon or Starbucks, up to 200 characters. |
| `district` | string | No | Only one district of the city, written in Chinese characters. Leave it out for the whole city. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Notes

- Input values for city, keyword, and district must be entered in Chinese characters.
- Each call returns up to 10 results per page, reaching up to roughly 200 results per search query.
- For pagination, supply the next_page_token from the previous response into the page_token parameter without modifying any other parameters.
- The last page of results does not include a next_page_token value.

### Pricing

$0.007209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/baidu-maps/search.json`](../../../catalog/models/baidu-maps/search.json) · Store page: https://www.sandbase.ai/model/baidu-maps/search
