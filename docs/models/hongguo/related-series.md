# Hongguo Short Drama Related Series API: pricing, parameters and code examples

`hongguo/related-series` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Frelated-series#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List recommended short dramas related to a target series using a series ID, web link, or mobile share URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Frelated-series#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Frelated-series#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/related-series", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/related-series', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/related-series", {
  "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"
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
	result, err := c.Run(ctx, "hongguo/related-series", sandbase.Params{
		"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/related-series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the related short dramas that Hongguo displays alongside a selected title. Provide a series ID, full web URL, or mobile app share link to view the recommendations. Each entry contains core metadata including title, episode count, completion state, synopsis, and license numbers.

### Use cases

- Build a recommendation graph mapping connected short drama titles across the platform.
- Identify similar series within matching genres and tags for content categorization.
- Discover neighboring programs to expand automated content browsing feeds.
- Track which titles the platform links next to trending short dramas.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/related-series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_series",
  "count": 16,
  "platform": "hongguo",
  "results": [
    {
      "collected_at": "2026-12-27T08:40:15+00:00",
      "cover_url": "https://p3-novel.byteimg.com/novel-pic/f4f67b821f7d370d8df477665cb6c349~tplv-shrink:640:0.image",
      "description": "殷念为救被九尾宗带走的生母远赴无上神域，历经了血脉淬炼，还想用凤元涅槃浆，救下重伤的元辛碎。她接任学院首席、守护云村，又代表神域参加大域比试争夺续骨草。苦战中元辛碎独力扛下八成危机，两人在生死关头并肩抗敌。殷念假死隐匿，循生母气息追查九尾界域；万域时代已然开启，她能否寻回界域救回母亲？",
      "episode_count": 900,
      "id": "7715134062687439896",
      "is_finished": true,
      "is_paid": false,
      "license_no": "（番茄）微短剧备字（2026）第427371号",
      "platform": "hongguo",
      "rank": 1,
      "status_label": "全900集",
      "tags": [
        "玄幻"
      ],
      "title": "逆天萌兽：绝世妖女倾天下了第二季",
      "url": "https://hongguoduanju.com/detail?series_id=7715134062687439896"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of related series items returned in the response. |
| `results[].id` | Unique numerical identifier of the recommended series. |
| `results[].title` | Title of the recommended short drama. |
| `results[].rank` | Position order of the drama in the recommendation list. |
| `results[].episode_count` | Total number of episodes in the recommended drama. |
| `results[].is_finished` | Flag showing whether the series has completed its run. |
| `results[].tags[]` | Genre and thematic tags assigned to the series. |
| `results[].license_no` | Official micro-drama regulatory registration or license code. |
| `results[].url` | Direct website link to the recommended series detail page. |

### Notes

- Accepts a numerical series ID, a site URL from detail or player pages, or an app share link in the url parameter.
- The endpoint does not support pagination and delivers all available related titles in one call.
- The limit parameter restricts the response length without requesting extra entries.
- Engagement statistics like bookmarks, likes, and heat index are omitted and must be fetched from the series detail endpoint.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/related-series.json`](../../../catalog/models/hongguo/related-series.json) · Store page: https://www.sandbase.ai/model/hongguo/related-series
