# NetEase Cloud Music Playlist Tags API: pricing, parameters and code examples

`netease-music/playlist-tags` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fplaylist-tags#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List standard playlist category tags from NetEase Cloud Music, including popularity status and sorting ranks, with an optional limit to restrict result counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fplaylist-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fplaylist-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/playlist-tags"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/playlist-tags', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/playlist-tags", {});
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
	result, err := c.Run(ctx, "netease-music/playlist-tags", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/playlist-tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the complete list of category tags available for filtering featured playlists on NetEase Cloud Music. It provides the tag identifiers, display names, category associations, and popularity indicators. No parameters are mandatory, though callers can specify a limit to restrict the number of results.

### Use cases

- Populate category navigation menus and genre filters in music applications.
- Identify which playlist categories are flagged as hot or trending.
- Retrieve valid tag identifiers and names for downstream playlist queries.
- Maintain an up-to-date directory of supported music genres and themes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/playlist-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist_tags",
  "count": 33,
  "platform": "netease_music",
  "results": [
    {
      "category_id": "0",
      "collected_at": "2026-12-27T09:05:18+00:00",
      "id": "5001",
      "is_hot": false,
      "name": "华语",
      "platform": "netease_music",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of playlist tags included in the response. |
| `results[].id` | Unique numeric identifier for the playlist tag. |
| `results[].name` | Display name of the tag. |
| `results[].category_id` | Identifier of the parent category group for the tag. |
| `results[].is_hot` | Boolean indicator showing whether the tag is designated as popular. |
| `results[].rank` | Display sort position of the tag within the platform listing. |
| `results[].collected_at` | Timestamp indicating when the tag information was retrieved. |

### Notes

- Omitting all parameters returns the full catalog of approximately 33 tags.
- The limit parameter accepts an integer of 1 or greater to restrict the number of returned items.
- Tag names are provided in the native language format used by the platform.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/playlist-tags.json`](../../../catalog/models/netease-music/playlist-tags.json) · Store page: https://www.sandbase.ai/model/netease-music/playlist-tags
