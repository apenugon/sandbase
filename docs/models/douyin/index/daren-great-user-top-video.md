# Douyin Creator Top Videos API: pricing, parameters and code examples

`douyin/index/daren-great-user-top-video` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Findex%2Fdaren-great-user-top-video#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns a Douyin creator's top-performing video list across a specified date range, based on creator ID and date filters.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fdaren-great-user-top-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Findex%2Fdaren-great-user-top-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<end_date>`, `<start_date>`, `<user_id>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/index/daren-great-user-top-video", "end_date": "<end_date>", "start_date": "<start_date>", "user_id": "<user_id>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/index/daren-great-user-top-video', {'end_date': '<end_date>', 'start_date': '<start_date>', 'user_id': '<user_id>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/index/daren-great-user-top-video", {
  "end_date": "<end_date>",
  "start_date": "<start_date>",
  "user_id": "<user_id>"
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
	result, err := c.Run(ctx, "douyin/index/daren-great-user-top-video", sandbase.Params{
		"end_date": "<end_date>",
		"start_date": "<start_date>",
		"user_id": "<user_id>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/index/daren-great-user-top-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | Douyin uid (numeric, e.g. "3100268042915212")  |
| `end_date` | string | yes | End date, format YYYYMMDD  |
| `start_date` | string | yes | Start date, format YYYYMMDD  |

## Details

Query top-performing videos for a target creator using `user_id`, `start_date`, and `end_date`.

### Use cases

- Analyze a creator's highest-performing content over a specific campaign period.
- Benchmark top video metrics across different Douyin influencers.
- Audit popular video performance trends within designated date windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/index/daren-great-user-top-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"end_date": "<end_date>", "start_date": "<start_date>", "user_id": "<user_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Douyin uid (numeric, e.g. "3100268042915212") |
| `end_date` | string | Yes | End date, format YYYYMMDD |
| `start_date` | string | Yes | Start date, format YYYYMMDD |

### Notes

- `user_id` requires a numeric Douyin user identifier.
- `start_date` and `end_date` must follow the YYYYMMDD format.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Index Area List](/apis/douyin/index/all-area): Returns the complete list of supported geographic areas available for Douyin Index queries.
- [Douyin Index Valid Dates](/apis/douyin/index/all-valid-date): Returns the latest valid dates available for each data type in Douyin Index.
- [Douyin Brand Popularity Cycles](/apis/douyin/index/brand-cycles): Returns periodic brand popularity and cycle analysis data across platforms for a specified brand name and date range.

---
Machine-readable: [`catalog/models/douyin/index/daren-great-user-top-video.json`](../../../../catalog/models/douyin/index/daren-great-user-top-video.json) · Store page: https://www.sandbase.ai/model/douyin/index/daren-great-user-top-video
