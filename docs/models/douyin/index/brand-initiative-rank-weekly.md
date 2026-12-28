# Douyin Weekly Brand Initiative Ranking API: pricing, parameters and code examples

`douyin/index/brand-initiative-rank-weekly` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Fbrand-initiative-rank-weekly#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns weekly brand initiative ranking metrics from Douyin Index for a specified brand and date range. Supports filtering by platform such as Douyin or Toutiao.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fbrand-initiative-rank-weekly#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fbrand-initiative-rank-weekly#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/brand-initiative-rank-weekly", "brand_name": "华为", "end_date": "20260412", "start_date": "20260406"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/brand-initiative-rank-weekly', {'brand_name': '华为', 'end_date': '20260412', 'start_date': '20260406'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/brand-initiative-rank-weekly", {
  "brand_name": "华为",
  "end_date": "20260412",
  "start_date": "20260406"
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
	result, err := c.Run(ctx, "douyin/index/brand-initiative-rank-weekly", sandbase.Params{
		"brand_name": "华为",
		"end_date": "20260412",
		"start_date": "20260406",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/brand-initiative-rank-weekly` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `app_name` | string |  | Platform one of: `aweme`, `toutiao`; default `"aweme"` |
| `end_date` | string | yes | End date YYYYMMDD  |
| `brand_name` | string | yes | Brand name  |
| `start_date` | string | yes | Start date YYYYMMDD  |

## Details

Queries weekly brand initiative ranking statistics for a target brand. Provide `brand_name`, `start_date`, and `end_date` in YYYYMMDD format, with an optional `app_name` filter.

### Use cases

- Track weekly brand initiative score changes over time.
- Benchmark brand engagement rankings across Douyin and Toutiao.
- Analyze competitor brand performance trends on a weekly basis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/brand-initiative-rank-weekly" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"brand_name": "华为", "end_date": "20260412", "start_date": "20260406"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | Yes | End date YYYYMMDD |
| `brand_name` | string | Yes | Brand name |
| `start_date` | string | Yes | Start date YYYYMMDD |
| `app_name` | string | No | Platform |

### Notes

- Set `app_name` to `aweme` for Douyin or `toutiao` for Toutiao.
- Date parameters `start_date` and `end_date` require the YYYYMMDD format.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/brand-initiative-rank-weekly.json`](../../../../catalog/models/douyin/index/brand-initiative-rank-weekly.json) · Store page: https://www.sandbase.ai/model/douyin/index/brand-initiative-rank-weekly
