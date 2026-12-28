# Twitch Top Games API: pricing, parameters and code examples

`twitch/top-games` · data API · Twitch · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/twitch.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitch%2Ftop-games#inspect)

**Price:** $0.002084–$0.04168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List the top games and stream categories currently active on Twitch ranked by live viewership. Accepts an optional result limit and a page token for pagination.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=200 | 0.04168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitch%2Ftop-games#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitch%2Ftop-games#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitch/top-games"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitch/top-games', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitch/top-games", {});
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
	result, err := c.Run(ctx, "twitch/top-games", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitch/top-games` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. default `10`; range 1–200 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns the most-watched games and categories on Twitch along with real-time audience metrics. Each record includes the category name, box art image, direct Twitch URL, current viewer count, and active broadcaster count. Queries can specify the number of rows to retrieve and paginate using a token.

### Use cases

- Track live viewership trends across major Twitch gaming categories.
- Identify which titles currently have the highest number of active broadcasters.
- Display real-time stream category rankings in an external analytics dashboard.
- Compare audience share between gaming categories and non-gaming categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitch/top-games" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_games",
  "count": 10,
  "next_page_token": "pt1.-M6ldFMmQfYVQf3W46W8-zv4JWOSkr3Ih9L4E2LpyHo0VrIWfvpRQ47NWsjPbjwL0wHJz3S2fZfsgF77nQrvHROMqIe0bSlOIwTVZf79T7vEs-ztcmcxjujWUg0ndvBXVQNV-nSKioJ25Dgc-42nXMwDX...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "twitch",
  "results": [
    {
      "box_art_url": "https://static-cdn.jtvnw.net/ttv-boxart/509658-272x380.jpg",
      "broadcaster_count": 4704,
      "id": "509658",
      "name": "Just Chatting",
      "platform": "twitch",
      "url": "https://www.twitch.tv/directory/game/Just%20Chatting",
      "viewer_count": 255726
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of game categories returned in the current response. |
| `next_page_token` | Token to supply in subsequent requests to fetch the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].id` | Unique Twitch identifier for the game or category. |
| `results[].name` | Title of the game or stream category. |
| `results[].box_art_url` | Image URL for the category cover art. |
| `results[].viewer_count` | Total number of concurrent viewers watching the category. |
| `results[].broadcaster_count` | Total number of live channels currently streaming in the category. |
| `results[].url` | Web URL pointing to the category directory page on Twitch. |

### Notes

- The limit parameter accepts an integer between 1 and 200, defaulting to 10.
- To retrieve the next set of results, pass next_page_token into the page_token parameter.
- A page token remains valid for 24 hours, and the final page contains no next_page_token.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitch/top-games.json`](../../../catalog/models/twitch/top-games.json) · Store page: https://www.sandbase.ai/model/twitch/top-games
