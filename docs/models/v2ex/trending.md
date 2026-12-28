# V2EX Trending Topics API: pricing, parameters and code examples

`v2ex/trending` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Ftrending#inspect)

**Price:** $0.010791 per run in this example (actual price may vary) · **Modes:** sync

List current hot discussions on V2EX including titles, post text, node categories, author profiles, and comment counts. Accepts an optional limit parameter to constrain the total results returned.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("v2ex/trending", {});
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
	result, err := c.Run(ctx, "v2ex/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/v2ex/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns today's trending topics on V2EX in the platform's default ranked order. Each entry supplies complete body text, author details, category classifications, and engagement metrics. Requests require no mandatory parameters, though a result cap can be supplied.

### Use cases

- Tracking popular developer discussions and software topics on V2EX.
- Monitoring community sentiment and activity regarding emerging technology tools.
- Aggregating daily tech forum headlines into an internal news feed.
- Analyzing interaction rates and comment volumes across different platform nodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/trending" \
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
  "action": "trending",
  "count": 7,
  "platform": "v2ex",
  "results": [
    {
      "author_avatar_url": "https://cdn.v2ex.com/gravatar/6cfd2a37f6a87929944a1bfefc6c97f5?s=73&d=retro",
      "author_id": "294493",
      "author_username": "lscho",
      "category": "推广",
      "category_id": "promotions",
      "collected_at": "2026-12-27T08:46:47+00:00",
      "comment_count": 62,
      "edited_at": "2026-12-26T14:18:10+00:00",
      "id": "1267861",
      "platform": "v2ex",
      "posted_at": "2026-12-26T14:18:10+00:00",
      "rank": 1,
      "text": "https://www.damaomao.cc\r\n\r\n注册后留 ID 送 50 张生图额度\r\n\r\n同时也有原生 4k 通道和 gemini-nano-banana-3 可选",
      "title": "0.006 一张的 gpt-image 生图大家需要吗",
      "url": "https://www.v2ex.com/t/1267861"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of topic items returned in the response array. |
| `results[].id` | Unique numeric identifier for the topic. |
| `results[].rank` | Current trending position of the topic on the site. |
| `results[].title` | Headline title of the discussion topic. |
| `results[].url` | Full web address to the discussion topic page. |
| `results[].text` | Full plain text body of the primary post. |
| `results[].category` | Display name of the node or section where the topic belongs. |
| `results[].author_username` | Username of the member who started the topic. |
| `results[].comment_count` | Total number of replies made on the topic. |
| `results[].posted_at` | ISO 8601 timestamp recording when the topic was originally posted. |

### Notes

- The endpoint delivers results in the platform's standard hot ranking order without support for pagination.
- Each call provides approximately 10 trending items by default.
- Setting the optional limit parameter trims the output list to at most that number and does not retrieve additional records.

### Pricing

$0.010791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/trending.json`](../../../catalog/models/v2ex/trending.json) · Store page: https://www.sandbase.ai/model/v2ex/trending
