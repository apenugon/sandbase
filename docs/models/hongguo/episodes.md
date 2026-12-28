# Hongguo Short Drama Series Episodes API: pricing, parameters and code examples

`hongguo/episodes` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fepisodes#inspect)

**Price:** $0.003583 per run in this example (actual price may vary) · **Modes:** sync

Retrieve episode counts, completion status, and initial episode identifiers for a Hongguo short drama series using its ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisodes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisodes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/episodes", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/episodes', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/episodes", {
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
	result, err := c.Run(ctx, "hongguo/episodes", sandbase.Params{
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

Same call via the path form: `POST /v1/api/hongguo/episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |

## Details

This endpoint retrieves series-level episode counts and video identifiers for the opening episodes of a Hongguo short drama. It outputs the total and released episode counts, completion status, first episode duration, and details for up to the first five episodes. Requests accept a series ID, a web URL, or an in-app share link.

### Use cases

- Track whether a drama series is completed or still airing.
- Retrieve video item identifiers for the opening episodes of a drama.
- Inspect the total episode count and first episode runtime for catalog profiling.
- Resolve and verify series metadata from mobile app share links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "episodes",
  "platform": "hongguo",
  "results": {
    "collected_at": "2026-12-27T08:40:08+00:00",
    "episode_count": 1000,
    "episodes": [
      {
        "index": 1,
        "item_id": "v1_RkFJ7cllMOwtidYodqvp-3gAmY8"
      }
    ],
    "first_episode_duration_sec": 144.6,
    "is_finished": true,
    "missing": [
      "第 6 集起的视频 ID"
    ],
    "partial": true,
    "platform": "hongguo",
    "series_id": "7703596559572667454",
    "title": "灵葫仙缘：凡夫问道",
    "updated_episode_count": 1000
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.series_id` | Unique numeric identifier of the drama series. |
| `results.title` | Title of the short drama series. |
| `results.episode_count` | Total planned number of episodes for the series. |
| `results.updated_episode_count` | Number of episodes currently released. |
| `results.is_finished` | Boolean indicating whether the series has finished airing. |
| `results.first_episode_duration_sec` | Duration of the first episode measured in seconds. |
| `results.episodes[].index` | Episode number within the series. |
| `results.episodes[].item_id` | Identifier for the specific episode's video content. |
| `results.partial` | Boolean flag indicating that only an initial subset of episodes is present. |
| `results.missing[]` | Descriptions of attributes and episodes that are unavailable on the platform website. |

### Notes

- The url parameter accepts a numeric series ID, a web player or detail link, or an app share URL.
- Only up to the first five episodes are returned, and the partial flag is always true.
- Video identifiers past episode five, individual titles, and durations for subsequent episodes are not available.

### Pricing

$0.003583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/episodes.json`](../../../catalog/models/hongguo/episodes.json) · Store page: https://www.sandbase.ai/model/hongguo/episodes
