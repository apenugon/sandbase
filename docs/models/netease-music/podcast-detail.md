# NetEase Cloud Music Podcast Details API: pricing, parameters and code examples

`netease-music/podcast-detail` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fpodcast-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, host information, subscriber metrics, and category details for a specific NetEase Cloud Music podcast using its ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/podcast-detail", "podcast_id": "792544462"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/podcast-detail', {'podcast_id': '792544462'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/podcast-detail", {
  "podcast_id": "792544462"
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
	result, err := c.Run(ctx, "netease-music/podcast-detail", sandbase.Params{
		"podcast_id": "792544462",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/podcast-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `podcast_id` | string | yes | NetEase Cloud Music podcast ID, such as 792544462, or the podcast's link.  |

## Details

This endpoint returns profile and activity data for a single NetEase Cloud Music podcast or radio program. It requires a podcast identifier or the full web link. Results include episode counts, bookmark counts, host profiles, category labels, and recent activity timestamps.

### Use cases

- Track bookmark and comment counts to evaluate podcast engagement over time.
- Catalog podcast metadata such as show titles, cover images, and category classifications.
- Inspect the timestamp of the latest episode to check whether a show is active.
- Analyze host profiles and episode volumes across different audio genres.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/podcast-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"podcast_id": "792544462"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `podcast_id` | string | Yes | NetEase Cloud Music podcast ID, such as 792544462, or the podcast's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "podcast_detail",
  "platform": "netease_music",
  "results": {
    "bookmark_count": 243092,
    "category_id": "2001",
    "category_name": "创作翻唱",
    "collected_at": "2026-12-27T09:05:27+00:00",
    "comment_count": 167,
    "cover_url": "https://p1.music.126.net/Dk8SWIUBmiiutKNK3rXRYw==/109951163773467863.jpg",
    "created_at": "2019-01-05T05:08:03+00:00",
    "creator_id": "426366432",
    "creator_name": "四十只烤翅",
    "episode_count": 31,
    "id": "792544462",
    "is_paid": false,
    "latest_episode_at": "2020-04-21T15:20:17+00:00",
    "platform": "netease_music",
    "share_count": 950,
    "slogan": "等你很久你还没来,我却已习惯等你",
    "subcategory_name": "抖音热歌",
    "summary": "四合院现场，粗粝而动人",
    "title": "四只烤翅",
    "url": "https://music.163.com/#/djradio?id=792544462"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the podcast. |
| `results.title` | Title of the podcast. |
| `results.creator_name` | Username of the host or account hosting the podcast. |
| `results.bookmark_count` | Total number of users who subscribed to or saved the podcast. |
| `results.episode_count` | Total number of episodes available in the podcast. |
| `results.comment_count` | Total number of comments associated with the podcast. |
| `results.latest_episode_at` | Timestamp of the most recent episode release. |
| `results.category_name` | Primary category assigned to the podcast. |

### Notes

- The podcast_id parameter accepts either the raw numeric ID or the full web link.
- Timestamps use ISO 8601 format with UTC timezone offsets.
- Each request returns data for one podcast.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/podcast-detail.json`](../../../catalog/models/netease-music/podcast-detail.json) · Store page: https://www.sandbase.ai/model/netease-music/podcast-detail
