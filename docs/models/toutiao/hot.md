# Toutiao Hot List API: pricing, parameters and code examples

`toutiao/hot` · data API · Toutiao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/toutiao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=toutiao%2Fhot#inspect)

**Price:** $0.009959 per run in this example (actual price may vary) · **Modes:** sync

List current trending topics and articles from Toutiao, including ranks, hot values, and category labels. Accepts an optional limit parameter to truncate the returned list.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009959 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009959)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fhot#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fhot#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "toutiao/hot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('toutiao/hot', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("toutiao/hot", {});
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
	result, err := c.Run(ctx, "toutiao/hot", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/toutiao/hot` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves the active Toutiao hot list containing top trending stories and pinned items. It delivers entry ranks, engagement heat values, topic labels, and destination links. Requests require no mandatory parameters, but an optional limit can restrict the output size.

### Use cases

- Track breaking news and trending public discussions in mainland China.
- Monitor popularity scores and ranking shifts across categories like finance and military.
- Detect trending topics flagged with special platform labels like rumor rebuttals.
- Aggregate headline links and preview thumbnails for media intelligence dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/toutiao/hot" \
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
  "action": "hot",
  "count": 51,
  "platform": "toutiao",
  "results": [
    {
      "collected_at": "2026-12-27T14:57:33+00:00",
      "id": "7723927138860073515",
      "is_pinned": true,
      "platform": "toutiao",
      "title": "与中国同行，就是与未来同行",
      "url": "https://www.toutiao.com/article/7723927138860073515/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of items returned in the response. |
| `results[].id` | Unique identifier for the trending story or article. |
| `results[].is_pinned` | Indicates whether the entry is pinned to the top of the trending list. |
| `results[].rank` | Numerical position on the trending list, omitted for pinned items. |
| `results[].title` | Headline text of the trending topic. |
| `results[].url` | Web address for the trending article or topic page. |
| `results[].hot_value` | Numerical score measuring the volume and velocity of user engagement. |
| `results[].label` | Platform tag describing the entry status, such as hot, new, or refuteRumors. |
| `results[].category_names[]` | Editorial or topic category assigned to the article. |
| `results[].thumbnail_url` | Image URL for the article preview thumbnail. |

### Notes

- Pinned entries appear at the beginning of the list with is_pinned set to true and lack rank and hot_value fields.
- This endpoint does not support pagination and returns the complete current list in a single call.
- The optional limit parameter restricts the response length to the specified number of items.

### Pricing

$0.009959 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/toutiao/hot.json`](../../../catalog/models/toutiao/hot.json) · Store page: https://www.sandbase.ai/model/toutiao/hot
