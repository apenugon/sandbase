# Stack Overflow Question Details API: pricing, parameters and code examples

`stackoverflow/post-detail` · data API · Stack Overflow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stack-overflow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stackoverflow%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get full question details from Stack Overflow or Stack Exchange sites using a question URL or ID. Returns the plain-text question body, author metadata, tags, and vote scores.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/post-detail", "url": "https://stackoverflow.com/questions/11227809"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stackoverflow/post-detail', {'url': 'https://stackoverflow.com/questions/11227809'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stackoverflow/post-detail", {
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
	result, err := c.Run(ctx, "stackoverflow/post-detail", sandbase.Params{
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

Same call via the path form: `POST /v1/api/stackoverflow/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A question link such as https://stackoverflow.com/questions/11227809, with or without the title part, or just the number 11227809. Question links on serverfault.com, superuser.com and <name>.stackexchange.com work too.…  |
| `site` | string |  | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different…  |

## Details

This endpoint returns complete content and metadata for a single question on Stack Overflow or other Stack Exchange networks. It requires a question URL or numeric identifier, with an optional site parameter for non-default networks. Outputs include the plain-text body, view count, tags, timestamps, and accepted answer IDs.

### Use cases

- Extract question bodies and code snippets to train programming language models.
- Track question engagement metrics like view counts, answer counts, and vote scores over time.
- Analyze recurring developer problems across specific programming tags.
- Archive technical inquiries and reference discussions from Stack Exchange network sites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stackoverflow/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://stackoverflow.com/questions/11227809"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A question link such as https://stackoverflow.com/questions/11227809, with or without the title part, or just the number 11227809. Question links on serverfault.com, superuser.com and <name>.stackexchange.com work too. Other forms are rejected. |
| `site` | string | No | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different site is rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "stackoverflow",
  "results": {
    "accepted_answer_id": "11227902",
    "answer_count": 25,
    "author_avatar_url": "https://i.sstatic.net/FkjBe.png?s=256",
    "author_id": "87234",
    "author_name": "GManNickG",
    "author_reputation": 507537,
    "collected_at": "2026-12-27T08:45:27+00:00",
    "edited_at": "2026-04-08T05:35:32+00:00",
    "id": "11227809",
    "is_answered": true,
    "platform": "stackoverflow",
    "posted_at": "2012-06-27T13:51:36+00:00",
    "score": 27551,
    "tags": [
      "java"
    ],
    "text": "In this C++ code, sorting the data (before the timed region) makes the primary loop ~6x faster:\n#include <algorithm>\n#include <ctime>\n#include <iostream>\nint...",
    "title": "Why is conditional processing of a sorted array faster than of an unsorted array?",
    "updated_at": "2026-09-04T02:36:50+00:00",
    "url": "https://stackoverflow.com/questions/11227809/why-is-conditional-processing-of-a-sorted-array-faster-than-of-an-unsorted-array",
    "view_count": 2095867
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the question. |
| `results.title` | The title of the question. |
| `results.text` | The full plain-text body of the question. |
| `results.score` | The net vote score of the question. |
| `results.view_count` | The total number of views the question has received. |
| `results.tags[]` | A topic tag assigned to the question. |
| `results.author_name` | The display name of the user who posted the question. |
| `results.accepted_answer_id` | The identifier of the accepted answer, if an answer was marked as accepted. |

### Notes

- Accepts full question URLs, URLs without title slugs, or bare numeric question IDs.
- Supports alternative Stack Exchange domains such as serverfault.com, superuser.com, or math.stackexchange.com.
- Returns question data only; retrieval of answer bodies requires an answers endpoint.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stackoverflow/post-detail.json`](../../../catalog/models/stackoverflow/post-detail.json) · Store page: https://www.sandbase.ai/model/stackoverflow/post-detail
