# NetEase Cloud Music Artist Biography API: pricing, parameters and code examples

`netease-music/artist-bio` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fartist-bio#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get the detailed biography, structured profile sections, and related topic articles for an artist on NetEase Cloud Music using their artist ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-bio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-bio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/artist-bio", "artist_id": "6452"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/artist-bio', {'artist_id': '6452'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/artist-bio", {
  "artist_id": "6452"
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
	result, err := c.Run(ctx, "netease-music/artist-bio", sandbase.Params{
		"artist_id": "6452",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/artist-bio` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `artist_id` | string | yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link.  |

## Details

This endpoint returns an artist's biographical information from NetEase Cloud Music, including a main summary, achievements, notable works, and background descriptions. It also provides related articles and stories associated with the artist. The request accepts either a numeric artist ID or an artist profile URL.

### Use cases

- Displaying comprehensive musician profiles and discography highlights inside music streaming interfaces.
- Cataloging musician career milestones and awards for entertainment research databases.
- Aggregating curated editorial stories and background articles linked to specific artists.
- Powering automated artist information cards in cultural encyclopedias and fan portals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/artist-bio" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "6452"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_bio",
  "platform": "netease_music",
  "results": {
    "collected_at": "2026-12-27T09:05:07+00:00",
    "id": "6452",
    "platform": "netease_music",
    "sections": [
      {
        "content": "获得十五座金曲奖\n两届台湾金曲奖最佳国语男歌手奖\n四届世界音乐大奖最畅销中华区艺人奖\n两届MTV亚洲大奖最受欢迎艺人奖\n四届新加坡金曲奖最受欢迎男歌手奖\nMTV日本录影带奖亚洲杰出艺人奖\n两次获得台湾金曲奖最佳年度歌曲奖\n四次获得台湾金曲奖最佳国语专辑奖\n大中华区8次年度唱片销量冠军\n连续7年获得IFPI香港唱片...",
        "title": "主要成就"
      }
    ],
    "summary": "周杰伦（Jay Chou），1979年1月18日出生于台湾省新北市，祖籍福建省永春县，华语流行乐男歌手、音乐人、演员、导演，毕业于淡江中学 。\n2000年，发行个人首张音乐专辑《Jay》 ，并在华语乐坛获得广泛关注 。2001年，凭借音乐专辑《范特西》奠定其在乐坛的地位 ，并获得三座台湾金曲奖 [38]。2003...",
    "topic_count": 4,
    "topics": [
      {
        "category": "幕后故事",
        "id": "18476099",
        "title": "金曲奖前瞻：喜得贵子的周杰伦和他的床边故事"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique NetEase Cloud Music identifier for the artist. |
| `results.summary` | The introductory biographical text summarizing the artist's background and career. |
| `results.sections[].title` | The heading of a specific biography segment, such as major achievements or representative works. |
| `results.sections[].content` | The detailed textual information contained within the biography segment. |
| `results.topic_count` | The total number of related articles and topic discussions linked to the artist. |
| `results.topics[].id` | The identifier of a related topic article. |
| `results.topics[].title` | The headline of the related topic article. |
| `results.topics[].category` | The editorial section or tag assigned to the topic article, when available. |

### Notes

- The artist_id parameter accepts either a numeric ID string or a full NetEase Cloud Music artist URL.
- The topics array lists associated editorial articles, but its length can be less than topic_count.
- The category field inside topics is optional and may be omitted for certain articles.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/artist-bio.json`](../../../catalog/models/netease-music/artist-bio.json) · Store page: https://www.sandbase.ai/model/netease-music/artist-bio
