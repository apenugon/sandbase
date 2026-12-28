# Douyin Hot Topic Detail Analysis API: pricing, parameters and code examples

`douyin/index/hot-detail` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Fhot-detail#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns comprehensive trend analysis metrics for a specified Douyin hot topic. Requires a topic name sourced from the hot topic list.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fhot-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fhot-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/hot-detail", "topic_name": "请三休十三的人现在都到哪里了"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/hot-detail', {'topic_name': '请三休十三的人现在都到哪里了'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/hot-detail", {
  "topic_name": "请三休十三的人现在都到哪里了"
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
	result, err := c.Run(ctx, "douyin/index/hot-detail", sandbase.Params{
		"topic_name": "请三休十三的人现在都到哪里了",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/hot-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `topic_name` | string | yes | Hot topic name, obtained from fetch_current_hot_topic results  |

## Details

Access in-depth index analysis for a trending Douyin subject by passing `topic_name`. It delivers detailed engagement and trend metrics for performance tracking.

### Use cases

- Inspect detailed index metrics for a specific Douyin trending topic.
- Analyze performance trends for subjects surfaced on hot topic lists.
- Evaluate audience interest around popular topics for content planning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/hot-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic_name": "人工智能"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic_name` | string | Yes | Hot topic name, obtained from fetch_current_hot_topic results |

### Notes

- Provide `topic_name` obtained from the current hot topic list results.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/hot-detail.json`](../../../../catalog/models/douyin/index/hot-detail.json) · Store page: https://www.sandbase.ai/model/douyin/index/hot-detail
