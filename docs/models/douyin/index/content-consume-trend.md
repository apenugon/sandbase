# Douyin Content Consumption Trend API: pricing, parameters and code examples

`douyin/index/content-consume-trend` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Fcontent-consume-trend#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns content consumption metrics such as play counts and watch duration trends over time for a specified Douyin category within a selected date range.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fcontent-consume-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fcontent-consume-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/content-consume-trend", "end_date": "1735660799", "start_date": "1730044800", "tag_id": "2027"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/content-consume-trend', {'end_date': '1735660799', 'start_date': '1730044800', 'tag_id': '2027'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/content-consume-trend", {
  "end_date": "1735660799",
  "start_date": "1730044800",
  "tag_id": "2027"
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
	result, err := c.Run(ctx, "douyin/index/content-consume-trend", sandbase.Params{
		"end_date": "1735660799",
		"start_date": "1730044800",
		"tag_id": "2027",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/content-consume-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag_id` | string | yes | Category ID (**required, does NOT support 0=all**, must pass a specific category ID)  |
| `end_date` | string | yes | End date YYYYMMDD (inclusive)  |
| `start_date` | string | yes | Start date YYYYMMDD (inclusive)  |

## Details

Access category-level consumption heat trends across a date window defined by `start_date` and `end_date` for a specific `tag_id`.

### Use cases

- Track viewership and play count trends for Douyin categories over time.
- Evaluate audience watch duration to measure category viewing heat.
- Compare consumption shifts across distinct date ranges.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/content-consume-trend" \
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

- `tag_id` requires a specific category ID and does not support 0 for all categories.
- Specify both `start_date` and `end_date` in YYYYMMDD format (inclusive).

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/content-consume-trend.json`](../../../../catalog/models/douyin/index/content-consume-trend.json) · Store page: https://www.sandbase.ai/model/douyin/index/content-consume-trend
