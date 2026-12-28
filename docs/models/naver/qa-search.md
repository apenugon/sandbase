# Naver Knowledge iN Question Search API: pricing, parameters and code examples

`naver/qa-search` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fqa-search#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

Search questions on Naver Knowledge iN by keyword and retrieve question titles, category classifications, and answer counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fqa-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fqa-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/qa-search", "keyword": "노트북 추천"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/qa-search', {'keyword': '노트북 추천'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/qa-search", {
  "keyword": "노트북 추천"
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
	result, err := c.Run(ctx, "naver/qa-search", sandbase.Params{
		"keyword": "노트북 추천",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/qa-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | relevance (default) or newest.  |
| `keyword` | string | yes | Words to find in Knowledge iN questions, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves question listings from Naver Knowledge iN matching a query string. It returns metadata such as categories, URLs, answer counts, and text excerpts, but excludes answer bodies. Requests require a keyword and accept optional sorting and pagination tokens.

### Use cases

- Track consumer inquiries and buying advice discussions for specific products.
- Monitor user questions and recurring issues related to brand names.
- Analyze common Korean Q&A topics across distinct service categories.
- Identify trending questions by sorting results by newest submissions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/qa-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "노트북 추천"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in Knowledge iN questions, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | relevance (default) or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "qa_search",
  "count": 10,
  "next_page_token": "pt1.EQYlsgtibCMfwuJijLD4LSOkAZT1PWpV3pz9dK2lB30UvJYNHZs7BFmGKGsHZ3bM304P1lvQsbdRQBEmx8m5-OIK71-TdwS3HXQvIH_HIwTjVR2udBs9zxseSEPeXKRczM5jhPisgfp5nGwDeqGdUbDPO...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "naver",
  "results": [
    {
      "answer_count": 6,
      "author_name": "이준호(junh****)",
      "category": "Q&A > 영양학 이론",
      "dir_id": "71105",
      "excerpt": "요즘은 어떤지... 사실 저도 오래되서 잘 모르겠지만.. 예전에는 그래도 대부분 윈도우 기반을 사용하다보니 윈도우를 썼습니다. 전공 수업에서는 보고서 작성과 발표 자료, 엑셀을......",
      "id": "496421128",
      "platform": "naver",
      "posted_at": "2026-12-20T15:00:00+00:00",
      "posted_at_label": "2026.12.21.",
      "rank": 1,
      "title": "식품영양학과 노트북 추천",
      "upvote_count": 0,
      "url": "https://kin.naver.com/qna/detail.naver?dirId=71105&docId=496421128&answerNo=1&qb=64W47Yq467aBIOy2lOyynA=="
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass into the next request to retrieve the following page of results. |
| `pagination.has_more` | True if more pages of questions exist for the search query. |
| `results[].id` | Unique numerical identifier for the question document. |
| `results[].title` | Headline text of the question. |
| `results[].category` | Hierarchical category path assigned to the question. |
| `results[].answer_count` | Total number of answers provided to the question. |
| `results[].posted_at` | ISO 8601 timestamp marking when the question was posted. |
| `results[].excerpt` | Short snippet of the question text. |
| `results[].url` | Direct URL to view the question thread on Naver Knowledge iN. |

### Notes

- Each call returns 10 items per page.
- To paginate, provide the previous response next_page_token as page_token while keeping keyword and sort identical.
- The sort parameter accepts relevance by default or newest.
- Question answers are not included in the response payload.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/qa-search.json`](../../../catalog/models/naver/qa-search.json) · Store page: https://www.sandbase.ai/model/naver/qa-search
