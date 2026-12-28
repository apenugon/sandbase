# Bilibili Audience Overlap Accounts API: pricing, parameters and code examples

`bilibili/huahuo/upper-overlap-uppers` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-overlap-uppers#inspect)

**Price:** $0.006 per call · **Modes:** sync

List accounts with overlapping audiences for a target account on Bilibili. Returns matching profiles, audience overlap metrics, and pagination counts filtered by follower tier.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-overlap-uppers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-overlap-uppers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-overlap-uppers", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-overlap-uppers', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-overlap-uppers", {
  "upper_mid": 359844033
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-overlap-uppers", sandbase.Params{
		"upper_mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-overlap-uppers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page.  |
| `upper_mid` | integer | yes | Upper mid.  |
| `fans_range` | string |  | Fans range.  |

## Details

This API returns accounts whose viewer bases overlap with a target account, along with overlap metrics and profile details. It requires the target account UID in upper_mid and supports an optional follower size tier in fans_range. Responses include pagination details to navigate through multiple result pages.

### Use cases

- Identify competitor accounts that share significant audience overlap with a specific Bilibili channel.
- Discover potential collaboration partners with relevant viewer demographics across different follower tiers.
- Benchmark audience retention and cross-channel viewer interest for sponsorship planning.
- Map content categories by analyzing shared viewers among related accounts in a niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-overlap-uppers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |
| `fans_range` | string | No | Fans range. |
| `page` | integer | No | Page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [],
  "page": 1,
  "total": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | List of accounts that share overlapping audience members with the target account. |
| `page` | Current page number of the returned results. |
| `total` | Total count of overlapping accounts matching the query criteria. |

### Notes

- The upper_mid parameter requires an integer representing the target account UID.
- The fans_range parameter accepts follower tier strings from "2" (10,000 to 50,000 followers) up to "9" (over 2,000,000 followers).
- Pagination is one-based and controlled using the page parameter.
- When no overlapping accounts match the target account and filters, data returns an empty list and total returns 0.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-overlap-uppers.json`](../../../../catalog/models/bilibili/huahuo/upper-overlap-uppers.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-overlap-uppers
