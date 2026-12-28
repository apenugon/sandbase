# YouTube Top Games API: pricing, parameters and code examples

`youtube/top-games` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Ftop-games#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the most popular video games currently streamed on YouTube along with live viewer metrics. Accepts an optional limit parameter to cap the number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Ftop-games#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Ftop-games#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/top-games"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/top-games', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/top-games", {});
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
	result, err := c.Run(ctx, "youtube/top-games", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/top-games` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns current gaming rankings on YouTube, sorted by active live viewers. It details game titles, box art, official topic channel URLs, and live broadcast links. An optional limit parameter allows trimming the total list of returned games.

### Use cases

- Monitor live viewership trends across leading video games on YouTube.
- Display current game rankings and official box art on gaming dashboards.
- Identify top-performing titles for live stream sponsorship planning.
- Compare real-time audience sizes across competing game franchises.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/top-games" \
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
  "action": "top_games",
  "count": 50,
  "platform": "youtube",
  "results": [
    {
      "box_art_url": "https://yt3.googleusercontent.com/sBTORItoWK4p9FyJoa-FmcabtiOMyNha9G-gPdGHSq2yFdMRaPmDv_S4lOwUZDiE_yKLA9oB0w",
      "channel_id": "UCOquqcRMJmURiGfEnaitptg",
      "is_official_box_art": true,
      "live_url": "https://www.youtube.com/channel/UCOquqcRMJmURiGfEnaitptg/live",
      "platform": "youtube",
      "rank": 1,
      "title": "Grand Theft Auto V",
      "url": "https://www.youtube.com/channel/UCOquqcRMJmURiGfEnaitptg",
      "watching_count": 234000,
      "watching_count_estimated": true
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of games returned in the response. |
| `results[].rank` | Numerical rank of the game based on current live viewership. |
| `results[].title` | Name of the video game. |
| `results[].watching_count` | Number of concurrent viewers watching live streams for the game. |
| `results[].watching_count_estimated` | Whether the reported viewer count is an estimated figure. |
| `results[].channel_id` | Unique identifier of the YouTube topic channel for the game. |
| `results[].url` | URL to the YouTube topic channel for the game. |
| `results[].live_url` | Direct URL to live streams categorized under the game. |
| `results[].box_art_url` | Image link for the game's box art cover. |
| `results[].is_official_box_art` | Whether the cover image is verified as official box art. |

### Notes

- The limit parameter must be an integer greater than or equal to 1.
- Omitting the limit parameter returns all available ranked games.
- Setting limit only trims the returned list and does not fetch additional records beyond the default query.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/top-games.json`](../../../catalog/models/youtube/top-games.json) · Store page: https://www.sandbase.ai/model/youtube/top-games
