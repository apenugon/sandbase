# SSPAI Article Details API: pricing, parameters and code examples

`sspai/post-detail` · data API · SSPAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sspai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sspai%2Fpost-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve full article text and metadata from SSPAI using an article link or post ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sspai/post-detail", "url": "https://sspai.com/post/120610"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sspai/post-detail', {'url': 'https://sspai.com/post/120610'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sspai/post-detail", {
  "url": "https://sspai.com/post/120610"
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
	result, err := c.Run(ctx, "sspai/post-detail", sandbase.Params{
		"url": "https://sspai.com/post/120610",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sspai/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An sspai article link such as https://sspai.com/post/120610, or just the number 120610. Other forms are rejected.  |

## Details

This endpoint extracts article metadata along with the complete plain-text body from SSPAI. It accepts either a direct article web link or a numeric post identifier. For members-only entries, it returns only the publicly accessible preview text.

### Use cases

- Archive long-form technology and productivity articles into an offline database.
- Ingest plain-text article bodies into local search and retrieval-augmented generation systems.
- Aggregate article summaries and cover images into an RSS reader or news dashboard.
- Analyze author contributions across specific tech topics and productivity categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sspai/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://sspai.com/post/120610"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An sspai article link such as https://sspai.com/post/120610, or just the number 120610. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "sspai",
  "results": {
    "author_avatar_url": "https://cdnfile.sspai.com/2023/05/22/f3186d6308632cb52db0a49100cc0770.JPG",
    "author_name": "Microhoo",
    "author_slug": "Microhoo",
    "collected_at": "2026-12-27T08:45:24+00:00",
    "cover_image": "https://cdnfile.sspai.com/2026/12/13/article/936c9cfd-05ac-a04c-3453-daf7e0cbcd9d.jpeg",
    "id": "120610",
    "platform": "sspai",
    "published_at": "2026-12-14T02:00:14+00:00",
    "summary": "常年与王家卫合作的摄影指导杜可风，在接受《FilmandDigitalTimes》采访时，把灯光比作空间里的「风水」，他认为光线是最容易操控的元素，可以用来营造舒适感，而演员一旦因此和空间有了默契，动 ...",
    "text": "常年与王家卫合作的摄影指导杜可风，在接受《Film and Digital Times》采访时，把灯光比作空间里的「风水」，他认为光线是最容易操控的元素，可以用来营造舒适感，而演员一旦因此和空间有了默契，动作自然就会松弛流畅起来。甚至在早年拍摄时因为条件有限，杜可风常常「偷」街头的霓虹灯当光源，他说「霓虹像女人的...",
    "title": "不靠摆拍留住氛围，vivo S70 旗舰版用「光」重塑人像质感",
    "url": "https://sspai.com/post/120610"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the post. |
| `results.title` | Headline of the article. |
| `results.summary` | Brief summary or excerpt of the article. |
| `results.text` | Complete plain-text body of the article, or public preview text for members-only posts. |
| `results.cover_image` | URL to the primary cover illustration of the article. |
| `results.author_name` | Display name of the author. |
| `results.author_avatar_url` | Direct link to the author profile picture. |
| `results.published_at` | Timestamp indicating when the article became publicly available. |
| `results.url` | Canonical web link to the article. |

### Notes

- Accepts either a standard URL such as https://sspai.com/post/120610 or the raw numeric ID alone.
- Restricted members-only entries contain only the public preview snippet in the text field.
- Fields such as like_count, comment_count, and is_free can be omitted from the results object.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sspai/post-detail.json`](../../../catalog/models/sspai/post-detail.json) · Store page: https://www.sandbase.ai/model/sspai/post-detail
