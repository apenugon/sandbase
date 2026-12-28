# Naver Most-Read News Rankings API: pricing, parameters and code examples

`naver/news-rankings` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fnews-rankings#inspect)

**Price:** $0.027 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked articles across Korean news outlets for the current day, with optional filtering by media organization.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.027 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-rankings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-rankings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/news-rankings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/news-rankings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/news-rankings", {});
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
	result, err := c.Run(ctx, "naver/news-rankings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/news-rankings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `media_name` | string |  | Keep one outlet, by its Korean or English name, such as KBS. Left out, the first 50 rows across outlets are returned.  |

## Details

Retrieve daily most-read news rankings from Naver News across various Korean media outlets. Users can inspect the general top 50 stories or filter results for a specific news organization using Korean or English names. The endpoint accepts optional parameters for narrowing results by outlet and setting an upper limit on returned items.

### Use cases

- Track daily trending news topics across major Korean media outlets.
- Monitor top headlines from specific news organizations such as KBS or Dong-A Ilbo.
- Display current popular Korean news headlines on a content dashboard.
- Collect article ranking positions to analyze reader interest patterns over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/news-rankings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_name` | string | No | Keep one outlet, by its Korean or English name, such as KBS. Left out, the first 50 rows across outlets are returned. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "news_rankings",
  "count": 50,
  "platform": "naver",
  "results": [
    {
      "aid": "0003772666",
      "id": "020_0003772666",
      "media_name": "동아일보",
      "oid": "020",
      "platform": "naver",
      "rank": 1,
      "thumbnail_url": "https://mimgnews.pstatic.net/image/origin/020/2026/12/27/3772666.jpg?type=nf70_70",
      "title": "400만원대 스키 탄 김주애…장비값만 北 1인당 연소득의 2배",
      "url": "https://n.news.naver.com/article/020/0003772666?ntype=RANKING"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of article entries returned in the response. |
| `results[].id` | Unique article identifier combining the outlet identifier and article identifier. |
| `results[].media_name` | Name of the news organization or media outlet. |
| `results[].rank` | Current popularity ranking position of the news story. |
| `results[].title` | Headline text of the ranked news article. |
| `results[].url` | Web address pointing directly to the article on Naver News. |
| `results[].thumbnail_url` | Image link for the article preview thumbnail. |

### Notes

- Filtering by media_name accepts Korean or English outlet names and returns up to 5 articles for that outlet.
- Omitting media_name returns the top 50 ranked articles across all outlets.
- The limit parameter caps the returned entries up to the requested integer but does not support pagination.
- Articles in the response do not include release timestamps or date values.

### Pricing

$0.027 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/news-rankings.json`](../../../catalog/models/naver/news-rankings.json) · Store page: https://www.sandbase.ai/model/naver/news-rankings
