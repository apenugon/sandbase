# Hongguo Short Drama Bullet Comments API: pricing, parameters and code examples

`hongguo/danmaku` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fdanmaku#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List timed on-screen bullet comments for a specific episode of a Hongguo short drama series using its series ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fdanmaku#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fdanmaku#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/danmaku", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/danmaku', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/danmaku", {
  "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"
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
	result, err := c.Run(ctx, "hongguo/danmaku", sandbase.Params{
		"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/danmaku` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `episode` | integer |  | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected.  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

Returns sample bullet comments with playback timestamps for an episode of a Hongguo short drama series. Provide a series ID, website link, or app share link alongside an episode index from 1 to 5. Each response page covers a 30-second playback segment, requiring pagination tokens to advance through the episode.

### Use cases

- Analyze viewer sentiment and reactions across specific scenes or plot twists in an episode.
- Identify high-engagement moments where viewer comment frequency spikes during playback.
- Track common viewer remarks, memes, or recurring catchphrases tied to particular characters.
- Monitor audience reception across the opening five episodes to evaluate viewer drop-off patterns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/danmaku" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |
| `episode` | integer | No | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected. |
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "danmaku",
  "count": 44,
  "next_page_token": "pt1.OkVdP59ht8OawYXgtIp-rMNySf0fu7UIphqyz8CLN-HIgMOmHcXuJ1KgZqs8JlhxkjDnP3AU49wdP3VHxzwgKfYAL4_MJJ74_IvlwKbyYwKPbsn6aTcJO6xw1zVR4W90b3yicqqJCluOM1Ym6qxc44LFb...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "collected_at": "2026-12-27T08:40:19+00:00",
      "episode_index": 1,
      "id": "7718760048440705817",
      "offset_sec": 0.282,
      "platform": "hongguo",
      "post_id": "v1_RkFJ7cllMOwtidYodqvp-3gAmY8",
      "rank": 1,
      "series_id": "7703596559572667454",
      "text": "神葫芦到手！"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of bullet comments returned in the current segment. |
| `next_page_token` | Token passed to the next request to fetch the subsequent segment. |
| `pagination.has_more` | Flag indicating whether additional segments exist for the episode. |
| `results[].id` | Unique identifier of the bullet comment. |
| `results[].episode_index` | Episode number associated with the comment. |
| `results[].offset_sec` | Time position in seconds from the start of the episode where the comment appears. |
| `results[].text` | Text body of the on-screen bullet comment. |
| `results[].series_id` | Unique identifier of the drama series. |

### Notes

- The url parameter accepts a series ID, a web player or detail URL, or an app share URL.
- Only episodes 1 through 5 are available; requests specifying other episode numbers are rejected.
- Each page corresponds to a 30-second segment; segments without comments return empty lists but still include a next_page_token until the episode finishes.
- Pass next_page_token back without modifying other parameters to traverse through consecutive segments.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/danmaku.json`](../../../catalog/models/hongguo/danmaku.json) · Store page: https://www.sandbase.ai/model/hongguo/danmaku
