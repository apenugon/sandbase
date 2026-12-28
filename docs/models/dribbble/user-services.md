# Dribbble Designer Services API: pricing, parameters and code examples

`dribbble/user-services` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fuser-services#inspect)

**Price:** $0.008166 per run in this example (actual price may vary) · **Modes:** sync

List all services offered by a specific Dribbble designer, including pricing text, turnaround times, and preview assets. Takes a designer username or profile URL as input.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008166 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008166)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fuser-services#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fuser-services#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/user-services", "username": "halolab"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/user-services', {'username': 'halolab'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/user-services", {
  "username": "halolab"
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
	result, err := c.Run(ctx, "dribbble/user-services", sandbase.Params{
		"username": "halolab",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/user-services` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `username` | string | yes | A Dribbble username such as halolab, with or without @, or a profile link.  |

## Details

Retrieve the full list of design services offered by a specific Dribbble user. The endpoint requires a Dribbble username or profile link, and accepts an optional limit parameter to cap the number of returned items. Output details include service titles, delivery times, pricing summaries, and associated preview media.

### Use cases

- Compare service offerings and turnaround times across freelance designers.
- Display available hiring packages directly on internal agency vendor dashboards.
- Monitor competitor pricing descriptions and service scope across design disciplines.
- Catalog designer portfolios with their associated project costs and delivery timeframes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/user-services" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "halolab"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Dribbble username such as halolab, with or without @, or a profile link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_services",
  "count": 15,
  "platform": "dribbble",
  "results": [
    {
      "author_avatar_url": "https://cdn.dribbble.com/users/466659/avatars/normal/4e6b9d4db149e0da0376ead046699a2d?1796040717",
      "author_name": "HALO LAB",
      "author_username": "halolab",
      "delivery_time": "10 weeks",
      "description": "Take your brand to the next level with an in-depth, strategic approach. We’ll explore your brand’s positioning, identity, and long-term vision through intera...",
      "id": "31160",
      "image_urls": [
        "https://cdn.dribbble.com/userupload/12807591/file/still-56bc2ae91ec66af477b584c66b789695.png?resize=800x600&vertical=center"
      ],
      "is_pro": true,
      "is_quick_hire": false,
      "platform": "dribbble",
      "preview_video_url": "https://cdn.dribbble.com/userupload/12807591/file/large-75cf08d90e17470626b923d6fd1bf3e3.mp4",
      "price_text": "From $25,000",
      "title": "Brand Strategy & Full Branding Package",
      "url": "https://dribbble.com/services/31160-Brand-Strategy-Full-Branding-Package"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of services returned in the response. |
| `results[].id` | The unique identifier for the service listing. |
| `results[].title` | The name or headline of the service offered by the designer. |
| `results[].description` | The detailed textual explanation of the scope and deliverables of the service. |
| `results[].price_text` | The formatted cost text displayed for the service, such as a fixed rate or starting rate. |
| `results[].delivery_time` | The estimated duration required to complete the service. |
| `results[].is_quick_hire` | Indicates whether the designer enables direct quick-hire for this service. |
| `results[].image_urls[]` | The direct image URLs showcasing samples or previews of the service. |
| `results[].preview_video_url` | The direct link to a video sample associated with the service, if available. |
| `results[].url` | The canonical URL to the service page on Dribbble. |

### Notes

- The username field accepts a bare username, a handle starting with @, or a complete profile URL.
- Setting limit truncates the returned array to that count but does not fetch additional items beyond what one call returns.
- Designers with no listed services return an empty results array.

### Pricing

$0.008166 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/user-services.json`](../../../catalog/models/dribbble/user-services.json) · Store page: https://www.sandbase.ai/model/dribbble/user-services
