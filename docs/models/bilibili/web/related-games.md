# Bilibili Related Games API: pricing, parameters and code examples

`bilibili/web/related-games` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Frelated-games#inspect)

**Price:** $0.001 per call · **Modes:** sync

List related games for a specified game ID along with metadata, ratings, and download links.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Frelated-games#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Frelated-games#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/related-games", "game_base_id": 103496}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/related-games', {'game_base_id': 103496})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/related-games", {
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
	result, err := c.Run(ctx, "bilibili/web/related-games", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bilibili/web/related-games` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `game_base_id` | integer | yes | Game ID from the detail URL  |

## Details

Retrieve games related to a target title on Bilibili Game Center using its base identifier. The response includes titles, package details, developer information, ratings, and tags for each associated title. It also provides identifiers that connect directly to individual game detail endpoints.

### Use cases

- Populate recommended game sections based on a selected title.
- Retrieve associated game identifiers to query detailed game profile endpoints.
- Analyze genre tags and shared audiences across interconnected titles.
- Extract package names and direct installation URLs for related Android releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/related-games" \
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
  "data": [
    {
      "android_download_link": "https://pkg.biligame.com/games/xlzl_4.3.0_20261125_105234_14561.apk",
      "android_download_link2": "https://pkgdl.biligame.net/games/xlzl_4.3.0_20261125_105234_14561.apk",
      "android_game_status": 2,
      "android_game_version": "4.3.0",
      "android_latest_update_time": "2026-12-07 10:49:36",
      "android_pkg_name": "com.migu.mgxlzl.bilibili",
      "android_pkg_size": 887094375,
      "android_pkg_version": 430,
      "android_sign": "daa043c06b8bdeb6e9410b7a7975e9d7",
      "authority": "https://app.biligame.com/access_detail?id=118721",
      "button_status": 2,
      "developer_name": "上海歆瑷网络科技有限公司",
      "download_status": 1,
      "establisher_name": "咪咕互动娱乐有限公司",
      "expanded_name": "",
      "expended_name": "",
      "game_base_id": 118721,
      "game_detail_link": "https://www.biligame.com/detail/?id=118721&sourceType=adPut&sourceFrom=1112",
      "game_name": "驯龙之旅",
      "game_name_v2": "驯龙之旅",
      "grade": 8.8,
      "grade_status": 2,
      "icon": "//i0.hdslb.com/bfs/game/3dabb95caca1e54d7977fb61d15f34cfbcc4f806.jpg",
      "ios_game_status": 0,
      "is_android_book": false,
      "is_android_online": true,
      "is_ios_online": true,
      "is_pc_online": true,
      "operator_name": "咪咕互动娱乐有限公司",
      "order": 1,
      "pc_background": "//i0.hdslb.com/bfs/game/3a30807a69ca2c0b98bbdb6e039f81a8a766917a.jpg",
      "pc_book_link": "",
      "pc_download_link": "",
      "pc_download_link2": "",
      "pc_game_status": 3,
      "pc_logo": "//i0.hdslb.com/bfs/game/8f610bdb579a908a139e9f85ee4a2a38568d44a0.png",
      "platform": "Android",
      "postfix_list": [],
      "privacy_policy_link": "https://xlzl.migufun.com:8443/privacy.html",
      "purchase_type": 0
    }
  ],
  "message": "成功",
  "request_id": "08b25cf7a4a24bcb8ae24ec927338646",
  "ts": 1798346880289
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | Response status code where 0 indicates success. |
| `data[].game_base_id` | Unique numeric identifier of the related game. |
| `data[].game_name` | Title of the related game. |
| `data[].grade` | User rating score of the game out of 10. |
| `data[].developer_name` | Name of the studio or entity that produced the game. |
| `data[].android_pkg_name` | Android application package name. |
| `data[].android_download_link` | Direct URL to download the game installation package. |
| `data[].tags[].name` | Genre or topic label assigned to the title. |
| `data[].related_pc_game.game_base_id` | Identifier for the corresponding desktop edition when available. |

### Notes

- Requires a valid integer game_base_id from the Bilibili game detail page URL.
- Returns a list under the data key without pagination parameters.
- Related PC edition details are nested inside the related_pc_game object when applicable.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/related-games.json`](../../../../catalog/models/bilibili/web/related-games.json) · Store page: https://www.sandbase.ai/model/bilibili/web/related-games
