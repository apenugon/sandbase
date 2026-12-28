# Dianping Note Details API: pricing, parameters and code examples

`dianping/note-detail` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fnote-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed data for a specific Dianping exploration note using its numeric ID or discovery URL. Returns note content, author profiles, associated shops, engagement counts, and media links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fnote-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fnote-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/note-detail", "url": "https://m.dianping.com/discovery/2414585861"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/note-detail', {'url': 'https://m.dianping.com/discovery/2414585861'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/note-detail", {
  "url": "https://m.dianping.com/discovery/2414585861"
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
	result, err := c.Run(ctx, "dianping/note-detail", sandbase.Params{
		"url": "https://m.dianping.com/discovery/2414585861",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/note-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On shop_detail: a shop ID such as 57770318 or a shop link such as https://www.dianping.com/shop/57770318. On note_detail: a note ID (digits) or a note link such as https://m.dianping.com/discovery/2414585861. Other…  |

## Details

This endpoint retrieves information for a single Dianping exploration note (探店笔记). It extracts the note text, media files, author metrics, attached shop information, and recommended posts. Pass either a numeric note ID or a full Dianping discovery URL in the request parameter.

### Use cases

- Extract full review text and image URLs from Dianping exploration notes.
- Retrieve author profile data including follower counts, user level, and location.
- Identify specific shops tagged within consumer review posts.
- Track engagement metrics like like counts, comment counts, and view counts across recommended notes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/note-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://m.dianping.com/discovery/2414585861"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On shop_detail: a shop ID such as 57770318 or a shop link such as https://www.dianping.com/shop/57770318. On note_detail: a note ID (digits) or a note link such as https://m.dianping.com/discovery/2414585861. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "note_detail",
  "platform": "dianping",
  "results": {
    "author_avatar_url": "https://p1.meituan.net/userheadpicbackend/a146869f9878c9c79e007573ff6be41853600.jpg%4070w_70h_1e_1c_1l%7Cwatermark%3D0",
    "author_city": "青岛",
    "author_follower_count": 186,
    "author_id": "19074485",
    "author_level": 8,
    "author_name": "rabbitjean11",
    "collected_at": "2026-12-27T08:38:30+00:00",
    "comment_count": 0,
    "comments_preview": [],
    "id": "2414585861",
    "image_count": 10,
    "image_urls": [
      "https://qcloud.dpfile.com/pc/2i9MXIteFKMqKv5zIx--5WHdefCorMCO1o9odXTK-9irppd5nAzZ7irlqFq5lAEqMSA7eJMy80BwuDqlQwqdglEuLYk00OmSS1IdNpm8K8sG4JN9RIm2mTKcbLtc2o2v..."
    ],
    "like_count": 1,
    "platform": "dianping",
    "posted_at": "2025-08-22T16:44:09+00:00",
    "recommended_notes": [
      {
        "author_name": "。一只可达鸭",
        "comment_count": 1,
        "id": "474924108",
        "shop_id": "79876281",
        "thumbnail_url": "https://qcloud.dpfile.com/pc/v0n66oRmQ22AGSyAZyf3JlkXtXx1YenZ6itOZFlZaPMTo3poAL0bffK1fGJV5KvXUWUFyIZlyl7vSXF-UZ_9q1EuLYk00OmSS1IdNpm8K8sG4JN9RIm2mTKcbLtc2o2v...",
        "title": "脆脆的，推荐，锅贴家的毛豆也很好吃",
        "url": "https://m.dianping.com/discovery/474924108",
        "view_count": 6817
      }
    ],
    "related_shops": [
      {
        "avg_price": 87,
        "branch_name": "洛阳路店",
        "category": "重庆火锅",
        "category_id": "32733",
        "image_url": "https://img.meituan.net/content/9ac6d1cfd21ca2ef09d03a5af599fba6348521.jpg%40132w_132h_1e_1c_1l%7Cwatermark%3D1%26%26r%3D2%26p%3D9%26x%3D2%26y%3D2%26relative...",
        "neighborhood": "万科未来城",
        "rating_star_label": "5星",
        "shop_id": "100178529",
        "shop_name": "姜婆娘火锅·重庆山里的",
        "shop_url": "https://www.dianping.com/shop/100178529"
      }
    ],
    "shop_id": "100178529",
    "tags": [],
    "text": "之前在老店吃过，洛阳路的新店据说地方更大，第一时间过来试试\n位置还挺方便的，正好在公交车站旁边，这个店有院子，晚上吹着小风吃吃火锅真的很爽，院子里很有乡村感。\n火锅锅底还是惯例红汤，他家的汤底里加了老鹰茶，不会上火\n鳝鱼仍然是鲜甜软嫩，现杀的特别新鲜，而且特别肥厚，秋后的鳝鱼格外的香，推荐试试\n大刀腰片也非常出色...",
    "thumbnail_url": "https://qcloud.dpfile.com/pc/2i9MXIteFKMqKv5zIx--5WHdefCorMCO1o9odXTK-9irppd5nAzZ7irlqFq5lAEqMSA7eJMy80BwuDqlQwqdglEuLYk00OmSS1IdNpm8K8sG4JN9RIm2mTKcbLtc2o2v...",
    "title": "火热火锅情～",
    "url": "https://m.dianping.com/discovery/2414585861"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the Dianping note. |
| `results.title` | The headline or title assigned to the note. |
| `results.text` | The full text content of the note review. |
| `results.author_id` | The unique identifier of the user who posted the note. |
| `results.author_follower_count` | The total number of followers the note author has. |
| `results.image_urls[]` | Direct URLs to full-size images included in the note. |
| `results.related_shops[].shop_id` | The identifier of a venue or restaurant associated with the note. |
| `results.related_shops[].rating_star_label` | The star rating label of the tagged shop. |
| `results.recommended_notes[].id` | The note identifier of an algorithmically suggested related post. |

### Notes

- The url parameter accepts either raw numeric note IDs or web links containing dianping.com/discovery/.
- Invalid URL patterns and non-numeric identifiers are rejected automatically.
- The comments_preview field returns only the initial comments displayed on the page, while comment_count provides the total number of comments.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/note-detail.json`](../../../catalog/models/dianping/note-detail.json) · Store page: https://www.sandbase.ai/model/dianping/note-detail
