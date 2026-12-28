# Naver News Section Headlines API: pricing, parameters and code examples

`naver/news-by-section` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fnews-by-section#inspect)

**Price:** $0.016188 per run in this example (actual price may vary) · **Modes:** sync

List headline and recent news stories from a chosen Naver News section. Takes a topic section identifier and an optional limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-by-section#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-by-section#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/news-by-section", "section": "economy"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/news-by-section', {'section': 'economy'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/news-by-section", {
  "section": "economy"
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
	result, err := c.Run(ctx, "naver/news-by-section", sandbase.Params{
		"section": "economy",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/news-by-section` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `section` | string | yes | politics, economy, society, life, world or it (technology and science).  |

## Details

This endpoint returns up to 30 top stories and recent articles from a specified Naver News section. It requires a valid section name such as politics, economy, or technology. An optional limit parameter allows capping the number of returned article records.

### Use cases

- Track breaking economic and market headlines from major Korean press outlets.
- Feed sector-specific news streams into internal corporate intelligence dashboards.
- Monitor top political stories and their media sources over the course of the day.
- Collect recent technology and science articles for topic modeling and sentiment analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/news-by-section" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"section": "economy"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `section` | string | Yes | politics, economy, society, life, world or it (technology and science). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "news_by_section",
  "count": 30,
  "platform": "naver",
  "results": [
    {
      "aid": "0016521480",
      "category": "경제",
      "excerpt": "한국CXO연구소 조사…사장급 이상 고위직, 전체의 78% 차지 1970년 이후 출생한 젊은 오너가(家) 임원 중 회장·부회장 직함을 단 인원이 올해 처음으로 100명을 넘어선 것으로 나타났다. 27일 기업분석전문 한",
      "id": "001_0016521480",
      "media_name": "연합뉴스",
      "oid": "001",
      "platform": "naver",
      "rank": 1,
      "thumbnail_url": "https://mimgnews.pstatic.net/image/origin/001/2026/12/27/16521480.jpg?type=nf220_150",
      "title": "1970년생 이후 '젊은 오너가' 임원 중 회장·부회장 100명 넘어",
      "url": "https://n.news.naver.com/mnews/article/001/0016521480"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation performed by the endpoint. |
| `count` | The total number of news items returned in the response. |
| `results[].id` | The unique identifier of the news story combining the publisher and article codes. |
| `results[].rank` | The display order ranking of the article within the section. |
| `results[].title` | The headline text of the news article. |
| `results[].excerpt` | A brief summary or lead snippet of the article content. |
| `results[].media_name` | The name of the news organization that released the article. |
| `results[].url` | The direct web address to read the full story on Naver News. |
| `results[].thumbnail_url` | The image link for the preview thumbnail associated with the story. |

### Notes

- Accepted values for section are politics, economy, society, life, world, or it.
- The limit parameter must be an integer greater than or equal to 1, which only caps the output size and does not fetch additional historical pages.
- Some article entries may lack publication timestamps, and estimated dates are marked accordingly when calculated from relative labels.

### Pricing

$0.016188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/news-by-section.json`](../../../catalog/models/naver/news-by-section.json) · Store page: https://www.sandbase.ai/model/naver/news-by-section
