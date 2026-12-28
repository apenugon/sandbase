# YouTube Game Live Streams API: pricing, parameters and code examples

`youtube/game-lives` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fgame-lives#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List active live broadcasts for a specific video game on YouTube using its channel identifier. Filter streams by country and restrict the total number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fgame-lives#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fgame-lives#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/game-lives", "channel_id": "UCVv06WgQHmobWrtnna5nkhw"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/game-lives', {'channel_id': 'UCVv06WgQHmobWrtnna5nkhw'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/game-lives", {
  "channel_id": "UCVv06WgQHmobWrtnna5nkhw"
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
	result, err := c.Run(ctx, "youtube/game-lives", sandbase.Params{
		"channel_id": "UCVv06WgQHmobWrtnna5nkhw",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/game-lives` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Country to list streams for, as a two-letter code such as US or JP; US when left out. It changes which streams come back and their order. A country YouTube does not serve returns 422.  |
| `channel_id` | string | yes | The game's YouTube channel: the channel_id of a top_games row (it starts with UC), or that row's url. A value that is not recognized returns 422; a channel that is not a game returns an empty result.  |

## Details

This endpoint retrieves ongoing live streams associated with a game channel on YouTube. It requires the game channel identifier, with optional settings for target country and result count caps. Each record includes video details, channel information, and current viewer counts.

### Use cases

- Track concurrent viewer counts across active streams for a specific video game.
- Discover popular streamers currently broadcasting a title in specific countries.
- Display real-time gaming streams inside esports and gaming dashboards.
- Analyze viewership distribution between verified and non-verified channels for a game.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/game-lives" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id": "UCVv06WgQHmobWrtnna5nkhw"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channel_id` | string | Yes | The game's YouTube channel: the channel_id of a top_games row (it starts with UC), or that row's url. A value that is not recognized returns 422; a channel that is not a game returns an empty result. |
| `country` | string | No | Country to list streams for, as a two-letter code such as US or JP; US when left out. It changes which streams come back and their order. A country YouTube does not serve returns 422. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "game_lives",
  "count": 50,
  "platform": "youtube",
  "results": [
    {
      "author_id": "UCwQiBAHceDr0w1hcFFEA9qQ",
      "author_is_verified": true,
      "author_name": "MURDASHOW",
      "author_url": "https://www.youtube.com/@MURDASHOW",
      "author_username": "MURDASHOW",
      "id": "iXWB1K8pmnI",
      "is_live": true,
      "platform": "youtube",
      "thumbnail_url": "https://i.ytimg.com/vi/iXWB1K8pmnI/hqdefault.jpg?v=6b309370&sqp=-oaymwEcCNACELwBSFXyq4qpAw4IARUAAIhCGAFwAcABBg==&rs=AOn4CLCeyt5fkFaV18INvhW-Fgps0Zi5Hg",
      "title": "Wrapping up Chapter 3😈 GTA 6  Live",
      "type": "video",
      "url": "https://www.youtube.com/watch?v=iXWB1K8pmnI",
      "watching_count": 693
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of live streams returned in the response. |
| `results[].id` | Unique identifier for the live stream video. |
| `results[].title` | Title of the active live stream. |
| `results[].url` | Full web address to watch the live stream on YouTube. |
| `results[].watching_count` | Current number of viewers watching the stream. |
| `results[].author_name` | Display name of the channel broadcasting the stream. |
| `results[].author_id` | Unique channel identifier of the streamer. |
| `results[].author_is_verified` | Indicates whether the streamer channel has verified status. |

### Notes

- The channel_id parameter expects a game channel ID starting with UC or its URL; unrecognized values trigger a 422 error, while non-game channels return empty results.
- The country parameter accepts a two-letter country code (defaulting to US), altering which streams are returned and their sorting order.
- The limit parameter accepts an integer of 1 or greater to restrict the maximum number of items returned.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/game-lives.json`](../../../catalog/models/youtube/game-lives.json) · Store page: https://www.sandbase.ai/model/youtube/game-lives
