# Bilibili Creator Inquiry Settings API: pricing, parameters and code examples

`bilibili/huahuo/upper-seek-info` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-seek-info#inspect)

**Price:** $0.006 per call · **Modes:** sync

Look up collaboration inquiry configurations and display preferences for a specific Bilibili creator using their member ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-seek-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-seek-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-seek-info", "mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-seek-info', {'mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-seek-info", {
  "mid": 359844033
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-seek-info", sandbase.Params{
		"mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-seek-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mid` | integer | yes | Mid.  |

## Details

This endpoint retrieves the business inquiry settings and collaboration preferences set by a Bilibili creator. It reports contact visibility, busy schedule synchronization, auto-reply status, and industry restrictions. A target creator member ID (mid) is required.

### Use cases

- Checking if an uploader displays WeChat or QQ contact channels for direct brand inquiries.
- Assessing whether a creator is available or has busy schedule indicators enabled.
- Identifying restricted industry categories where a creator declines brand sponsorships.
- Verifying if automated reply workflows are active prior to collaboration outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-seek-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mid` | integer | Yes | Mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "auto_sync_busy_time": 1,
  "enable_auto_reply": 0,
  "mid": 359844033,
  "no_cooperation_united_industry": null,
  "show_busy_time": 0,
  "show_busy_time_in_portrait": 0,
  "show_no_cooperation_industry": 0,
  "show_wechat_qq": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `mid` | The unique numerical identifier of the Bilibili creator. |
| `auto_sync_busy_time` | Indicates whether automatic synchronization of busy schedule status is enabled. |
| `enable_auto_reply` | Indicates whether an automated reply is enabled for incoming collaboration inquiries. |
| `no_cooperation_united_industry` | Restricted commercial industries where the creator declines partnerships, or null if none. |
| `show_busy_time` | Indicates whether the creator's busy status is visible on their commercial profile. |
| `show_busy_time_in_portrait` | Indicates whether busy schedule information appears on the creator portrait view. |
| `show_no_cooperation_industry` | Indicates whether excluded industry categories are displayed publicly. |
| `show_wechat_qq` | Indicates whether direct WeChat and QQ contact details are visible to brand partners. |

### Notes

- The mid parameter must be supplied as an integer representing the creator's user ID.
- Binary status fields use 1 to represent an active or enabled setting and 0 for disabled.
- The no_cooperation_united_industry field returns null when no specific industry restrictions are set.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-seek-info.json`](../../../../catalog/models/bilibili/huahuo/upper-seek-info.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-seek-info
