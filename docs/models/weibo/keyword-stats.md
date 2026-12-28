# Weibo Keyword Volume and Metrics API: pricing, parameters and code examples

`weibo/keyword-stats` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fkeyword-stats#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get mention volume, interaction counts, view totals, and video plays for a specific keyword on Weibo across 24-hour and 30-day windows.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fkeyword-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fkeyword-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/keyword-stats", "keyword": "瑞幸咖啡"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/keyword-stats', {'keyword': '瑞幸咖啡'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/keyword-stats", {
  "keyword": "瑞幸咖啡"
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
	result, err := c.Run(ctx, "weibo/keyword-stats", sandbase.Params{
		"keyword": "瑞幸咖啡",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/keyword-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | One word: a brand, product, person or industry term. For a #topic# use topic_info. A word Weibo keeps no numbers for returns an empty result.  |

## Details

This endpoint retrieves engagement data and trending activity for tracked keywords such as brands, public figures, products, and industry terms. It returns 24-hour and 30-day counts for reads, discussions, interactions, original posts, and video views. The only required input is a single keyword string.

### Use cases

- Track daily discussion volume for competitor brands during major events.
- Measure total read counts and interaction levels for product launches over 30 days.
- Monitor video view counts associated with featured celebrities and influencers.
- Assess social media interest for general industry terms over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/keyword-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "瑞幸咖啡"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | One word: a brand, product, person or industry term. For a #topic# use topic_info. A word Weibo keeps no numbers for returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_stats",
  "platform": "weibo",
  "results": {
    "current_ranks": [],
    "discuss_24h_count": 17721,
    "discuss_30d_count": 812000,
    "discuss_30d_count_label": "81.2万",
    "heat_scores": [],
    "hot_search_records": [],
    "interaction_24h_count": 55000,
    "interaction_24h_count_label": "5.5万",
    "interaction_30d_count": 1949000,
    "interaction_30d_count_label": "194.9万",
    "keyword": "瑞幸咖啡",
    "media_count": 77,
    "original_post_24h_count": 2083,
    "original_post_30d_count": 67000,
    "original_post_30d_count_label": "6.7万",
    "platform": "weibo",
    "read_24h_count": 75413909,
    "read_30d_count": 620000000,
    "read_30d_count_label": "6.2亿",
    "url": "https://s.weibo.com/weibo?q=%E7%91%9E%E5%B9%B8%E5%92%96%E5%95%A1",
    "video_view_24h_count": 507576,
    "video_view_30d_count": 13403222
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.keyword` | The queried keyword, brand, or product term. |
| `results.read_24h_count` | Total post views recorded for the keyword in the last 24 hours. |
| `results.read_30d_count` | Total post views recorded for the keyword over the last 30 days. |
| `results.read_30d_count_label` | Formatted display string for the 30-day read count. |
| `results.discuss_24h_count` | Number of discussions mentioning the keyword in the last 24 hours. |
| `results.interaction_30d_count` | Sum of likes, reposts, and comments on posts mentioning the keyword over the last 30 days. |
| `results.original_post_24h_count` | Count of non-repost posts mentioning the keyword in the last 24 hours. |
| `results.video_view_30d_count` | Total video plays on posts mentioning the keyword over the last 30 days. |

### Notes

- Weibo only indexes metrics for recognized brands, people, products, and common industry terms; unrecognized terms return empty results.
- Topic tags enclosed in hashtags must query the dedicated topic endpoint instead of this keyword endpoint.
- Large count fields are rounded by Weibo, while keys ending with _label contain the original display text.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/keyword-stats.json`](../../../catalog/models/weibo/keyword-stats.json) · Store page: https://www.sandbase.ai/model/weibo/keyword-stats
