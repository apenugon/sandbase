# Product Hunt Launch Votes and Details API: pricing, parameters and code examples

`product-hunt/post-detail` · data API · Product Hunt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-hunt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-hunt%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get the current vote count, status, and metadata for an individual Product Hunt launch using its numeric post ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-hunt/post-detail", "post_id": "1373532"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-hunt/post-detail', {'post_id': '1373532'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-hunt/post-detail", {
  "post_id": "1373532"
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
	result, err := c.Run(ctx, "product-hunt/post-detail", sandbase.Params{
		"post_id": "1373532",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-hunt/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The numeric ID of one launch, the id on category_posts rows.  |

## Details

This endpoint retrieves details for a single Product Hunt launch, including its vote tally, product name, tagline, and media asset links. It requires a numeric post ID as input to locate the specific launch record.

### Use cases

- Monitor real-time vote counts for an active product launch.
- Retrieve embeddable badge and preview card URLs for display on external websites.
- Track whether a specific submission has received featured status on the platform.
- Inspect launch metadata such as product titles, taglines, and post URLs for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-hunt/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "1373532"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | The numeric ID of one launch, the id on category_posts rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "producthunt",
  "results": {
    "badge_url": "https://api.producthunt.com/widgets/embed-image/v1/featured.svg?post_id=1373532",
    "card_url": "https://cards.producthunt.com/cards/posts/1373532",
    "id": "1373532",
    "is_featured": true,
    "name": "Cape",
    "platform": "producthunt",
    "tagline": "Visual canvas for agents + humans to design together",
    "url": "https://www.producthunt.com/posts/1373532",
    "vote_count": 88
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the endpoint. |
| `platform` | The name of the source platform. |
| `results.id` | The unique numeric identifier of the launch post. |
| `results.name` | The title or brand name of the launched product. |
| `results.tagline` | The short description or slogan of the product. |
| `results.url` | The canonical web link to the launch page on Product Hunt. |
| `results.vote_count` | The total number of votes logged for the post. |
| `results.is_featured` | A boolean indicating whether the post is featured on the main feed. |
| `results.badge_url` | The web address for the embeddable featured badge image. |
| `results.card_url` | The URL for the social preview card image of the post. |

### Notes

- The post_id parameter must be supplied as a numeric string.
- The endpoint queries one post per request and does not use pagination.
- Image assets in badge_url and card_url link directly to hosted Product Hunt media.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-hunt/post-detail.json`](../../../catalog/models/product-hunt/post-detail.json) · Store page: https://www.sandbase.ai/model/product-hunt/post-detail
