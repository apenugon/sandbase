# Flickr Related Tags API: pricing, parameters and code examples

`flickr/related-tags` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Frelated-tags#inspect)

**Price:** $0.013416 per run in this example (actual price may vary) · **Modes:** sync

List the most frequent co-occurring tags for a given Flickr tag based on the newest public photo uploads. Returns occurrence counts, percentages, and sample photo IDs for each related tag.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.013416 |
| limit=20 | 0.013416 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013416 * Math.ceil(Math.min(20.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Frelated-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Frelated-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/related-tags", "tag": "sunset"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/related-tags', {'tag': 'sunset'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/related-tags", {
  "tag": "sunset"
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
	result, err := c.Run(ctx, "flickr/related-tags", sandbase.Params{
		"tag": "sunset",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/related-tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | One tag, such as sunset.  |
| `limit` | integer |  | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. default `20`; range 1–20 |

## Details

This endpoint returns the tags that appear most frequently alongside a specified tag across the most recent public Flickr photos. It requires a target tag string and accepts an optional row limit up to 20. Results reflect immediate upload activity and include sample photo identifiers for verification.

### Use cases

- Discover common sub-topics and keywords associated with broad photography themes.
- Expand search queries with relevant terms and complementary keywords.
- Analyze real-time tagging patterns across recently uploaded photography.
- Suggest related descriptive tags to users categorizing image libraries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/related-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "sunset"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | One tag, such as sunset. |
| `limit` | integer | No | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_tags",
  "count": 20,
  "platform": "flickr",
  "results": [
    {
      "photo_count": 12,
      "platform": "flickr",
      "rank": 1,
      "sample_photo_ids": [
        "55730089939"
      ],
      "scanned_photo_count": 20,
      "share_pct": 60,
      "tag": "bluehour"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of related tag entries returned in the response. |
| `results[].tag` | Name of the related tag found alongside the requested tag. |
| `results[].rank` | Numeric ranking of the tag based on co-occurrence frequency. |
| `results[].photo_count` | Number of scanned photos that include both the queried tag and this tag. |
| `results[].scanned_photo_count` | Total number of recent public photos inspected for this query. |
| `results[].share_pct` | Percentage of scanned photos containing this co-occurring tag. |
| `results[].sample_photo_ids[]` | Flickr photo identifier for an image containing this tag combination. |

### Notes

- The tag parameter accepts a single word or phrase without symbols.
- The limit parameter accepts values from 1 to 20, defaulting to 20.
- Calculations reflect tags found across the 20 newest public photos matching the query tag.

### Pricing

$0.013416 per block of 20 rows: the default 20 rows cost $0.013416, up to 20 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/related-tags.json`](../../../catalog/models/flickr/related-tags.json) · Store page: https://www.sandbase.ai/model/flickr/related-tags
