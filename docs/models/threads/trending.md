# Threads Trending Topics API: pricing, parameters and code examples

`threads/trending` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ftrending#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List active trending topics, keywords, and discussion summaries on Threads without requiring input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/trending", {});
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
	result, err := c.Run(ctx, "threads/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/trending` with the body above minus `model`.

## Details

This endpoint returns the current trending topics on Threads. It provides rankings, post counts, descriptive titles, summaries, and search URLs for each trending subject. No input parameters are needed to fetch the trending list.

### Use cases

- Monitor breaking news and emerging viral stories on Threads in real time.
- Identify popular keywords and cultural moments to guide content strategy.
- Track public attention and discourse surrounding notable people or brand names.
- Display current social discussions inside news aggregators or discovery feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 15,
  "platform": "threads",
  "results": [
    {
      "id": "4546388189006108",
      "keyword": "Dropkick Murphys",
      "platform": "threads",
      "post_count": 127,
      "post_count_label": "127 posts",
      "rank": 1,
      "summary": "During a concert, the band displayed footage of Donald Trump and Jeffrey Epstein",
      "title": "Dropkick Murphys plays Trump video",
      "trend_type": "decoupled",
      "url": "https://www.threads.com/search?q=Dropkick%20Murphys&serp_type=timely_topics&trend_fbid=4546388189006108"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of trending items returned in the response. |
| `results[].rank` | Position of the topic on the trending leaderboard. |
| `results[].keyword` | Primary search term or topic name associated with the trend. |
| `results[].title` | Brief headline summarizing the trending discussion. |
| `results[].summary` | Short explanation providing context on why the topic is trending. |
| `results[].post_count` | Estimated total number of posts discussing the topic. |
| `results[].post_count_label` | Human-readable text representation of the post volume. |
| `results[].url` | Direct link to the search results page on Threads for the topic. |

### Notes

- No request parameters are required to call this endpoint.
- Results are ordered sequentially by rank starting at 1.
- The response contains a fixed snapshot of currently trending items.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/trending.json`](../../../catalog/models/threads/trending.json) · Store page: https://www.sandbase.ai/model/threads/trending
