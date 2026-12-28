# Medium Story Details and Text API: pricing, parameters and code examples

`medium/article-detail` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Farticle-detail#inspect)

**Price:** $0.002374 per run in this example (actual price may vary) · **Modes:** sync

Retrieve full article text, metadata, author details, and engagement counts for a single Medium story using its URL or story ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002374 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002374)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Farticle-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Farticle-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/article-detail", "url": "62edea66ffa4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/article-detail', {'url': '62edea66ffa4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/article-detail", {
  "url": "62edea66ffa4"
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
	result, err := c.Run(ctx, "medium/article-detail", sandbase.Params{
		"url": "62edea66ffa4",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/article-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Medium story link, which ends in the story ID, or that ID alone, such as 62edea66ffa4. Other forms are rejected before any charge.  |

## Details

This endpoint returns the content and metadata of an individual Medium story, including author profile details, engagement counts, and structured paragraphs. It requires either the complete Medium article URL or the story ID alone. Public stories include full article text, while member-only stories return only the public preview.

### Use cases

- Extract full article text and structured paragraph formatting for natural language processing or reading applications.
- Monitor engagement metrics such as likes, comments, and voter counts for specific posts.
- Collect author profile information, follower counts, and publication affiliations for research.
- Archive story metadata, tags, and reading estimates for editorial tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/article-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "62edea66ffa4"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Medium story link, which ends in the story ID, or that ID alone, such as 62edea66ffa4. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article_detail",
  "platform": "medium",
  "results": {
    "author_avatar_url": "https://miro.medium.com/v2/resize:fit:1200/1*8E6Laeaz-zMfU_rkpZUyKw.png",
    "author_bio": "Everyone’s stories and ideas",
    "author_follower_count": 1527006,
    "author_id": "504c7870fdb6",
    "author_name": "Medium",
    "author_username": "Medium",
    "canonical_url": "https://medium.com/blog/updating-our-rules-june-2023-62edea66ffa4",
    "comment_count": 66,
    "edited_at": "2023-06-28T18:01:22+00:00",
    "excerpt": "This month, we are updating our Rules. As the world evolves, so do the ways in which people use Medium. To accommodate this, we regularly…",
    "id": "62edea66ffa4",
    "is_members_only": false,
    "language": "en",
    "like_count": 5169,
    "paragraphs": [
      {
        "text": "Updating Our Rules — June 2023",
        "type": "H3"
      }
    ],
    "platform": "medium",
    "posted_at": "2023-06-28T18:01:22+00:00",
    "publication_id": "15f753907972",
    "publication_name": "The Medium Blog",
    "publication_slug": "blog",
    "reading_time_minutes": 1,
    "tags": [
      "medium"
    ],
    "text": "Updating Our Rules — June 2023\n\nThis month, we are updating our Rules. As the world evolves, so do the ways in which people use Medium. To accommodate this, ...",
    "title": "Updating Our Rules — June 2023",
    "url": "https://medium.com/blog/updating-our-rules-june-2023-62edea66ffa4",
    "voter_count": 433,
    "word_count": 264
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the Medium story. |
| `results.title` | Title of the story. |
| `results.text` | Full text of the story for public articles, or preview text for member-only articles. |
| `results.is_members_only` | Boolean flag indicating whether the story is restricted to Medium members. |
| `results.author_name` | Display name of the story author. |
| `results.like_count` | Total number of likes or claps recorded for the story. |
| `results.paragraphs[].text` | Text content of an individual paragraph or header block. |
| `results.paragraphs[].type` | Semantic block type for the paragraph, such as H3 or P. |
| `results.tags[]` | Topic tags assigned to the article. |

### Notes

- Accepts either a full Medium article URL ending in the story ID or the alphanumeric story ID alone.
- Stories with is_members_only set to true provide only preview text rather than the entire body.
- Requests with unsupported URL structures or invalid identifiers are rejected.

### Pricing

$0.002374 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/article-detail.json`](../../../catalog/models/medium/article-detail.json) · Store page: https://www.sandbase.ai/model/medium/article-detail
