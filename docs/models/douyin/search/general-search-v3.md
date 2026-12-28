# Douyin General Search Results API: pricing, parameters and code examples

`douyin/search/general-search-v3` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fsearch%2Fgeneral-search-v3#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Douyin by keyword to retrieve mixed result cards including videos, user accounts, and related keywords.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fsearch%2Fgeneral-search-v3#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fsearch%2Fgeneral-search-v3#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/search/general-search-v3", "keyword": "猫咪"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/search/general-search-v3', {'keyword': '猫咪'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/search/general-search-v3", {
  "keyword": "猫咪"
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
	result, err := c.Run(ctx, "douyin/search/general-search-v3", sandbase.Params{
		"keyword": "猫咪",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/search/general-search-v3` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page number, 1-200, start with 1 and increment by 1 each time  |
| `offset` | integer |  | Offset cursor for pagination, obtained from data.pagination.offset of the last response, 0 for the first request  |
| `keyword` | string |  | Search keyword  |
| `backtrace` | string |  | Backtrace, obtained from data.pagination.backtrace of the last response, empty for the first request  |
| `search_id` | string |  | Search ID, obtained from data.pagination.search_id of the last response, empty for the first request  |

## Details

Retrieves comprehensive search results across Douyin based on a target keyword. The endpoint returns result cards containing videos, author information, and search suggestions alongside unified pagination details. Subsequent pages require passing back pagination tokens returned in the previous response.

### Use cases

- Monitor top-ranking videos and creators for specific industry keywords.
- Discover suggested queries and related search phrases around a brand or product.
- Track video engagement metrics and descriptions for topical search terms.
- Analyze content distribution and keyword visibility across Douyin.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/search/general-search-v3" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "猫咪"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search keyword |
| `offset` | integer | No | Offset cursor for pagination, obtained from data.pagination.offset of the last response, 0 for the first request |
| `page` | integer | No | Page number, 1-200, start with 1 and increment by 1 each time |
| `search_id` | string | No | Search ID, obtained from data.pagination.search_id of the last response, empty for the first request |
| `backtrace` | string | No | Backtrace, obtained from data.pagination.backtrace of the last response, empty for the first request |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "config": {
    "has_more": false
  },
  "items": [],
  "pagination": {
    "backtrace": "",
    "cursor": 0,
    "has_more": 0,
    "next_page": null,
    "offset": 0,
    "search_id": ""
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `config.has_more` | Boolean indicator from the search engine configuration showing if more results exist. |
| `pagination.backtrace` | Tracking token to pass into the backtrace parameter of the subsequent request. |
| `pagination.cursor` | Current item offset marker matching the pagination offset value. |
| `pagination.has_more` | Availability flag where 1 indicates additional pages exist and 0 indicates the end of results. |
| `pagination.next_page` | Next page number to request, or null when no more pages remain. |
| `pagination.offset` | Offset cursor value to pass into the offset parameter for the next page. |
| `pagination.search_id` | Search session identifier to pass into the search_id parameter of the next request. |

### Notes

- On the first request, set offset to 0, page to 1, and leave search_id and backtrace as empty strings.
- For subsequent requests, increment page by 1 and supply the offset, search_id, and backtrace from the previous pagination block.
- Page size is fixed at 10 items, and the page parameter is capped at 200.
- Pagination is complete when pagination.has_more returns 0 or pagination.next_page is null.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/search/general-search-v3.json`](../../../../catalog/models/douyin/search/general-search-v3.json) · Store page: https://www.sandbase.ai/model/douyin/search/general-search-v3
