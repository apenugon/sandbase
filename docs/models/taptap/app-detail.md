# TapTap Game Details API: pricing, parameters and code examples

`taptap/app-detail` · data API · TapTap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/taptap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taptap%2Fapp-detail#inspect)

**Price:** $0.002313 per run in this example (actual price may vary) · **Modes:** sync

Look up comprehensive metadata for a specific TapTap game listing using its numeric ID or page link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002313 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002313)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Fapp-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Fapp-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taptap/app-detail", "app_id": "168332"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taptap/app-detail', {'app_id': '168332'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taptap/app-detail", {
  "app_id": "168332"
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
	result, err := c.Run(ctx, "taptap/app-detail", sandbase.Params{
		"app_id": "168332",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taptap/app-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `app_id` | string | yes | Game number, such as 168332, or the game's taptap.cn link.  |

## Details

This endpoint returns detailed store information for a single game on TapTap, including overall and recent ratings, total downloads, developer info, and chart rankings. It requires a valid game identifier or full TapTap URL. The output also includes category tags, screenshots, and platform system requirements.

### Use cases

- Track long-term and recent player rating metrics for specific mobile games.
- Monitor total download counts and chart rankings for competitive market analysis.
- Extract game descriptions, promotional screenshots, and genre tags for media catalogs.
- Inspect minimum hardware and operating system specifications for cross-platform titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taptap/app-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "168332"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | Game number, such as 168332, or the game's taptap.cn link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "app_detail",
  "platform": "taptap",
  "results": {
    "app_id": "168332",
    "banner_url": "https://img-tc.tapimg.com/market/images/06ebf056f83621b563b642976a90a802.jpg/_tap_banner.jpg",
    "description": "在七种元素交汇的大陆——「提瓦特」，每个人都可以成为神。你从世界之外漂流而来，降临大地。在这广阔的世界中，你自由旅行、结识同伴、寻找掌控尘世元素的七神，直到与分离的血亲重聚，在终点见证一切旅途的沉淀。维系者正在死去，创造者尚未到来。面对无法掌控的境遇，人类总会喟叹自身的无力……\n但在人生最陡峭的转折处，若有凡人的...",
    "developer": "miHoYo",
    "developer_id": "3103",
    "download_count": 95079405,
    "follower_count": 39875605,
    "icon_url": "https://img-tc.tapimg.com/market/images/4c441769b5fb3b670c8b59a6124d9ff2.png/_tap_appicon.jpg",
    "package_name": "com.miHoYo.Yuanshen",
    "platform": "taptap",
    "rank_label": "热门下载榜 #7",
    "rating": 7.9,
    "rating_scale": 10,
    "recent_rating": 6.6,
    "released_at": "2020-09-27T16:00:00+00:00",
    "review_count": 510302,
    "screenshot_urls": [
      "https://img-tc.tapimg.com/market/images/b2a614a46cfd56c4d6cb0d48c3877e1f.jpg/_tap_screenshot.jpg"
    ],
    "supported_platforms": [
      "android"
    ],
    "system_requirements": {
      "windows": {
        "lowest": [
          {
            "text": "Windows 10（64 位）",
            "title": "操作系统",
            "type": "text"
          }
        ],
        "recommend": []
      }
    },
    "tags": [
      "开放世界"
    ],
    "title": "原神",
    "updated_at": "2026-11-20T03:00:02+00:00",
    "url": "https://www.taptap.cn/app/168332",
    "wish_count": 1552
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The localized title of the game. |
| `results.app_id` | The unique numeric identifier for the game on TapTap. |
| `results.developer` | The name of the studio or entity responsible for the game. |
| `results.rating` | The all-time average user rating score out of 10. |
| `results.recent_rating` | The average user rating score based on recent reviews. |
| `results.download_count` | The cumulative number of downloads recorded on the platform. |
| `results.rank_label` | The current leaderboard placement and chart name. |
| `results.screenshot_urls[]` | Direct URLs to official game preview images. |
| `results.tags[]` | Category and genre tags associated with the game. |
| `results.system_requirements.windows.lowest[].text` | Specific hardware or software criteria required to run the game on Windows. |

### Notes

- The app_id parameter accepts either the numeric game ID or the complete taptap.cn game page link.
- Ratings use a scale out of 10 as indicated by the rating_scale field.
- Hardware requirement objects are populated only for games that support desktop platforms such as Windows.

### Pricing

$0.002313 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taptap/app-detail.json`](../../../catalog/models/taptap/app-detail.json) · Store page: https://www.sandbase.ai/model/taptap/app-detail
