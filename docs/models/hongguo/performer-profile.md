# Hongguo Short Drama Performer Profile API: pricing, parameters and code examples

`hongguo/performer-profile` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fperformer-profile#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get profile information and audience engagement metrics for a Hongguo Short Drama actor or director using their profile link or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/performer-profile", "url": "https://hongguoduanju.com/character/7410379519074260249"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/performer-profile', {'url': 'https://hongguoduanju.com/character/7410379519074260249'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/performer-profile", {
  "url": "https://hongguoduanju.com/character/7410379519074260249"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "hongguo/performer-profile", sandbase.Params{
		"url": "https://hongguoduanju.com/character/7410379519074260249",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/performer-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The performer or director to read: the performer ID (a long digit string, the id of an entry in cast on series_detail) or a link such as https://hongguoduanju.com/character/7377326069864486169. Other forms are rejected.  |

## Details

This endpoint returns public account details for an individual performer or director on Hongguo Short Drama. It outputs biographical text, role classification, avatar image links, and key engagement statistics such as follower and like counts. Queries accept either a direct profile link or the performer's numeric identifier.

### Use cases

- Track follower counts and aggregate likes for short drama actors over time.
- Retrieve cast biographies and profile images to populate internal entertainment databases.
- Verify the professional role and production credits of directors and cast members.
- Evaluate performer popularity and audience reach for talent research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/performer-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/character/7410379519074260249"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The performer or director to read: the performer ID (a long digit string, the id of an entry in cast on series_detail) or a link such as https://hongguoduanju.com/character/7377326069864486169. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "performer_profile",
  "platform": "hongguo",
  "results": {
    "avatar_url": "https://p6-novel-sign.byteimg.com/novel-pic/1fb25707a221889db098da6456b60e4d~tplv-resize:200:0.image?lk3s=253f70db&x-expires=1806136248&x-signature=FkVeP%2Fj...",
    "bio": "张旋，中国内地影视剧男演员，代表作有《世界的角落是晚餐》《天鹅湖之恋》《一路上有你》等。",
    "collected_at": "2026-12-27T08:40:17+00:00",
    "display_name": "张旋",
    "follower_count": 534925,
    "following_count": 0,
    "headline": "男演员",
    "id": "7410379519074260249",
    "like_count": 104039079,
    "platform": "hongguo",
    "series_count": 69,
    "url": "https://hongguoduanju.com/character/7410379519074260249"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the performer or director. |
| `results.display_name` | Public stage or account name of the individual. |
| `results.headline` | Professional role or title, such as actor or actress. |
| `results.bio` | Biographical summary and notable work credits. |
| `results.avatar_url` | URL pointing to the profile avatar image. |
| `results.follower_count` | Total number of accounts following this profile. |
| `results.like_count` | Total number of likes received across the individual's listed works. |
| `results.series_count` | Number of listed short drama series associated with the individual. |

### Notes

- The input accepts either the raw numeric performer ID or a full URL formatted as https://hongguoduanju.com/character/<id>.
- The platform limits the visible series catalog to 70 items, meaning a series_count of 70 may represent 70 or more total works.
- Any input format other than the numeric ID or standard character URL is rejected.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/performer-profile.json`](../../../catalog/models/hongguo/performer-profile.json) · Store page: https://www.sandbase.ai/model/hongguo/performer-profile
