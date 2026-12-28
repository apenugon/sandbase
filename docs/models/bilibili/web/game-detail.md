# Bilibili Game Details API: pricing, parameters and code examples

`bilibili/web/game-detail` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-detail#inspect)

**Price:** $0.001 per call · **Modes:** sync

Get game metadata, user ratings, community engagement counts, and installation links using a game base identifier.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-detail", "game_base_id": 103496}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-detail', {'game_base_id': 103496})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-detail", {
  "game_base_id": 103496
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
	result, err := c.Run(ctx, "bilibili/web/game-detail", sandbase.Params{
		"game_base_id": 103496,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `game_base_id` | integer | yes | Game ID from the detail URL  |

## Details

This endpoint returns detailed profile information for a Bilibili game listing, including developer credits, descriptions, category tags, and media assets. It also delivers community performance indicators such as average rating, comment totals, download metrics, and follower numbers. Requests require a single integer representing the target game base ID.

### Use cases

- Track user ratings, comment counts, and download figures for game market research.
- Display media assets, trailer videos, and game descriptions in gaming content catalogs.
- Extract package links and version numbers for Android and PC game monitoring.
- Map cross-platform releases by evaluating linked mobile and PC game entries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_base_id": 103496}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_base_id` | integer | Yes | Game ID from the detail URL |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "android_book_link": "",
    "android_download_link": "https://pkg.biligame.com/games/ys_7.3.0_49735282_49816948_20261208_124500_cee17.apk",
    "android_download_link2": "https://pkgdl.biligame.net/games/ys_7.3.0_49735282_49816948_20261208_124500_cee17.apk",
    "android_game_status": 0,
    "android_game_status_v2": 2,
    "android_pkg_name": "com.miHoYo.ys.bilibili",
    "android_pkg_size": 534685797,
    "android_pkg_ver": 1277,
    "android_sign": "1937a8f6076eedb1212a4a1d608f7635",
    "authority": "https://app.biligame.com/access_detail?id=103496",
    "comment_number": 576837,
    "desc": "在七种元素交汇的大陆——「提瓦特」，每个人都可以成为神。\n\n你从世界之外漂流而来，降临大地。在这广阔的世界中，你自由旅行、结识同伴、寻找掌控尘世元素的七神，直到与分离的血亲重聚，在终点见证一切旅途的沉淀。\n\n维系者正在死去，创造者尚未到来。面对无法掌控的境遇，人类总会喟叹自身的无力……\n但在人生最陡峭的转折处，若...",
    "developer_name": "上海米哈游影铁科技有限公司",
    "download_count": 40694669,
    "download_status": 1,
    "establisher_name": "上海米哈游影铁科技有限公司",
    "expanded_name": "",
    "expended_name": "",
    "follow_num": 17833492,
    "forum_link": "",
    "game_base_id": 103496,
    "game_detail_link": "https://www.biligame.com/detail/?id=103496&sourceType=adPut&sourceFrom=1112",
    "game_name_v2": "原神",
    "game_rank": 4,
    "grade": 6.5,
    "icon": "//i0.hdslb.com/bfs/game/c94f11ebc80e85bac4cc5efcfb8354371d217641.png",
    "ios_book_link": "",
    "ios_download_link": "",
    "ios_game_status": 7,
    "ios_game_status_v2": 0,
    "is_android_online": true,
    "is_followed": false,
    "is_ios_online": true,
    "is_main_game": true,
    "is_pc_online": true,
    "is_show_android": 1,
    "is_show_ios": 1,
    "is_show_pc": 1,
    "is_show_pc_sub_title": 0,
    "is_show_same_server_tag": false
  },
  "message": "成功",
  "request_id": "ab6a924df41e4bb5a60b96cad2a91643",
  "ts": 1798346872573
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.game_base_id` | Unique numeric identifier for the game entry. |
| `data.game_name_v2` | Primary title of the game. |
| `data.grade` | Community rating score out of 10. |
| `data.comment_number` | Total count of user comments on the game listing. |
| `data.download_count` | Total number of recorded downloads on the platform. |
| `data.follow_num` | Total number of users following the game page. |
| `data.developer_name` | Name of the development studio or company. |
| `data.android_download_link` | Direct URL to the Android installation package. |
| `data.tag_list[].name` | Category or genre label assigned to the game. |
| `data.video_list[].bvid` | Bilibili video identifier for associated preview or trailer media. |

### Notes

- The game_base_id parameter matches the numeric ID present in the game detail web URL.
- Boolean flags indicate platform availability across Android, iOS, and PC releases.
- Related PC editions and cross-platform counterparts appear under related_pc_game and multiple_ends_switch_tab_list.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-detail.json`](../../../../catalog/models/bilibili/web/game-detail.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-detail
