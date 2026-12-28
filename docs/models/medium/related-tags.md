# Medium Related Topics API: pricing, parameters and code examples

`medium/related-tags` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Frelated-tags#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List topics related to a specific Medium tag along with follower counts and post totals.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Frelated-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Frelated-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/related-tags", "tag": "machine-learning"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/related-tags', {'tag': 'machine-learning'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/related-tags", {
  "tag": "machine-learning"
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
	result, err := c.Run(ctx, "medium/related-tags", sandbase.Params{
		"tag": "machine-learning",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/related-tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | A Medium topic such as machine-learning, or a medium.com/tag/ link. Only a-z, digits and hyphens; spaces become hyphens.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns around ten related topics for a given Medium topic tag. It provides engagement metrics for each related tag, including total follower count, post count, and rank. Queries require a tag slug or URL, with an optional limit parameter to restrict the result count.

### Use cases

- Discover adjacent tags to optimize content categorization on Medium.
- Compare audience sizes across niche subjects by evaluating follower and post volumes.
- Map relationships between technical domains to build topic recommendation trees.
- Identify growing subject areas with high story counts for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/related-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "machine-learning"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | A Medium topic such as machine-learning, or a medium.com/tag/ link. Only a-z, digits and hyphens; spaces become hyphens. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_tags",
  "count": 9,
  "platform": "medium",
  "results": [
    {
      "follower_count": 9949359,
      "platform": "medium",
      "post_count": 606658,
      "rank": 1,
      "slug": "artificial-intelligence",
      "title": "Artificial Intelligence",
      "url": "https://medium.com/tag/artificial-intelligence"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of related topics returned in the response. |
| `results[]` | The list of topic objects related to the queried tag. |
| `results[].title` | The display name of the related topic. |
| `results[].slug` | The URL-friendly identifier for the topic tag. |
| `results[].follower_count` | The total number of Medium accounts following this topic. |
| `results[].post_count` | The total number of stories tagged under this topic. |
| `results[].rank` | The relevance ranking position of the topic relative to the queried tag. |
| `results[].url` | The web address for the tag page on Medium. |

### Notes

- The tag parameter accepts either a hyphenated slug or a full medium.com/tag/ link.
- Input tags must use only lowercase letters, numbers, and hyphens, with spaces converted to hyphens.
- The limit parameter must be a positive integer that caps the number of items returned without fetching additional pages.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/related-tags.json`](../../../catalog/models/medium/related-tags.json) · Store page: https://www.sandbase.ai/model/medium/related-tags
