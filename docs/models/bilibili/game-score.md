# Bilibili Game Score Summary API: pricing, parameters and code examples

`bilibili/game-score` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fgame-score#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get review metrics, rating distributions, and aggregate scores for titles on Bilibili Game Center using a game ID or page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-score#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-score#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/game-score", "game_id": "111392"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/game-score', {'game_id': '111392'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/game-score", {
  "game_id": "111392"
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
	result, err := c.Run(ctx, "bilibili/game-score", sandbase.Params{
		"game_id": "111392",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/game-score` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `game_id` | string | yes | The numeric ID of a game in Bilibili's game center, or the link to its detail page, https://www.biligame.com/detail/?id=<game ID>. A value without a recognizable game ID returns 422; a game that does not exist or has…  |

## Details

Retrieve rating statistics and community feedback metrics for games listed on Bilibili. Provide either a numeric game ID or the direct game detail URL to fetch score data. The output includes total review counts, valid review counts, score scales, and a 1-to-5 star breakdown.

### Use cases

- Track aggregate user sentiment and average scores for games on Bilibili.
- Analyze rating distributions across 1-star to 5-star user reviews.
- Monitor total review volume and valid review counts over time.
- Display current game ratings and detail links in external gaming dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/game-score" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_id": "111392"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_id` | string | Yes | The numeric ID of a game in Bilibili's game center, or the link to its detail page, https://www.biligame.com/detail/?id=<game ID>. A value without a recognizable game ID returns 422; a game that does not exist or has no review section returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "game_score",
  "platform": "bilibili",
  "results": {
    "game_id": "111392",
    "game_name": "蓝色星原：旅谣",
    "id": "111392",
    "platform": "bilibili",
    "rating": 8.6,
    "rating_scale": 10,
    "rating_star_counts": {
      "1": 3322,
      "2": 1784,
      "3": 1592,
      "4": 1931,
      "5": 25476
    },
    "review_count": 38162,
    "url": "https://www.biligame.com/detail/?id=111392",
    "valid_review_count": 37158
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.game_id` | Numeric identifier of the game in Bilibili Game Center. |
| `results.game_name` | Title of the game. |
| `results.rating` | Overall user rating score. |
| `results.rating_scale` | Maximum scale value for the rating score. |
| `results.rating_star_counts.1` | Number of one-star ratings submitted for the game. |
| `results.rating_star_counts.5` | Number of five-star ratings submitted for the game. |
| `results.review_count` | Total count of submitted reviews. |
| `results.valid_review_count` | Count of valid reviews included in the score calculation. |
| `results.url` | Web address of the game's detail page. |

### Notes

- Accepts either a raw numeric game ID or a full Bilibili game detail page URL.
- Values without a recognizable game ID result in a 422 error.
- Titles that do not exist or lack an active review section return an empty result object.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/game-score.json`](../../../catalog/models/bilibili/game-score.json) · Store page: https://www.sandbase.ai/model/bilibili/game-score
