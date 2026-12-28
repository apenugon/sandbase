# Stack Overflow Question Answers API: pricing, parameters and code examples

`stackoverflow/answers` · data API · Stack Overflow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stack-overflow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stackoverflow%2Fanswers#inspect)

**Price:** $0.019188 per run in this example (actual price may vary) · **Modes:** sync

List answers for a specific Stack Overflow or Stack Exchange question by providing its link or numeric ID. Each entry includes the plain-text answer body, vote score, accepted status, and author details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fanswers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fanswers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/answers", "url": "https://stackoverflow.com/questions/11227809"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stackoverflow/answers', {'url': 'https://stackoverflow.com/questions/11227809'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stackoverflow/answers", {
  "url": "https://stackoverflow.com/questions/11227809"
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
	result, err := c.Run(ctx, "stackoverflow/answers", sandbase.Params{
		"url": "https://stackoverflow.com/questions/11227809",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stackoverflow/answers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A question link such as https://stackoverflow.com/questions/11227809, with or without the title part, or just the number 11227809. Question links on serverfault.com, superuser.com and <name>.stackexchange.com work too.…  |
| `site` | string |  | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different…  |
| `sort` | string |  | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation.  |
| `page_token` | string |  | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows…  |

## Details

This endpoint returns paginated answers posted to a specific question on Stack Overflow or network sites. It requires a question URL or ID, with optional parameters to choose sorting and target site. Responses deliver up to 20 answers per page along with community scores and author reputation metrics.

### Use cases

- Extract accepted solutions to build technical troubleshooting datasets.
- Evaluate community vote scores across competing solutions to technical problems.
- Analyze author reputation metrics to spot top subject-matter contributors.
- Ingest plain-text programming explanations into internal developer documentation tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stackoverflow/answers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://stackoverflow.com/questions/11227809"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A question link such as https://stackoverflow.com/questions/11227809, with or without the title part, or just the number 11227809. Question links on serverfault.com, superuser.com and <name>.stackexchange.com work too. Other forms are rejected. |
| `page_token` | string | No | Page token for search, trending and answers. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 rows and each is one call; the last page has no next_page_token. |
| `site` | string | No | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different site is rejected. |
| `sort` | string | No | Order of the rows. search takes relevance (the default), votes, creation or activity; trending takes hot (the default), week, month, votes, creation or activity; answers takes votes (the default), activity or creation. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "answers",
  "count": 20,
  "next_page_token": "pt1.RukY6eK5epehJW9BosN1krudIjpdecy8-uqHlQzjT_qb2ZpE8TelfKZAti26B6Akk2x-mUofW0eK6I0BQ4b4C1G8SxJprNmswRN8C7qtMR5BSQLurvNnicJObm9E3gsdCfrF9KNxWXCvbJu4dhwlzmKVh...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "stackoverflow",
  "results": [
    {
      "author_avatar_url": "https://i.sstatic.net/h7WDB.jpg?s=256",
      "author_id": "922184",
      "author_name": "Mysticial",
      "author_reputation": 473573,
      "collected_at": "2026-12-27T08:45:28+00:00",
      "edited_at": "2024-03-04T17:37:13+00:00",
      "id": "11227902",
      "is_accepted": true,
      "platform": "stackoverflow",
      "post_id": "11227809",
      "posted_at": "2012-06-27T13:56:42+00:00",
      "rank": 1,
      "score": 35299,
      "text": "You are a victim of branch prediction fail.\nWhat is Branch Prediction?\nConsider a railroad junction:\nImage by Mecanismo, via Wikimedia Commons. Used under th...",
      "updated_at": "2024-03-04T17:37:13+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the answer. |
| `results[].post_id` | The identifier of the parent question. |
| `results[].text` | The full plain-text content of the answer. |
| `results[].score` | The net community vote count received by the answer. |
| `results[].is_accepted` | Indicates whether the question owner marked this answer as accepted. |
| `results[].author_name` | The display name of the user who posted the answer. |
| `results[].author_reputation` | The platform reputation score of the answer author. |
| `next_page_token` | The pagination token to supply in the page_token parameter for the next page of results. |

### Notes

- Questions can be specified as a complete URL or as a standalone numeric ID.
- Each request returns up to 20 answers, sorted by votes by default unless activity or creation is selected.
- Pagination uses next_page_token, which should be passed back as page_token on the following call.
- Question links from Server Fault, Super User, and Stack Exchange subdomains are supported via the site parameter or matching link format.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stackoverflow/answers.json`](../../../catalog/models/stackoverflow/answers.json) · Store page: https://www.sandbase.ai/model/stackoverflow/answers
