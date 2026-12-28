# Hongguo Short Drama Performer Search API: pricing, parameters and code examples

`hongguo/performer-search` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fperformer-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search for Hongguo Short Drama performers and directors by name to retrieve profiles, engagement metrics, and notable series. Returns matching records with IDs for downstream profile or works endpoints.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/performer-search", "keyword": "黄云云"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/performer-search', {'keyword': '黄云云'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/performer-search", {
  "keyword": "黄云云"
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
	result, err := c.Run(ctx, "hongguo/performer-search", sandbase.Params{
		"keyword": "黄云云",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/performer-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | The name of a performer or director, up to 50 characters.  |

## Details

This API retrieves performer and director profiles on Hongguo matching a target name query. Each record provides platform identifiers, follower counts, like totals, biographical summaries, and up to ten associated drama series. Requests require a search keyword and accept an optional result limit.

### Use cases

- Identify internal performer IDs needed for profile and filmography queries.
- Distinguish between multiple performers sharing identical names using headline and biography details.
- Analyze popularity metrics such as total likes and follower counts across cast members.
- Review notable short drama series associated with specific actors or directors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/performer-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "黄云云"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The name of a performer or director, up to 50 characters. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "performer_search",
  "count": 1,
  "platform": "hongguo",
  "results": [
    {
      "avatar_url": "https://p6-novel-sign.byteimg.com/novel-pic/f309770021897f71c7b19ceb0b214b44~tplv-resize:200:0.image?lk3s=253f70db&x-expires=1806136832&x-signature=Si%2F6MtF...",
      "bio": "黄云云，中国内地女演员，毕业于浙江传媒学院表演系。代表作《不二臣》《绝嗣帝王有崽啦！群臣欢呼雀跃》《朱门骨》《风越今朝入君怀》《为婢》。",
      "collected_at": "2026-12-27T08:40:27+00:00",
      "display_name": "黄云云",
      "follower_count": 586002,
      "following_count": 5,
      "headline": "女演员",
      "id": "7377326069864486169",
      "like_count": 80785556,
      "platform": "hongguo",
      "rank": 1,
      "series": [
        {
          "cover_url": "https://p6-novel.byteimg.com/novel-pic/ac13f1a45d039114876a1ea0710b9752~tplv-shrink:640:0.image",
          "episode_count": 84,
          "hot_score": 56593086,
          "id": "7716027118269778969",
          "is_finished": true,
          "title": "闪婚老公动了心",
          "url": "https://hongguoduanju.com/detail?series_id=7716027118269778969"
        }
      ],
      "url": "https://hongguoduanju.com/character/7377326069864486169"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique platform identifier for the performer or director. |
| `results[].display_name` | Name displayed for the individual on the platform. |
| `results[].headline` | Professional role or occupation tag associated with the profile. |
| `results[].bio` | Biographical summary and notable credits listed on the profile. |
| `results[].follower_count` | Total number of users following the performer. |
| `results[].like_count` | Cumulative number of likes received by the performer. |
| `results[].series[]` | List of up to ten short drama titles associated with the performer. |
| `results[].series[].id` | Unique platform identifier for the short drama series. |
| `results[].series[].hot_score` | Platform popularity metric for the series. |

### Notes

- The keyword parameter accepts a performer or director name up to 50 characters.
- Results do not support pagination; an unrecognised query returns an empty results list.
- The optional limit parameter restricts the total count returned in the response without fetching additional records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/performer-search.json`](../../../catalog/models/hongguo/performer-search.json) · Store page: https://www.sandbase.ai/model/hongguo/performer-search
