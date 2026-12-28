# Weibo AI Search Index API: pricing, parameters and code examples

`weibo/ai-search-index` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fai-search-index#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up the Weibo AI search index for a public figure using their Chinese name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fai-search-index#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fai-search-index#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/ai-search-index", "keyword": "肖战"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/ai-search-index', {'keyword': '肖战'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/ai-search-index", {
  "keyword": "肖战"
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
	result, err := c.Run(ctx, "weibo/ai-search-index", sandbase.Params{
		"keyword": "肖战",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/ai-search-index` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | The person's full name in Chinese. Only public figures such as film stars, singers and athletes have an index; anyone else returns an empty result.  |

## Details

This endpoint returns search index metrics for a public figure on Weibo, including the latest hourly score and weekly average. It requires the person's full Chinese name as the search keyword. Responses include 24-hour hourly history, 30-day daily history, and profile metadata.

### Use cases

- Track hourly shifts in celebrity search volume during live entertainment events.
- Compare 30-day public interest trends between multiple athletes.
- Monitor weekly average visibility scores to evaluate commercial brand endorsements.
- Inspect historical search volume spikes following major news announcements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/ai-search-index" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "肖战"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The person's full name in Chinese. Only public figures such as film stars, singers and athletes have an index; anyone else returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ai_search_index",
  "platform": "weibo",
  "results": {
    "avatar_url": "https://tvax2.sinaimg.cn/crop.261.201.600.600.1024/6ade4348ly8ge5avdm8jbj20u00u075k.jpg?KID=imgbed,tva&Expires=1798394409&ssig=Sk2OU%2FRRdX",
    "display_name": "肖战",
    "history_24h": [
      {
        "ts": "2026-12-26T16:00:00+00:00",
        "value": 35517825
      }
    ],
    "history_30d": [
      {
        "ts": "2026-11-26T16:00:00+00:00",
        "value": 35849410
      }
    ],
    "index_value": 36994143,
    "keyword": "肖战",
    "platform": "weibo",
    "url": "https://s.weibo.com/weibo?q=%E8%82%96%E6%88%98",
    "user_id": "1792951112",
    "week_avg_index": 15800000,
    "week_avg_index_label": "1580万"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.display_name` | The public figure's name shown on Weibo. |
| `results.user_id` | The Weibo account identifier of the public figure. |
| `results.index_value` | The search index value recorded for the most recent hour. |
| `results.week_avg_index` | The average search index value across the preceding week. |
| `results.history_24h[].ts` | The timestamp for the hourly data point in ISO 8601 format. |
| `results.history_24h[].value` | The search index value for the specified hour. |
| `results.history_30d[].ts` | The timestamp for the daily data point in ISO 8601 format. |
| `results.history_30d[].value` | The search index value for the specified day. |
| `results.avatar_url` | The URL of the user's profile picture. |

### Notes

- Data is available only for recognized public figures such as film stars, singers, and athletes; other inputs return empty results.
- The keyword input must be provided as the person's full name in Chinese characters.
- Timestamps in the hourly and daily history arrays use ISO 8601 format.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/ai-search-index.json`](../../../catalog/models/weibo/ai-search-index.json) · Store page: https://www.sandbase.ai/model/weibo/ai-search-index
