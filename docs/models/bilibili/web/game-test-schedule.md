# Bilibili Game Test Schedule API: pricing, parameters and code examples

`bilibili/web/game-test-schedule` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-test-schedule#inspect)

**Price:** $0.001 per call · **Modes:** sync

List upcoming game testing dates, testing phases, and game metadata using pagination parameters.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-test-schedule#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-test-schedule#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-test-schedule"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-test-schedule', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-test-schedule", {});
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
	result, err := c.Run(ctx, "bilibili/web/game-test-schedule", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-test-schedule` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Items per page  |

## Details

Retrieve a paginated schedule of upcoming video game tests on Bilibili, including test types and launch timestamps. The endpoint accepts a page number and page size to navigate through scheduled events. Each entry supplies game titles, developer and operator details, user ratings, and associated tags.

### Use cases

- Track scheduled open or closed beta testing windows for mobile and PC games.
- Populate a gaming calendar with upcoming public testing launch dates.
- Analyze developer and operator activity across upcoming gaming titles.
- Monitor user review scores and genre classifications for titles entering testing phases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-test-schedule" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Items per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": [
    {
      "android_book_link": "",
      "android_game_status": 1,
      "android_game_version": "",
      "android_latest_update_time": "",
      "android_pkg_name": "",
      "android_sign": "",
      "authority": "https://app.biligame.com/access_detail?id=120985",
      "button_link": "",
      "button_status": 1,
      "category": {
        "name": "模拟经营",
        "tag_id": "101492584663127463"
      },
      "category_name": "模拟经营",
      "developer_name": "鹿鸣游戏",
      "download_status": 1,
      "establisher_name": "深圳雷霆信息技术有限公司",
      "expanded_name": "",
      "game_base_id": 120985,
      "game_desc": "公测定档12月29日！入宫首月领500抽！ \n原班人马代言！甄上瘾的宫廷模拟经营！\n\n全新正版授权的宫廷模拟经营手游《甄嬛传》，你可以选择重走甄嬛的晋升路，组建后宫人脉群、拉拢各方势力、打造专属宫廷造型，亲手改写自己的宫斗剧本；也可以选择后宫的另一种活法，经营御膳舫、太医院甚至是种田，开创宫里事业，享受轻松经营的...",
      "game_detail_link": "https://www.biligame.com/detail/?id=120985&sourceType=adPut&sourceFrom=1112",
      "game_name": "甄嬛传",
      "game_name_v2": "甄嬛传",
      "grade": 4.9,
      "icon": "//i0.hdslb.com/bfs/game/0c41e51f62a5131c9d5ab463c520ad91073ab43c.jpg",
      "ios_book_link": "",
      "ios_game_status": 0,
      "ios_game_version": "",
      "ios_latest_update_time": "",
      "is_android_book": false,
      "is_android_online": true,
      "is_ios_online": true,
      "is_pay_game": false,
      "is_pc_online": true,
      "is_precise_time": 2,
      "is_show_pc_sub_title": 0,
      "operator_name": "雷霆游戏",
      "pc_background": "//i0.hdslb.com/bfs/game/0885390d07dd8f82555c68fbe14c5e1f3499b70d.jpg",
      "pc_book_link": "",
      "pc_download_link": "",
      "pc_download_link2": "",
      "pc_game_status": 0,
      "pc_logo": "//i0.hdslb.com/bfs/game/ac01fd3cfc5af903acf20bbcc53ad5a554e1be62.png"
    }
  ],
  "message": "成功",
  "request_id": "082747fde230422d8024e4dd0be43c45",
  "ts": 1798346886400
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].game_base_id` | Unique numeric identifier for the game. |
| `data[].game_name` | Title of the game scheduled for testing. |
| `data[].start_test_time` | Unix millisecond timestamp indicating when the test begins. |
| `data[].start_test_type` | Phase or type of the test, such as an open beta. |
| `data[].category_name` | Primary genre classification of the game. |
| `data[].developer_name` | Company or studio that developed the game. |
| `data[].operator_name` | Operating or distributing entity for the game. |
| `data[].grade` | Average user review score for the title. |
| `data[].tag_names[]` | Descriptive keyword label applied to the game. |

### Notes

- Pagination uses one-based indexing via the page_num parameter.
- The page_size parameter determines the maximum number of titles returned per request.
- Time values like start_test_time and ts are formatted as Unix millisecond timestamps.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-test-schedule.json`](../../../../catalog/models/bilibili/web/game-test-schedule.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-test-schedule
