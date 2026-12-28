# Bilibili Game Details and Media API: pricing, parameters and code examples

`bilibili/web/game-content` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-content#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieves comprehensive game profile information, including release notes, promotional screenshots, descriptions, and metadata for a specific game identifier.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-content#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-content#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-content", "game_base_id": 103496}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-content', {'game_base_id': 103496})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-content", {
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
	result, err := c.Run(ctx, "bilibili/web/game-content", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bilibili/web/game-content` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `game_base_id` | integer | yes | Game ID from the detail URL  |

## Details

This endpoint provides complete game listing details from Bilibili using a unique game base identifier. The response includes text descriptions, patch notes, version numbers, support URLs, and promotional image URLs with dimensions.

### Use cases

- Displaying game overview pages with official screenshots and descriptions.
- Tracking version releases and changelog notes across Android and iOS platforms.
- Categorizing titles using assigned genre tags and topic IDs.
- Providing direct links to game customer service and external communication channels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-content" \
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
    "android_latest_update": "全新7.3版本「她所眷爱的世界」现已推出！\n\n【新角色】安娜丝塔夏、达妮卡\n「霜冕昭苏 · 安娜丝塔夏(冰)」，全至冬的女皇，使用弓的五星冰元素角色，具备使队伍触发星超导/星扩散反应的能力；\n「冬宫侍影 · 达妮卡(雷)」，至冬宫宫廷女仆长，使用双手剑的五星雷元素角色，具备使队伍触发星超导反应的能力。\n\n【新剧情...",
    "android_latest_update_time": "2026-12-16 07:00:00",
    "android_update_time": "2026-12-16 07:00:00",
    "android_version": "7.3.0_49735282_49816948",
    "book_award": "",
    "custom_desc": "",
    "custom_title": "",
    "customer_service_url": "https://bilibiligame.aihelpcn.net/webchatv5/#/bilibiligame_platform_39d418738fd10c47828f973fcbb0c73d?entranceId=E001&applicationName=原神",
    "desc": "在七种元素交汇的大陆——「提瓦特」，每个人都可以成为神。\n\n你从世界之外漂流而来，降临大地。在这广阔的世界中，你自由旅行、结识同伴、寻找掌控尘世元素的七神，直到与分离的血亲重聚，在终点见证一切旅途的沉淀。\n\n维系者正在死去，创造者尚未到来。面对无法掌控的境遇，人类总会喟叹自身的无力……\n但在人生最陡峭的转折处，若...",
    "dev_introduction": "亲爱的旅行者：\n全新7.3版本「她所眷爱的世界」现已推出！\n各位旅行者重新下载客户端后即可继续进行体验。此次更新资源较大，建议旅行者在WiFi环境下进行版本升级。\n\n〓更新内容简介〓\n【新角色】安娜丝塔夏、达妮卡\n「霜冕昭苏 · 安娜丝塔夏(冰)」，全至冬的女皇，使用弓的五星冰元素角色，具备使队伍触发星超导/星扩...",
    "editor_recommend": "",
    "forum_link": "",
    "game_base_id": 103496,
    "game_weibo_url": "",
    "game_weixin_image": "",
    "ios_latest_update": "",
    "ios_latest_update_time": "",
    "ios_update_time": "",
    "ios_version": "",
    "qq_group_list": [],
    "screen_shots": [
      {
        "height": 720,
        "url": "//i0.hdslb.com/bfs/game/5ed96a2778891ebd9932618fa704a5fa4ccda943.jpg",
        "width": 1280
      }
    ],
    "tag_list": [
      {
        "name": "角色扮演",
        "tag_id": "101484810399608196",
        "type": 0
      }
    ],
    "title": "原神"
  },
  "message": "成功",
  "request_id": "67775cef944d48df9fb78a41b4fc6ef5",
  "ts": 1798346874486
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.title` | Official name of the game. |
| `data.desc` | Full text description and story premise of the game. |
| `data.android_version` | Current build and release version string for Android. |
| `data.customer_service_url` | Direct link to the dedicated customer support portal. |
| `data.screen_shots[].url` | Direct URL path to the promotional screenshot image. |
| `data.screen_shots[].width` | Width of the screenshot image in pixels. |
| `data.tag_list[].name` | Label for the genre or classification tag. |
| `data.tag_list[].tag_id` | Unique numeric string identifying the classification tag. |

### Notes

- Requires game_base_id as an integer parameter corresponding to the title ID.
- Fields for platforms with no release data, such as iOS fields in the sample, return empty strings.
- Image URLs in screen_shots use protocol-relative format and require prepending https: for standard web access.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-content.json`](../../../../catalog/models/bilibili/web/game-content.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-content
