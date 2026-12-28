# Hongguo Short Drama Release Calendar API: pricing, parameters and code examples

`hongguo/release-calendar` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Frelease-calendar#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List upcoming short drama series from Hongguo's reservation chart sorted by expected release date, with an optional limit parameter to cap results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Frelease-calendar#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Frelease-calendar#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/release-calendar"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/release-calendar', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/release-calendar", {});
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
	result, err := c.Run(ctx, "hongguo/release-calendar", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/release-calendar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint delivers the top 100 upcoming releases from the Hongguo Short Drama reservations chart, ordered with the nearest expected release first. Each item includes metadata such as title, plot description, genre tags, exact subscriber counts, and chart rank. A single optional parameter allows restricting the number of returned records without pagination.

### Use cases

- Track upcoming Hongguo short drama release schedules to forecast platform content trends.
- Monitor top-ranking reserved series based on audience subscription numbers.
- Aggregate release dates and genre tags for entertainment scheduling calendars.
- Identify high-demand upcoming drama titles to plan editorial review coverage.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/release-calendar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "release_calendar",
  "count": 100,
  "platform": "hongguo",
  "results": [
    {
      "bookmark_count": 88,
      "bookmark_count_label": "88收藏",
      "collected_at": "2026-12-27T08:40:20+00:00",
      "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/b1337d9383a209a01571eff16dd8ad92~tplv-81nmtwyey9-superreso-aifit:400:0.image?lk3s=253f70db&x-expires=1803543...",
      "description": "谁都以为神堂防御系神子稳操胜券，结果夜修罗当场一刀斩碎神印，把神堂脸面按在地上摩擦。公会九子齐聚设局，直接玩死神子；桃子假意赴死，反手掀翻神堂筹谋已久的神征计划。化妖池底兄弟几人拿命硬破三厄劫，陈昊宇更是胆大包天，坑走妖皇本命东皇钟，还借神躯复活颜迟迟。本以为神堂大军压境稳赢，不料方烈直接全军亮剑，扬言一挑全世界...",
      "expected_release_at": "2026-12-30T00:00:00+00:00",
      "expected_release_label": "预计12月30日上线",
      "id": "7719154496340773912",
      "is_paid": false,
      "platform": "hongguo",
      "rank": 23,
      "reservation_only": true,
      "subscribe_count": 3644010,
      "tags": [
        "奇幻脑洞"
      ],
      "title": "觉醒伪神：神明弃我我自为神11",
      "url": "https://hongguoduanju.com/detail?series_id=7719154496340773912"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The title of the upcoming short drama series. |
| `results[].rank` | The position of the series on the platform reservation chart. |
| `results[].expected_release_at` | The estimated release date and time formatted as an ISO 8601 timestamp. |
| `results[].expected_release_label` | The display label indicating the expected release date on the platform. |
| `results[].subscribe_count` | The total number of users who subscribed to notifications for the series. |
| `results[].bookmark_count` | The total count of user bookmarks for the series. |
| `results[].tags[]` | Category and genre tags assigned to the series. |
| `results[].description` | The plot summary or synopsis of the series. |

### Notes

- Results are delivered in a single response with no pagination.
- The optional limit parameter caps the returned array size but does not retrieve additional records beyond the default maximum.
- Series with unannounced release dates appear at the end of the results list with no expected_release_at field.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/release-calendar.json`](../../../catalog/models/hongguo/release-calendar.json) · Store page: https://www.sandbase.ai/model/hongguo/release-calendar
