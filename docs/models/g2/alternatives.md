# G2 Product Alternatives API: pricing, parameters and code examples

`g2/alternatives` · data API · G2 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/g2.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=g2%2Falternatives#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List alternative software products ranked by G2 for a specified product slug or URL.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=g2%2Falternatives#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=g2%2Falternatives#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "g2/alternatives", "product": "slack"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('g2/alternatives', {'product': 'slack'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("g2/alternatives", {
  "product": "slack"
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
	result, err := c.Run(ctx, "g2/alternatives", sandbase.Params{
		"product": "slack",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/g2/alternatives` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product` | string | yes | G2 product slug or URL (e.g. slack or https://www.g2.com/products/slack).  |

## Details

This endpoint returns competing software products ranked on G2 for a target application. It provides ratings, total review counts, shared categories, and direct comparison statements from reviewer feedback. The request requires a single G2 product slug or complete product URL.

### Use cases

- Identify primary competitors and alternative solutions for a target software platform.
- Extract comparative feedback points highlighting strengths and drawbacks against competitors.
- Benchmark software ratings and review volumes against category peers.
- Map out category overlap between competing vendor offerings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/g2/alternatives" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "slack"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | Yes | G2 product slug or URL (e.g. slack or https://www.g2.com/products/slack). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "description": "ClickUp is one app to replace them all. It's the future of work. More than just task management - ClickUp offers docs, reminders, goals, calendars, and even ...",
        "image": "https://images.g2crowd.com/uploads/product/image/thumb/thumb_a05e90757d45fd56faa93611eb55814d/clickup.png",
        "name": "ClickUp",
        "position": 1,
        "rating": 4.6,
        "reviewCount": 16405,
        "reviewersSay": [
          "More expensive"
        ],
        "sharedCategories": [
          "Project Collaboration"
        ],
        "slug": "clickup",
        "url": "https://www.g2.com/products/clickup/reviews",
        "vendorName": "ClickUp"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested product was located. |
| `data.items[].name` | Display name of the alternative software product. |
| `data.items[].position` | Rank order of the alternative relative to the target product. |
| `data.items[].rating` | Average user rating on a five-point scale. |
| `data.items[].reviewCount` | Total count of reviews recorded for the alternative. |
| `data.items[].reviewersSay[]` | Common comparative feedback phrases submitted by users. |
| `data.items[].sharedCategories[]` | G2 market categories shared between the target product and the alternative. |
| `data.items[].vendorName` | Name of the company or developer offering the software. |
| `data.items[].url` | Web address for the alternative product profile on G2. |

### Notes

- The product parameter accepts either a short slug or a full G2 URL.
- Items are ordered sequentially by alternative rank position.
- An invalid or missing product identifier yields a found value of false.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/g2/alternatives.json`](../../../catalog/models/g2/alternatives.json) · Store page: https://www.sandbase.ai/model/g2/alternatives
