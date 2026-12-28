# Dribbble Design Services API: pricing, parameters and code examples

`dribbble/services` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fservices#inspect)

**Price:** $0.032688 per run in this example (actual price may vary) · **Modes:** sync

List design and development services available on Dribbble with optional category filtering.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.032688 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.032688)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fservices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fservices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/services"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/services', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/services", {});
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
	result, err := c.Run(ctx, "dribbble/services", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/services` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category` | string |  | One category: landing-page, logo-design, mobile-app, web-design, development, branding, social-media, ecommerce, illustration or animation. Left out, all of them.  |

## Details

This endpoint returns active service listings posted by designers and agencies on Dribbble. It accepts an optional design category filter and a result limit. Each entry provides service titles, designer profiles, listed rates, and preview images.

### Use cases

- Aggregate freelance design offerings across categories such as web design or branding.
- Monitor rate formatting and starting rate trends for creative services.
- Collect portfolio image previews associated with active design packages.
- Filter and identify designers marked with Pro status or immediate hire availability.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/services" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | One category: landing-page, logo-design, mobile-app, web-design, development, branding, social-media, ecommerce, illustration or animation. Left out, all of them. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "services",
  "count": 29,
  "platform": "dribbble",
  "results": [
    {
      "author_avatar_url": "https://cdn.dribbble.com/users/4480668/avatars/normal/574c9469498799a3bac98f9678f2dbcf.png?1701944055",
      "author_name": "Coders Mind Pvt. Ltd.",
      "author_username": "codersmind",
      "id": "279709",
      "image_urls": [
        "https://cdn.dribbble.com/userupload/49732665/file/321e6347275408179135f2bce4d08259.png?resize=800x600&vertical=center"
      ],
      "is_pro": true,
      "is_quick_hire": true,
      "platform": "dribbble",
      "price_text": "$136",
      "title": "Stationery Design",
      "url": "https://dribbble.com/services/279709-Stationery-Design"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the service listing. |
| `results[].title` | Headline of the offered service. |
| `results[].url` | Direct URL to the service page on Dribbble. |
| `results[].price_text` | Display text showing the stated rate for the service. |
| `results[].author_name` | Display name of the designer or agency offering the service. |
| `results[].author_username` | Dribbble profile handle of the service provider. |
| `results[].is_pro` | Boolean flag indicating whether the provider holds a Pro account. |
| `results[].is_quick_hire` | Boolean flag indicating if the provider is marked for fast booking. |
| `results[].image_urls[]` | Direct URLs to showcase images included with the service listing. |

### Notes

- Supported categories include landing-page, logo-design, mobile-app, web-design, development, branding, social-media, ecommerce, illustration, and animation.
- Omitting the category parameter returns listings across all categories.
- A single call returns between 24 and 29 items unless trimmed using the limit parameter.

### Pricing

$0.032688 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/services.json`](../../../catalog/models/dribbble/services.json) · Store page: https://www.sandbase.ai/model/dribbble/services
