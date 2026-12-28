# Douyin Content Volume Trend API: pricing, parameters and code examples

`douyin/index/content-publish-trend` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Fcontent-publish-trend#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns content posting volume trends over time for a specified category. Requires a category identifier alongside inclusive start and end dates.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fcontent-publish-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fcontent-publish-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/content-publish-trend", "end_date": "20260927", "start_date": "20260901", "tag_id": "1"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/content-publish-trend', {'end_date': '20260927', 'start_date': '20260901', 'tag_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/content-publish-trend", {
  "end_date": "20260927",
  "start_date": "20260901",
  "tag_id": "1"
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
	result, err := c.Run(ctx, "douyin/index/content-publish-trend", sandbase.Params{
		"end_date": "20260927",
		"start_date": "20260901",
		"tag_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/content-publish-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag_id` | string | yes | Category ID (**required, does NOT support 0=all**, must pass a specific category ID)  |
| `end_date` | string | yes | End date YYYYMMDD (inclusive)  |
| `start_date` | string | yes | Start date YYYYMMDD (inclusive)  |

## Details

Retrieves category-level content posting volume trends for Douyin over a designated timeframe using `tag_id`, `start_date`, and `end_date`.

### Use cases

- Track content supply heat fluctuations for specific categories over time.
- Compare posting frequency across different time windows.
- Analyze category momentum and video upload dynamics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/content-publish-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"end_date": "1735660799", "start_date": "1730044800", "tag_id": "2027"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag_id` | string | Yes | Category ID (required, does NOT support 0=all, must pass a specific category ID) |
| `end_date` | string | Yes | End date YYYYMMDD (inclusive) |
| `start_date` | string | Yes | Start date YYYYMMDD (inclusive) |

### Notes

- `tag_id` requires a specific category identifier and does not support 0 for all categories.
- `start_date` and `end_date` must be formatted as YYYYMMDD and are inclusive.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/content-publish-trend.json`](../../../../catalog/models/douyin/index/content-publish-trend.json) · Store page: https://www.sandbase.ai/model/douyin/index/content-publish-trend
