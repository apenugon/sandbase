# Stack Overflow Trending Questions API: pricing, parameters and code examples

`stackoverflow/trending` · data API · Stack Overflow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stack-overflow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stackoverflow%2Ftrending#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List hot, top-voted, or recently active questions from Stack Overflow and other Stack Exchange sites, with optional tag filtering.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stackoverflow/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stackoverflow/trending", {});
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
	result, err := c.Run(ctx, "stackoverflow/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stackoverflow/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Technology tags to filter by, such as python or kubernetes; several are joined with semicolons, as in python;asyncio, up to 5. Leave it out to not filter by tag.  |
| `site` | string |  | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different…  |
| `sort` | string |  | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation.  |
| `page_token` | string |  | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows…  |

## Details

This endpoint returns question summaries from Stack Overflow or other designated Stack Exchange sites, ranked by popularity, vote count, or activity. Users can restrict queries by up to five technology tags and specify sorting orders such as hot, week, month, votes, creation, or activity. Results provide core metrics including scores, answer counts, and author information, excluding full question bodies.

### Use cases

- Track emerging technical issues and popular discussions within specific language tags.
- Locate high-interest questions that lack accepted answers to direct community focus.
- Monitor weekly or monthly developer interest across tools like Docker or Kubernetes.
- Collect question performance metrics and author reputations for technology trend research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stackoverflow/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows and each is one call; the last page has no next_page_token. |
| `site` | string | No | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different site is rejected. |
| `sort` | string | No | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation. |
| `tag` | string | No | Technology tags to filter by, such as python or kubernetes; several are joined with semicolons, as in python;asyncio, up to 5. Leave it out to not filter by tag. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.6SmtuStOen9cikK9-F5ky95SjmWGng1MPYIr2CHlPJgRtjaYdjy82j01tWc_NJ-kAu73zrBeDM5DwDxJDLutQ3s1iFUp6k1e3ke8OvbOBv35i6vIY11ktJwZkHOQnozMWiUTScjVApkEnxMBULuiNfvhx...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "stackoverflow",
  "results": [
    {
      "answer_count": 0,
      "author_avatar_url": "https://www.gravatar.com/avatar/ce508ef88eecff818019170747633486?s=256&d=identicon&r=PG&f=y&so-version=2",
      "author_id": "31929016",
      "author_name": "Not Real",
      "author_reputation": 11,
      "collected_at": "2026-12-27T08:45:27+00:00",
      "edited_at": "2026-12-27T07:43:16+00:00",
      "id": "80024832",
      "is_answered": false,
      "platform": "stackoverflow",
      "posted_at": "2026-12-27T07:41:45+00:00",
      "rank": 1,
      "score": 1,
      "tags": [
        "r"
      ],
      "title": "How to Perform Pairwise Comparsions with WRS2 Package",
      "updated_at": "2026-12-27T07:43:16+00:00",
      "url": "https://stackoverflow.com/questions/80024832/how-to-perform-pairwise-comparsions-with-wrs2-package",
      "view_count": 25
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier of the question. |
| `results[].title` | The headline of the question. |
| `results[].url` | The direct URL to the question on the platform. |
| `results[].score` | The net score of the question calculated as upvotes minus downvotes. |
| `results[].answer_count` | The total number of answers posted to the question. |
| `results[].view_count` | The number of times the question has been viewed. |
| `results[].is_answered` | Indicates whether the question has an accepted answer or an answer with a positive score. |
| `results[].tags[]` | Technology and topic labels assigned to the question. |
| `results[].author_name` | The display name of the user who posted the question. |
| `next_page_token` | A cursor string to supply in page_token to retrieve the subsequent set of rows. |

### Notes

- Each response yields up to 20 questions per call; supply the received next_page_token value into page_token for subsequent pages.
- Filter by multiple tags by joining up to 5 tag names with semicolons, such as python;asyncio.
- The site parameter defaults to stackoverflow but accepts other Stack Exchange identifiers such as serverfault, superuser, or askubuntu.
- Question body text is omitted from these rows; full text requires a post detail request.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stackoverflow/trending.json`](../../../catalog/models/stackoverflow/trending.json) · Store page: https://www.sandbase.ai/model/stackoverflow/trending
