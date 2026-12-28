# GitHub Discussion Details API: pricing, parameters and code examples

`github/discussion-detail` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fdiscussion-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed information, body text, and initial replies for a GitHub discussion using its URL or repository and discussion number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fdiscussion-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fdiscussion-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/discussion-detail", "url": "https://github.com/vercel/next.js/discussions/81472"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/discussion-detail', {'url': 'https://github.com/vercel/next.js/discussions/81472'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/discussion-detail", {
  "url": "https://github.com/vercel/next.js/discussions/81472"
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
	result, err := c.Run(ctx, "github/discussion-detail", sandbase.Params{
		"url": "https://github.com/vercel/next.js/discussions/81472",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/discussion-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A discussion link; or a repository link or owner/repo together with number.  |
| `number` | integer |  | The discussion number, when url is a repository.  |

## Details

This endpoint returns discussion content, author information, category, upvote count, and top replies from a GitHub repository. Users can provide either the full discussion URL or the repository URL accompanied by the discussion number. It provides visibility into community questions, proposals, and responses without authenticating via user accounts.

### Use cases

- Extract community feedback and feature proposals from open-source repository discussions.
- Monitor help threads to check whether community questions have marked answers.
- Archive discussion threads and prominent replies for offline technical reference.
- Track community engagement by measuring upvote counts and reply activity on key topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/discussion-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/vercel/next.js/discussions/81472"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A discussion link; or a repository link or owner/repo together with number. |
| `number` | integer | No | The discussion number, when url is a repository. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "discussion_detail",
  "platform": "github",
  "results": {
    "author_username": "michaelhays",
    "category": "Ideas",
    "is_answered": false,
    "number": 81472,
    "platform": "github",
    "replies": [
      {
        "author_username": "CoreyCole",
        "id": "13772103",
        "text": "the 'what works so far' section in the tsgo repo is relevant here. curious what bits next will need to wait on. huge win if local dev page compile times coul..."
      }
    ],
    "reply_count": 15,
    "repository": "vercel/next.js",
    "text": "Goals When building a Next.js app, it would be great to run the typecheck with the native preview, tsgo. This would drastically improve build times. Proposal...",
    "title": "Support typescript-go for builds",
    "upvote_count": 58,
    "url": "https://github.com/vercel/next.js/discussions/81472"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the discussion. |
| `results.author_username` | The GitHub username of the account that started the discussion. |
| `results.category` | The discussion category assigned within the repository, such as Ideas or General. |
| `results.is_answered` | Whether an answer has been accepted for the discussion. |
| `results.text` | The body text of the main discussion post. |
| `results.upvote_count` | The total number of upvotes the discussion has received. |
| `results.reply_count` | The count of replies returned in the response. |
| `results.replies[].author_username` | The GitHub username of the reply author. |
| `results.replies[].text` | The body text of the reply. |
| `results.replies[].posted_at` | The timestamp when the reply was posted, formatted in ISO 8601 when present. |

### Notes

- Provide either a full discussion URL in url, or supply a repository link in url along with the discussion integer in number.
- The replies array returns only the top replies shown first by GitHub, and reply_count matches the count of these items.
- The posted_at field inside replies is optional and may be omitted for certain comments.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/discussion-detail.json`](../../../catalog/models/github/discussion-detail.json) · Store page: https://www.sandbase.ai/model/github/discussion-detail
