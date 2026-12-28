# Naver Knowledge iN Questions and Answers API: pricing, parameters and code examples

`naver/knowledge-in` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fknowledge-in#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search questions, community answers, and related sponsor ads from Naver Knowledge iN by keyword. It returns question snippets, answer excerpts, respondent details, and thread URLs.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fknowledge-in#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fknowledge-in#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/knowledge-in", "query": "Coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/knowledge-in', {'query': 'Coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/knowledge-in", {
  "query": "Coffee"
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
	result, err := c.Run(ctx, "naver/knowledge-in", sandbase.Params{
		"query": "Coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/knowledge-in` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | string |  | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). Each page has up to 10 results on desktop, and up to…  |
| `query` | string | yes | Parameter defines the search query. You can use anything that you would use in a regular Naver Knowledge iN search.  |
| `period` | string |  | Parameter defines the time period for search results. This parameter defaults to all. Available options: all: search without time restrictions (default), 1h: 1 hour, 1d: 1 day, 1w: 1 week, 1m: 1 month, 3m: 3 months,…  |
| `answerer` | string |  | Parameter defines who answered the questions. This parameter defaults to 0 (all answerers). Professionals mostly answer questions about their field, so they have the most results for queries in Korean about it (e.g., 3…  |

## Details

This API retrieves community question-and-answer threads from Naver Knowledge iN based on search keywords. Responses include thread titles, question snippets, detailed answer summaries, author profile links, and associated advertisements. Callers specify a query string along with optional filters for timeframe, respondent expertise, and page number.

### Use cases

- Track Korean consumer sentiment and common questions regarding specific consumer goods.
- Monitor answers provided by verified professionals such as lawyers or medical specialists.
- Extract community-generated FAQ datasets for natural language processing and customer support research.
- Analyze competitor product mentions and contextual ad placements across Korean discussion threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/knowledge-in" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Parameter defines the search query. You can use anything that you would use in a regular Naver Knowledge iN search. |
| `period` | string | No | Parameter defines the time period for search results. This parameter defaults to all. Available options: all: search without time restrictions (default), 1h: 1 hour, 1d: 1 day, 1w: 1 week, 1m: 1 month, 3m: 3 months, 6m: 6 months, 1y: 1 year, Custom date range in the format fromYYYYMMDDtoYYYYMMDD (e.g., from20250801to20250830). |
| `answerer` | string | No | Parameter defines who answered the questions. This parameter defaults to 0 (all answerers). Professionals mostly answer questions about their field, so they have the most results for queries in Korean about it (e.g., 3 - Lawyers for 이혼 소송, divorce lawsuit), and can have few results, or none, for other queries. For some options, Naver may return no results for any query. Head to the [Naver Knowledge iN answerers page](https://serpapi.com/naver-knowledge-in-answerers) for a full list of supported answerers. |
| `page` | string | No | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). Each page has up to 10 results on desktop, and up to 15 results on mobile and tablet. Naver Knowledge iN returns at most 1,000 results for a query, so up to page 100 on desktop, and up to page 67 on mobile and tablet. Most queries have fewer results, and end on an earlier page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads_results": [
    {
      "description": "매일 마시는 아메리카노, 네스카페 돌체구스토 네오와 함께 집에서도 간편하게",
      "favicon": "https://search.pstatic.net/common/?src=https%3A%2F%2Fimg-shop.pstatic.net%2Ffront%2Fnaver_favicon.ico&type=f30_30_png_expire24",
      "link": "https://ader.naver.com/v1/Yc4ZZzwJDi1fZEfsXQiELsT9eEh6eNxB3NrEYtlv-a0kmUHH6GksJa8cdGoinJnQG8Fx_4PcHpQJhCGIQJ5ae7r6IG-7fWNQ9q1Zcy64k4PZeYqzQEt-PxAVfOzDVXOORre...",
      "site": "brand.naver.com/nestlestore",
      "source": "네슬레공식몰",
      "thumbnail": "https://searchad-phinf.pstatic.net/MjAyNjEwMjlfODUg/MDAxNzkzMjYyNzEyOTcz.t9D6s76zT067M7QuOff68osu793dodfH9srR6WkHPVgg.I0c4o3nuH1VJQ6HHBayNSoEBgLNVyYbQQBEpsVm...",
      "title": "NEW 돌체구스토 네오 올겨울 우주급 홈카페"
    }
  ],
  "organic_results": [
    {
      "answer": {
        "author": {
          "badge": "우주신",
          "link": "https://kin.naver.com/search/profileLink?answerNo=2&dirId=8020306&docId=496420021&kinsrch_src=pc_tab_kin",
          "name": "블로그 지수 조회",
          "thumbnail": "https://search.pstatic.net/common/?src=https%3A%2F%2Fkin-phinf.pstatic.net%2F20251204_117%2F1764838974843POpF6_PNG%2Fflow_2025-12-04_175441929.png&type=f32_32"
        },
        "date": "1주 전",
        "link": "https://kin.naver.com/qna/detail.naver?answerNo=2&dirId=8020306&docId=496420021&kinsrch_src=pc_tab_kin&qb=Q29mZmVl#answer2",
        "snippet": "커피값도 무시 못하는 요즘 관련 답변드릴게요. 카페 지출을 줄이려면 집에서는 콜드브루 원액을 물에 타거나, 드립백을 활용해 보세요. 드립백은 컵에 걸고 커피 가루가 골고루 젖을 정도로 물을... 회사에서는 블랙커피 분말을 준비해 두거나 드립백을 이용하면 간편합니다. 정수기 온수가 ..."
      },
      "link": "https://kin.naver.com/qna/detail.naver?answerNo=2&dirId=8020306&docId=496420021&kinsrch_src=pc_tab_kin&qb=Q29mZmVl",
      "position": 1,
      "snippet": "커피값도 식비에 포함되니까 은근 무시 못 하겠어요. 카페 대신 집이나 회사에서 맛있게 타 먹는 방법 있을까요?",
      "title": "커피값도 무시 못하는 요즘"
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:34:14 UTC",
    "id": "6b315a2657be58f9b3349fa5",
    "json_endpoint": "https://serpapi.com/searches/YuyZA4WCOT0bwSOY9JCI7zc5fwi5Q53salXLDvzbyD4/6b315a2657be58f9b3349fa5.json",
    "markdown_endpoint": "https://serpapi.com/searches/YuyZA4WCOT0bwSOY9JCI7zc5fwi5Q53salXLDvzbyD4/6b315a2657be58f9b3349fa5.md",
    "naver_knowledge_in_url": "https://search.naver.com/search.naver?where=kin&query=Coffee",
    "processed_at": "2026-12-27 18:34:14 UTC",
    "raw_html_file": "https://serpapi.com/searches/YuyZA4WCOT0bwSOY9JCI7zc5fwi5Q53salXLDvzbyD4/6b315a2657be58f9b3349fa5.html",
    "status": "Success",
    "total_time_taken": 1.28
  },
  "search_parameters": {
    "device": "desktop",
    "engine": "naver_knowledge_in",
    "query": "Coffee"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?device=desktop&engine=naver_knowledge_in&page=2&query=Coffee"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | Title of the question posted on Naver Knowledge iN. |
| `organic_results[].snippet` | Text excerpt of the question content. |
| `organic_results[].link` | Direct URL linking to the question thread on Naver. |
| `organic_results[].answer.snippet` | Excerpt of the highlighted answer text. |
| `organic_results[].answer.date` | Date or relative time string indicating when the answer was posted. |
| `organic_results[].answer.author.name` | Display name or masked username of the user who answered. |
| `organic_results[].answer.author.badge` | Reputation tier or level badge awarded to the respondent. |
| `ads_results[].title` | Headline text of an advertisement displayed alongside the search results. |

### Notes

- Desktop searches return up to 10 results per page and cap at 100 pages, limiting total results to a maximum of 1,000 items.
- The period filter supports preset intervals like 1h, 1d, 1w, 1m, 3m, 6m, and 1y, as well as custom date ranges using the fromYYYYMMDDtoYYYYMMDD format.
- Filtering by specialized answerer categories can return zero results for queries outside the professional's domain.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/knowledge-in.json`](../../../catalog/models/naver/knowledge-in.json) · Store page: https://www.sandbase.ai/model/naver/knowledge-in
