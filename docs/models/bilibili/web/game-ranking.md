# Bilibili Game Rankings API: pricing, parameters and code examples

`bilibili/web/game-ranking` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-ranking#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieve game leaderboard rankings from Bilibili by category, including popular titles, top-rated releases, reservations, and PC clients.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-ranking"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-ranking", {});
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
	result, err := c.Run(ctx, "bilibili/web/game-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Items per page  |
| `ranking_type` | integer |  | Ranking type.  |

## Details

This API retrieves curated game rankings across multiple categories on Bilibili. Callers supply a ranking category code alongside pagination parameters to browse leaderboard entries. The response returns game details such as developer names, community ratings, genres, and package download links.

### Use cases

- Track trending mobile and PC games across Bilibili leaderboards.
- Monitor community review volumes and rating scores for popular releases.
- Collect version numbers and direct Android package URLs for cataloged games.
- Identify upcoming titles with high pre-registration and reservation activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ranking_type` | integer | No | Ranking type. |
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Items per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "hot_list": [
      {
        "android_book_link": "",
        "android_download_link": "https://pkg.biligame.com/games/byzc_1.0.0.0_20261202_031910_59fe1.apk",
        "android_download_link2": "https://pkgdl.biligame.net/games/byzc_1.0.0.0_20261202_031910_59fe1.apk",
        "android_game_status": 2,
        "android_game_version": "1.0.0.0",
        "android_latest_update_time": "2026-12-11 09:49:32",
        "android_pkg_name": "com.happyelements.silverpalace.bilibili",
        "android_pkg_size": 507997553,
        "android_pkg_version": 52,
        "android_sign": "9befb76e52bf02e06802b8cd192ea516",
        "authority": "https://app.biligame.com/access_detail?id=114678",
        "button_link": "",
        "button_status": 2,
        "category": {
          "name": "角色扮演",
          "tag_id": "101484810399608196"
        },
        "category_name": "角色扮演",
        "developer_name": "乐元素",
        "download_status": 1,
        "establisher_name": "上海乐元素世界科技有限公司",
        "expanded_name": "",
        "game_base_id": 114678,
        "game_desc": "\"《白银之城》是乐元素自主研发的侦探推理主题大世界动作冒险RPG。故事发生在繁华之下暗流涌动的「白银城」。一座城市，两面虚实，千变局势。\n你将在游戏中调查光怪陆离的案件，结识形形色色的同伴，成为地产大亨或咖啡馆常客，在白银城中交际、侦察、判断、战斗，经历全新的奇遇与冒险。\n\n菲莉亚娜3年，侦探回归此处。\n白银城处...",
        "game_detail_link": "https://www.biligame.com/detail/?id=114678&sourceType=adPut&sourceFrom=1112",
        "game_name": "白银之城",
        "game_name_v2": "白银之城",
        "grade": 8.3,
        "icon": "//i0.hdslb.com/bfs/game/e3429389eb93d7adbeb747343e525023d5f8e885.jpg",
        "ios_book_link": "",
        "ios_game_status": 0,
        "ios_game_version": "",
        "ios_latest_update_time": "",
        "is_android_book": false,
        "is_android_online": true,
        "is_ios_online": true,
        "is_pay_game": false,
        "is_pc_online": true,
        "is_show_pc_sub_title": 1,
        "operator_name": "乐元素",
        "pc_background": "//i0.hdslb.com/bfs/game/dcaa5e90911a08a214b2a77bf6558cc157ae47bb.jpg",
        "pc_book_link": "",
        "pc_download_link": ""
      }
    ]
  },
  "message": "成功",
  "request_id": "dcf32c39ff2a426487465d026fff05ff",
  "ts": 1798346885246
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.hot_list[].game_base_id` | Unique numeric identifier for the game. |
| `data.hot_list[].game_name` | Title of the game. |
| `data.hot_list[].grade` | Community rating score on a ten-point scale. |
| `data.hot_list[].category_name` | Primary genre or classification of the game. |
| `data.hot_list[].developer_name` | Name of the game developer studio. |
| `data.hot_list[].valid_comment_number` | Total count of approved user reviews. |
| `data.hot_list[].android_game_version` | Current build version string for Android. |
| `data.hot_list[].android_download_link` | Direct URL to download the Android installation package. |
| `data.hot_list[].game_desc` | Text description outlining the premise and gameplay. |

### Notes

- Supported `ranking_type` values include 1 (hot), 2 (reputation), 5 (reservations), 6 (new games), 7 (B-index), and 11 (PC).
- The list field name in `data` changes based on `ranking_type`, matching `hot_list`, `good_commend_list`, `order_list`, `new_game_list`, `bindex_list`, or `client_game_list`.
- Pagination is one-based using `page_num` and `page_size`.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-ranking.json`](../../../../catalog/models/bilibili/web/game-ranking.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-ranking
