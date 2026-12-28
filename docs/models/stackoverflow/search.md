# Stack Overflow Question Search API: pricing, parameters and code examples

`stackoverflow/search` · data API · Stack Overflow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stack-overflow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stackoverflow%2Fsearch#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

Search questions across Stack Overflow or other Stack Exchange communities using keywords and optional tag filters. Returns question metadata including view counts, scores, answer counts, tags, and author profiles.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/search", "keyword": "python asyncio"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stackoverflow/search', {'keyword': 'python asyncio'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stackoverflow/search", {
  "keyword": "python asyncio"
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
	result, err := c.Run(ctx, "stackoverflow/search", sandbase.Params{
		"keyword": "python asyncio",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stackoverflow/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Technology tags to filter by, such as python or kubernetes; several are joined with semicolons, as in python;asyncio, up to 5. Leave it out to not filter by tag.  |
| `site` | string |  | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different…  |
| `sort` | string |  | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation.  |
| `keyword` | string | yes | Search words looked up in question titles and bodies, such as python asyncio, up to 200 characters.  |
| `page_token` | string |  | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows…  |

## Details

This endpoint returns question listings from Stack Overflow or designated Stack Exchange sites matching keyword queries. It accepts search terms, tag filters, sorting criteria, and site identifiers. Results provide question summaries and engagement metrics without the full body text.

### Use cases

- Find relevant troubleshooting threads and solutions for specific software errors.
- Track frequent developer questions and discussions around designated technology tags.
- Gather high-scoring technical questions to evaluate or benchmark coding models.
- Monitor community engagement and activity trends across different Stack Exchange platforms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stackoverflow/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "python asyncio"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words looked up in question titles and bodies, such as python asyncio, up to 200 characters. |
| `page_token` | string | No | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows and each is one call; the last page has no next_page_token. |
| `site` | string | No | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different site is rejected. |
| `sort` | string | No | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation. |
| `tag` | string | No | Technology tags to filter by, such as python or kubernetes; several are joined with semicolons, as in python;asyncio, up to 5. Leave it out to not filter by tag. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.vb0IOJFDIqTUCSZUbdbBmVMYxeboEYt19ewLZoif4AEZAyVF53DDYf2LjOSG4-2M8vBPSd0H48W-nt1GILxEfAf_UCpmnYQc5CiROa0n0qxYAuMSHrpYBEls4i-JZHKC3sYumUXmumMG7rHQ5ABQ9lNRW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "stackoverflow",
  "results": [
    {
      "accepted_answer_id": "27436735",
      "answer_count": 13,
      "author_avatar_url": "https://www.gravatar.com/avatar/42eb209025dcee220fb890220c66ecbd?s=256&d=identicon&r=PG&f=y&so-version=2",
      "author_id": "3654650",
      "author_name": "user3654650",
      "author_reputation": 6433,
      "collected_at": "2026-12-27T08:45:26+00:00",
      "edited_at": "2022-12-11T05:24:08+00:00",
      "id": "27435284",
      "is_answered": true,
      "platform": "stackoverflow",
      "posted_at": "2014-12-12T01:03:57+00:00",
      "rank": 1,
      "score": 400,
      "tags": [
        "python"
      ],
      "title": "multiprocessing vs multithreading vs asyncio",
      "updated_at": "2024-11-10T06:30:27+00:00",
      "url": "https://stackoverflow.com/questions/27435284/multiprocessing-vs-multithreading-vs-asyncio",
      "view_count": 221780
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the question. |
| `results[].title` | Headline text of the question. |
| `results[].url` | Direct web address for the question thread. |
| `results[].score` | Net vote count earned by the question. |
| `results[].answer_count` | Total number of answers posted for the question. |
| `results[].view_count` | Total number of views on the question page. |
| `results[].is_answered` | Boolean indicating whether the question has an accepted answer or an answer with positive votes. |
| `results[].tags[]` | Topic label assigned to the question. |
| `results[].author_name` | Username of the person who posted the question. |
| `next_page_token` | Cursor string passed into page_token to retrieve the next batch of results. |

### Notes

- Each page yields up to 20 question records; an absent next_page_token indicates the final page.
- To fetch subsequent pages, provide the next_page_token as the page_token while keeping other parameters identical.
- Multiple tags can be filtered by joining up to 5 tags with semicolons, such as python;asyncio.
- Results exclude full post body text; separate detail queries are necessary to inspect full question descriptions.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stackoverflow/search.json`](../../../catalog/models/stackoverflow/search.json) · Store page: https://www.sandbase.ai/model/stackoverflow/search
