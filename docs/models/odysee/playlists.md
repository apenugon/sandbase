# Odysee Playlists API: pricing, parameters and code examples

`odysee/playlists` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fplaylists#inspect)

**Price:** $0.011749 per run in this example (actual price may vary) · **Modes:** sync

List video playlists on Odysee filtered by channel username or topic tag, with support for trending, newest, and support-based sort orders.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.011749 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.011749)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fplaylists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fplaylists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/playlists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/playlists', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/playlists", {});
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
	result, err := c.Run(ctx, "odysee/playlists", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Keep playlists with this tag, such as music or linux.  |
| `sort` | string |  | trending (default), newest or most_supported.  |
| `username` | string |  | Keep one channel's playlists: a channel name, an odysee.com/@channel link or a 40-character channel ID.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint retrieves public video playlists from Odysee, returning 20 items per page. Callers can filter results by creator channel or topic tag, and organize items by trending status, recency, or support levels. Each entry includes playlist metadata along with the ordered list of video identifiers inside it.

### Use cases

- Index curated video collections matching specific topic tags like music or technology.
- Retrieve the full list of video identifiers belonging to a creator's sequential series.
- Monitor top trending playlists across the platform to identify popular video groupings.
- Catalog all playlists curated by a specific Odysee channel.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | trending (default), newest or most_supported. |
| `tag` | string | No | Keep playlists with this tag, such as music or linux. |
| `username` | string | No | Keep one channel's playlists: a channel name, an odysee.com/@channel link or a 40-character channel ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlists",
  "count": 20,
  "next_page_token": "pt1.GWLb37ny_g2vXc-chPs3RmOL4SOlLs5qbb7OMiwdGy4SrLUJhtmaNkMWKl09UFqst5w6z32IKYjjpPZ4Wr86n_VvSzUGnNSI1BYsyBkiGHyNycFUruBiomA6wacm9UnxsmTD55S0bSdd_pm3kHB-J8Uo9...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "2517b2c8da76b8315006c3ed1bbe234fb517e919",
      "channel_name": "@baiyeshuoshier",
      "id": "5ca315cb1ff4fea533680d7703e227f2335ff20b",
      "platform": "odysee",
      "published_at": "2026-12-27T06:57:32+00:00",
      "rank": 1,
      "support_amount": 0,
      "title": "录播视频",
      "url": "https://odysee.com/@baiyeshuoshier:2/videos:5ca",
      "video_count": 3,
      "video_ids": [
        "e2bac2623d2d167a1b7a5a4c24d35aa8814c92d9"
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Pagination token required to fetch the subsequent page of results. |
| `results[].id` | Unique claim identifier for the playlist. |
| `results[].title` | Headline title assigned to the playlist. |
| `results[].channel_name` | Handle of the channel that curated the playlist. |
| `results[].channel_id` | Forty-character unique identifier of the playlist owner's channel. |
| `results[].video_count` | Total count of video entries contained in the playlist. |
| `results[].video_ids[]` | List of unique video claim identifiers included in the playlist. |
| `results[].support_amount` | Total tip or stake support amount allocated to the playlist claim. |
| `results[].url` | Canonical web address for viewing the playlist on Odysee. |

### Notes

- Pass the next_page_token value into page_token on subsequent calls to step through pages; the final page omits next_page_token.
- Results display 20 items per page, defaulting to trending order when the sort parameter is omitted.
- The username filter accepts a channel name, a 40-character channel ID, or a complete odysee.com/@channel URL.
- Optional attributes like description and thumbnail_url only appear in result objects when set by the channel owner.

### Pricing

$0.011749 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/playlists.json`](../../../catalog/models/odysee/playlists.json) · Store page: https://www.sandbase.ai/model/odysee/playlists
