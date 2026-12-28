# NetEase Cloud Music Trending Searches API: pricing, parameters and code examples

`netease-music/trending-searches` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List current trending search queries on NetEase Cloud Music with their ranks and popularity heat scores. Accepts an optional limit parameter to restrict the count of returned results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/trending-searches", {});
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
	result, err := c.Run(ctx, "netease-music/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns real-time trending search keywords from NetEase Cloud Music alongside ranking positions and heat scores. It requires no mandatory inputs to retrieve the top trending list. You can supply an optional limit to constrain the number of returned items.

### Use cases

- Track shifts in music listener interests and viral song queries as they happen.
- Display current popular music searches inside an external discovery interface.
- Monitor sudden search volume spikes for specific artists or song titles.
- Feed trending keyword data into music catalog recommendation algorithms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/trending-searches" \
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
  "action": "trending_searches",
  "count": 20,
  "platform": "netease_music",
  "results": [
    {
      "collected_at": "2026-12-27T09:05:22+00:00",
      "heat_score": 225401,
      "icon_type": 4,
      "icon_url": "https://p1.music.126.net/IBKnY_RCYTUAALcqWhAT6g==/109951163967994693.png",
      "keyword": "年度报告",
      "platform": "netease_music",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of search items returned in the response. |
| `results[].rank` | Current position of the keyword on the trending search list. |
| `results[].keyword` | The trending search phrase or query. |
| `results[].heat_score` | Platform score representing the relative search volume and popularity. |
| `results[].collected_at` | Timestamp indicating when the trending search data was retrieved. |
| `results[].icon_type` | Numeric code indicating the style or status badge associated with the keyword. |
| `results[].icon_url` | Web address of the icon image shown next to the keyword, if available. |

### Notes

- The default response lists up to 20 trending search terms without requiring any parameters.
- The limit parameter accepts an integer greater than or equal to 1 to trim the response length.
- Setting a limit only caps the returned list and will not fetch more than the standard set.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/trending-searches.json`](../../../catalog/models/netease-music/trending-searches.json) · Store page: https://www.sandbase.ai/model/netease-music/trending-searches
