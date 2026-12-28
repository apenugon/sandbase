# Bilibili Creator Search Suggestions API: pricing, parameters and code examples

`bilibili/huahuo/search-upper-suggest` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fsearch-upper-suggest#inspect)

**Price:** $0.006 per call · **Modes:** sync

Search for Bilibili creator suggestions using a nickname fragment or user ID. Returns matching creator profiles with their avatar, nickname, and account ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fsearch-upper-suggest#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fsearch-upper-suggest#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/search-upper-suggest", "nickname_or_mids": "大乾乾"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/search-upper-suggest', {'nickname_or_mids': '大乾乾'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/search-upper-suggest", {
  "nickname_or_mids": "大乾乾"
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
	result, err := c.Run(ctx, "bilibili/huahuo/search-upper-suggest", sandbase.Params{
		"nickname_or_mids": "大乾乾",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/search-upper-suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | One-based page number  |
| `cpm_type` | integer |  | CPM traffic scope: 1=all, 2=organic  |
| `cpm_cycle` | integer |  | CPM window: 1=7, 2=15, 3=30 days  |
| `panel_type` | integer |  | Industry strategy panel; values match search_upper  |
| `marketing_target` | integer |  | Marketing objective; values match search_upper  |
| `nickname_or_mids` | string | yes | Creator nickname fragment or UID  |
| `play_median_cycle` | integer |  | Median-view window: 1=7, 2=15, 3=30 days  |
| `play_median_traffic_type` | integer |  | Median-view traffic scope: 1=all, 2=organic  |

## Details

This endpoint returns candidate creators matching a given nickname fragment or user ID. It supports filtering by marketing objective, strategy panel, and engagement traffic cycles. Each suggestion provides the creator's avatar image URL, nickname, and unique account ID.

### Use cases

- Populate autocomplete dropdowns in creator discovery tools.
- Locate a creator account using an incomplete or partial nickname.
- Resolve ambiguous creator names to an exact member ID.
- Filter creator candidates by marketing target and traffic measurement cycles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/search-upper-suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nickname_or_mids": "大乾乾"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `nickname_or_mids` | string | Yes | Creator nickname fragment or UID |
| `page` | integer | No | One-based page number |
| `panel_type` | integer | No | Industry strategy panel; values match search_upper |
| `marketing_target` | integer | No | Marketing objective; values match search_upper |
| `cpm_type` | integer | No | CPM traffic scope: 1=all, 2=organic |
| `cpm_cycle` | integer | No | CPM window: 1=7, 2=15, 3=30 days |
| `play_median_traffic_type` | integer | No | Median-view traffic scope: 1=all, 2=organic |
| `play_median_cycle` | integer | No | Median-view window: 1=7, 2=15, 3=30 days |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "head_img": "https://i0.hdslb.com/bfs/face/f42f8da945b08e70351a03b26f409c048135ad93.jpg",
    "mid": 359844033,
    "nickname": "大乾乾是顾乾宇"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].head_img` | URL of the creator's profile avatar image. |
| `[].mid` | Unique Bilibili member identifier of the creator. |
| `[].nickname` | Screen name or nickname of the creator. |

### Notes

- The nickname_or_mids parameter accepts either a creator UID or a nickname fragment.
- Results support one-based pagination through the page parameter.
- Measurement windows for CPM and median views accept 1 for 7 days, 2 for 15 days, and 3 for 30 days.
- Traffic scope parameters distinguish between all traffic (1) and organic traffic (2).

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/search-upper-suggest.json`](../../../../catalog/models/bilibili/huahuo/search-upper-suggest.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/search-upper-suggest
