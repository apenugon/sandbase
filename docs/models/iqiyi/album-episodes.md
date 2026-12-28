# iQIYI Episode List API: pricing, parameters and code examples

`iqiyi/album-episodes` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Falbum-episodes#inspect)

**Price:** $0.002146 per run in this example (actual price may vary) · **Modes:** sync

List episodes for an iQIYI show album, including episode titles, descriptions, durations, and streaming URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002146 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002146)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Falbum-episodes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Falbum-episodes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/album-episodes", "album_id": "106741901"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/album-episodes', {'album_id': '106741901'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/album-episodes", {
  "album_id": "106741901"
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
	result, err := c.Run(ctx, "iqiyi/album-episodes", sandbase.Params{
		"album_id": "106741901",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/album-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `album_id` | string | yes | The show's numeric album ID, the album_id on search_suggest, toplist or library rows.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Retrieve paginated episode details for an iQIYI series using its numeric album ID. Each response includes up to 50 episodes with episode numbers, runtimes, VIP access flags, and video links. Subsequent batches require passing the next page token from the prior response.

### Use cases

- Catalog full episode indexes for television series and animated shows.
- Track episode runtimes and subtitles for media metadata enrichment.
- Check VIP restrictions and exclusivity flags across episodes in an album.
- Generate direct navigation links to specific show episodes for streaming directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/album-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"album_id": "106741901"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `album_id` | string | Yes | The show's numeric album ID, the album_id on search_suggest, toplist or library rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "album_episodes",
  "count": 50,
  "next_page_token": "pt1.DVG5DqJzQ9S_rxIeCSqmSo6FIVkhZthFos4A5eoykwmNrH9smdF2Bf8_mARHpTufpscao3fzQDnFLPlW59Wg5wC3OFnkyBpycqJuyJcCoSnl02Ft_rdDh3r9XDCnHh1LDYnwassPb_cHiCIxbsQrQTXCS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "iqiyi",
  "results": [
    {
      "album_id": "106741901",
      "description": "酒会现场发生山崎总经理被害事件。解决这个事件的是以福尔摩斯式的推理能力而声名大噪的高中生侦探——工藤新一。某天，新一和自己青梅竹马的同班同学毛利兰相约到游乐场游玩时，意外的在云霄飞车上遇到了杀人事件，在新一的推理下，很快协助警方破了这个案子。不过，这时有两个黑衣人的身影进入了新一的视线……",
      "duration_sec": 1488,
      "duration_seconds": 1488,
      "id": "108648400",
      "image_url": "https://pic7.iqiyipic.com/image/20171025/70/30/v_50186484_m_601_m1.jpg",
      "is_exclusive": false,
      "is_vip": false,
      "order": 1,
      "platform": "iqiyi",
      "published_at": "2012-04-16T01:07:40+00:00",
      "subtitle": "云霄飞车杀人事件",
      "title": "名侦探柯南第1集",
      "total_count": 1285,
      "url": "https://www.iqiyi.com/v_19rrjzcqm4.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the individual episode. |
| `results[].title` | The title of the episode. |
| `results[].order` | The episode sequence number within the show. |
| `results[].duration_seconds` | The total runtime of the episode in seconds. |
| `results[].is_vip` | Indicates whether watching the episode requires an active VIP subscription. |
| `results[].url` | The web URL to stream the episode on iQIYI. |
| `results[].total_count` | The total number of episodes belonging to the album. |
| `next_page_token` | The token to supply in the subsequent request to fetch the next set of episodes. |
| `pagination.has_more` | A boolean indicating whether additional episode pages exist. |

### Notes

- The album_id parameter requires the numeric identifier found in search suggest, toplist, or library responses.
- Each call yields up to 50 episodes; pass next_page_token back as page_token to fetch subsequent pages.
- Films and standalone titles have no episode list and yield an empty results array.

### Pricing

$0.002146 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/album-episodes.json`](../../../catalog/models/iqiyi/album-episodes.json) · Store page: https://www.sandbase.ai/model/iqiyi/album-episodes
