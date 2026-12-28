# Substack Newsletter Profile API: pricing, parameters and code examples

`substack/publication` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fpublication#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up profile metadata and author information for a Substack newsletter using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fpublication#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fpublication#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/publication", "url": "https://astralcodexten.substack.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/publication', {'url': 'https://astralcodexten.substack.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/publication", {
  "url": "https://astralcodexten.substack.com"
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
	result, err := c.Run(ctx, "substack/publication", sandbase.Params{
		"url": "https://astralcodexten.substack.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/publication` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target Substack resource link. Use publication homepages for publication and publication_posts, or direct /p/ post links for post and comments. The publication action requires a URL containing a…  |

## Details

This endpoint retrieves public details for a Substack newsletter, including author names, custom domains, and bio summaries. It accepts a newsletter homepage link containing a Substack handle.

### Use cases

- Verify author identity and newsletter branding for directory listings.
- Check if a newsletter operates on a custom domain.
- Determine whether a newsletter has financial subscription features enabled.
- Extract author handles and bio descriptions for creator research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/publication" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://astralcodexten.substack.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target Substack resource link. Use publication homepages for publication and publication_posts, or direct /p/ post links for post and comments. The publication action requires a URL containing a recognizable Substack handle (custom domains may not parse), whereas publication_posts accepts custom domain links directly. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication",
  "platform": "substack",
  "results": {
    "author_name": "Scott Alexander",
    "author_username": "astralcodexten",
    "avatar_url": "https://substackcdn.com/image/fetch/$s_!bGN2!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazona...",
    "bio": "P(A|B) = [P(A)*P(B|A)]/P(B), all the rest is commentary.",
    "custom_domain": "astralcodexten.com",
    "handle": "astralcodexten",
    "language": "en",
    "name": "Astral Codex Ten",
    "payments_enabled": true,
    "platform": "substack",
    "url": "https://astralcodexten.substack.com"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.author_name` | Full name of the newsletter author. |
| `results.author_username` | Username handle associated with the author profile. |
| `results.bio` | Biography or descriptive tagline of the newsletter. |
| `results.custom_domain` | Custom web domain mapped to the newsletter, if configured. |
| `results.handle` | Unique Substack subdomain identifier for the newsletter. |
| `results.language` | Primary language code used by the newsletter. |
| `results.name` | Official title or display name of the newsletter. |
| `results.payments_enabled` | Boolean flag indicating whether financial subscription features are active. |
| `results.url` | Canonical web address of the newsletter homepage. |

### Notes

- The input URL must contain a recognizable Substack handle; direct custom domains may fail to resolve.
- Metrics such as subscriber totals and monetization flags may be omitted on certain responses.
- Direct post links are not supported by this endpoint.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/publication.json`](../../../catalog/models/substack/publication.json) · Store page: https://www.sandbase.ai/model/substack/publication
