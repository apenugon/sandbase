# Hongguo Short Drama Series Seasons API: pricing, parameters and code examples

`hongguo/series-seasons` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fseries-seasons#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List all available seasons of a Hongguo short drama series ordered by season number using any season ID or series link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-seasons#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-seasons#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/series-seasons", "url": "7694297771116858393"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/series-seasons', {'url': '7694297771116858393'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/series-seasons", {
  "url": "7694297771116858393"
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
	result, err := c.Run(ctx, "hongguo/series-seasons", sandbase.Params{
		"url": "7694297771116858393",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/series-seasons` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Any season of the series: its series ID (a long digit string, the id on search and toplist rows) or a series link such as https://hongguoduanju.com/detail?series_id=<ID>.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the complete list of released seasons associated with a Hongguo short drama franchise. It accepts a series ID, web URL, or mobile share link from any single season within the series. Each entry includes metadata, platform heat scores, ratings, engagement counts, and completion status.

### Use cases

- Navigate through all sequential releases of a multi-season short drama.
- Track engagement score trends and ratings across subsequent seasons of a title.
- Catalog episode counts and descriptions across an entire franchise archive.
- Identify whether a standalone drama entry belongs to an ongoing multi-season production.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/series-seasons" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "7694297771116858393"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Any season of the series: its series ID (a long digit string, the id on search and toplist rows) or a series link such as https://hongguoduanju.com/detail?series_id=<ID>. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_seasons",
  "count": 7,
  "platform": "hongguo",
  "results": [
    {
      "bookmark_count": 1425000,
      "bookmark_count_estimated": true,
      "collected_at": "2026-12-27T08:40:31+00:00",
      "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/e71f972ebc1632eaa0e037e22c070ab3~tplv-81nmtwyey9-superreso-aifit:1200:0.image?lk3s=253f70db&x-expires=180354...",
      "description": "国公府的少年素来行事张扬，常惹出诸多风波。他头脑机敏，善于琢磨生计，机缘之下涉足酿酒行当，凭独到手艺创出名号，在市井间闯出一番局面。周旋于权贵同辈与各方势力之间，他屡屡应对各类纷争，在是非纠葛中跌撞成长，于时代浪潮里找寻属于自己的立足之道。",
      "episode_count": 691,
      "hot_score": 45176140,
      "hot_score_label": "4517万热度",
      "id": "7685711786045082648",
      "is_finished": true,
      "is_paid": false,
      "license_no": "（番茄）网微剧备字（2026）第964531号",
      "like_count": 5729000,
      "like_count_estimated": true,
      "platform": "hongguo",
      "rank": 1,
      "rating": 8,
      "rating_scale": 10,
      "season_id": "7688244456272694296",
      "season_number": 1,
      "status_label": "全691集",
      "tags": [
        "古装"
      ],
      "title": "执掌京师书院誉满国子监",
      "url": "https://hongguoduanju.com/detail?series_id=7685711786045082648"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique series ID for the specific season entry. |
| `results[].season_id` | Identifier shared across all seasons belonging to the same franchise. |
| `results[].season_number` | Sequential chronological order of the season. |
| `results[].title` | Title of the specific season. |
| `results[].hot_score` | Platform heat index score indicating popularity. |
| `results[].rating` | User rating scored out of 10. |
| `results[].episode_count` | Total count of episodes released in this season. |
| `results[].bookmark_count_estimated` | Boolean indicating whether the bookmark count was rounded by the platform. |
| `results[].is_finished` | Boolean flag indicating if the season has concluded. |

### Notes

- Accepts a series ID string, standard browser URL, or mobile app share link.
- Results return unpaginated; series with seven or more seasons return only the first few seasons alongside the queried season.
- Series consisting of only one season return a single item containing their own details.
- Unreleased future seasons are excluded from the output.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/series-seasons.json`](../../../catalog/models/hongguo/series-seasons.json) · Store page: https://www.sandbase.ai/model/hongguo/series-seasons
