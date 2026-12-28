# Bilibili Similar Creators API: pricing, parameters and code examples

`bilibili/huahuo/upper-similar` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-similar#inspect)

**Price:** $0.006 per call · **Modes:** sync

Retrieve a list of Bilibili creators who produce content similar to a specified creator UID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-similar#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-similar#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-similar", "upper_mid": 525952604}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-similar', {'upper_mid': 525952604})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-similar", {
  "upper_mid": 525952604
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-similar", sandbase.Params{
		"upper_mid": 525952604,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-similar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upper_mid` | integer | yes | Upper mid.  |

## Details

This endpoint returns comparable Bilibili creators based on a target account's content profile. It requires the target creator's member ID (upper_mid). Each entry in the resulting array includes audience metrics, content tags, profile details, and commercial collaboration terms.

### Use cases

- Find alternative Bilibili influencers within the same content vertical for marketing campaigns.
- Benchmark a creator's audience metrics against peer channels in the same niche.
- Analyze commercial collaboration rates across creators with comparable video topics.
- Discover related channels to expand competitive intelligence rosters on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-similar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 525952604}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "character_tag": null,
    "fans_like_num": 2490507,
    "fans_num": 63308,
    "gender_desc": "女",
    "has_view_live_broadcast_auth": 0,
    "has_view_non_standard_auth": 1,
    "head_img": "https://i2.hdslb.com/bfs/face/7629d6945a6814f2b4358a672c52c7e6f88cf847.jpg",
    "is_collected": 0,
    "is_new_upper": 0,
    "is_treasure_up": 0,
    "mapping_id": 74337,
    "mcn_id": 207450595,
    "nickname": "凌霜alex",
    "occupation_tag": null,
    "price_infos": [
      {
        "cooperation_type": 1,
        "cooperation_type_desc": "植入视频",
        "creative_skill": [],
        "custom_creative_skill": "",
        "custom_include_content": "",
        "custom_right_desc": "",
        "discount_price": 500.0,
        "discount_rate": 1.0,
        "huahuo_plus_cur_price": 100.0,
        "huahuo_plus_original_price": 100.0,
        "include_content": [],
        "is_selected": 0,
        "mapping_id": 74337,
        "platform_price": 500.0,
        "price_control_status": 1,
        "price_id": 298356,
        "price_right": []
      }
    ],
    "state_types": [
      4
    ],
    "tags": [],
    "upper_mid": 47273873,
    "upper_type": 3,
    "video_num": 6606
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].upper_mid` | The unique member identifier (UID) of the similar creator. |
| `[].nickname` | The display name of the creator. |
| `[].head_img` | The URL of the creator's profile avatar image. |
| `[].fans_num` | The total number of followers for the creator. |
| `[].fans_like_num` | The cumulative number of likes received across the creator's videos. |
| `[].video_num` | The total number of videos uploaded by the creator. |
| `[].tags[]` | Content category tags associated with the creator. |
| `[].price_infos[].cooperation_type_desc` | The label describing the commercial collaboration format. |
| `[].price_infos[].platform_price` | The baseline cooperation rate listed on the platform. |

### Notes

- upper_mid must be supplied as a valid integer identifier.
- The response returns an array directly; if no peer profiles are found, an empty list is returned.
- Collaboration options and listed rates vary depending on creator authorization and account status.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-similar.json`](../../../../catalog/models/bilibili/huahuo/upper-similar.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-similar
