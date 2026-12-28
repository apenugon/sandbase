# Douyin Account Collections API: pricing, parameters and code examples

`douyin/user-mixes` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fuser-mixes#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List video collections and mix series curated by a Douyin user using their account secUid or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fuser-mixes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fuser-mixes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/user-mixes", "user_id": "https://www.douyin.com/user/MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/user-mixes', {'user_id': 'https://www.douyin.com/user/MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/user-mixes", {
  "user_id": "https://www.douyin.com/user/MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS"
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
	result, err := c.Run(ctx, "douyin/user-mixes", sandbase.Params{
		"user_id": "https://www.douyin.com/user/MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/user-mixes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | The account whose collections you want: its secUid (starting MS4w) or a profile link https://www.douyin.com/user/<secUid>. Nicknames, Douyin IDs and short links are not accepted.  |
| `page_token` | string |  | Page token for user_mixes. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping user_id unchanged. Tokens last 24 hours; the last page has no…  |

## Details

This endpoint returns video compilations and series playlists associated with a specified Douyin creator. It requires a profile URL or secUid and supports cursor-based pagination. Each result provides collection details including title, episode counts, view metrics, and cover images.

### Use cases

- Catalog all multi-part video series featured on a creator profile.
- Track total play counts and episode numbers across account playlists.
- Extract direct collection URLs and thumbnail images for content analysis.
- Audit how creators organize thematic video compilations over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/user-mixes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "https://www.douyin.com/user/MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | The account whose collections you want: its secUid (starting MS4w) or a profile link https://www.douyin.com/user/<secUid>. Nicknames, Douyin IDs and short links are not accepted. |
| `page_token` | string | No | Page token for user_mixes. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping user_id unchanged. Tokens last 24 hours; the last page has no next_page_token. A page holds up to 20 collections. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_mixes",
  "count": 5,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "douyin",
  "results": [
    {
      "author_id": "MS4wLjABAAAAk1tZ-L085zZf2yW_H5dnVFZWyk8Rt8v4RAvf9KhTyPoVdMDxTs7Q_rvgTJGWXezS",
      "author_name": "木木英语",
      "cover_image_url": "https://p3-sign.douyinpic.com/obj/tos-cn-i-dy/96fb8664b0944d8cadc1c86e19227e0c?lk3s=f3356eed&x-expires=1798401600&x-signature=vn%2FdftU2P5E4Dtuyp%2BADRerr7Js...",
      "created_at": "2026-06-17T08:00:09+00:00",
      "episode_count": 2,
      "mix_id": "7652271117670811711",
      "name": "英语单词",
      "platform": "douyin",
      "play_count": 7803,
      "updated_at": "2026-06-24T14:46:21+00:00",
      "url": "https://www.douyin.com/collection/7652271117670811711"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].mix_id` | The unique identifier for the video collection. |
| `results[].name` | The title of the collection. |
| `results[].author_id` | The secUid of the account owner. |
| `results[].author_name` | The display name of the account owner. |
| `results[].cover_image_url` | Direct URL to the collection's cover image. |
| `results[].episode_count` | The total number of videos contained in the collection. |
| `results[].play_count` | The total number of views logged for the collection. |
| `results[].url` | Direct web link to the collection on Douyin. |
| `pagination.has_more` | Indicates whether additional pages of collections are available. |

### Notes

- Accepts only a secUid starting with 'MS4w' or a full profile link; nicknames, Douyin IDs, and short links are not supported.
- A single page returns up to 20 collections.
- To retrieve subsequent pages, supply the next_page_token from the previous response while keeping user_id unchanged.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/user-mixes.json`](../../../catalog/models/douyin/user-mixes.json) · Store page: https://www.sandbase.ai/model/douyin/user-mixes
