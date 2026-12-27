# G2 Product Alternatives API: pricing, parameters and code examples

`g2/alternatives` · data API · G2 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/g2.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=g2%2Falternatives#inspect)

**Price:** about $0.00085 per call · **Modes:** sync

List alternative software products ranked by G2 for a specified product slug or URL.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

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
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("g2/alternatives", {
  "product": "slack"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "g2/alternatives", sandbase.Params{
	"product": "slack",
})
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
