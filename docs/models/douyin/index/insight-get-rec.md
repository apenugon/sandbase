# Douyin Related Insight Recommendations API: pricing, parameters and code examples

`douyin/index/insight-get-rec` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Finsight-get-rec#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns related insight report recommendations for a specified report ID. Useful for populating related content sections on report detail pages.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Finsight-get-rec#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Finsight-get-rec#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/insight-get-rec", "report_id": "1092"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/insight-get-rec', {'report_id': '1092'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/insight-get-rec", {
  "report_id": "1092"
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
	result, err := c.Run(ctx, "douyin/index/insight-get-rec", sandbase.Params{
		"report_id": "1092",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/insight-get-rec` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `report_id` | string | yes | ID of the report currently being viewed (from fetch_report_search  |

## Details

Look up related insight recommendations by supplying a target `report_id`. This endpoint powers recommendation sections based on the report currently being viewed.

### Use cases

- Display related insight reports on a report detail page.
- Recommend additional analytical research based on a current report ID.
- Automate content discovery workflows within Douyin insight portals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/insight-get-rec" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"report_id": "<report_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `report_id` | string | Yes | ID of the report currently being viewed (from fetch_report_search |

### Notes

- Obtain the required `report_id` from report search endpoints.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/insight-get-rec.json`](../../../../catalog/models/douyin/index/insight-get-rec.json) · Store page: https://www.sandbase.ai/model/douyin/index/insight-get-rec
