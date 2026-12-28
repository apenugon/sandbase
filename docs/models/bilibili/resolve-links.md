# Bilibili Video Link Resolver API: pricing, parameters and code examples

`bilibili/resolve-links` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fresolve-links#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Resolve Bilibili video URLs, b23.tv short links, BV IDs, or AV numbers into canonical video identifiers and web addresses.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fresolve-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fresolve-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/resolve-links", "url": "https://www.bilibili.com/video/BV1DYjA6KEJ7"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/resolve-links', {'url': 'https://www.bilibili.com/video/BV1DYjA6KEJ7'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/resolve-links", {
  "url": "https://www.bilibili.com/video/BV1DYjA6KEJ7"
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
	result, err := c.Run(ctx, "bilibili/resolve-links", sandbase.Params{
		"url": "https://www.bilibili.com/video/BV1DYjA6KEJ7",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/resolve-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The video to convert, in any of four forms: BV ID, av number (av170001 or just the digits), video link, or b23.tv short link. Anything else returns 422.  |

## Details

This API normalizes various forms of Bilibili video references into unified identifiers. It accepts full video links, b23.tv short links, standard BV strings, or numeric AV references as input. The output returns the canonical desktop URL, standard BV ID, and the numeric archive identifier (aid).

### Use cases

- Expand b23.tv short share links into permanent video web addresses.
- Convert legacy AV numbers into modern BV format identifiers.
- Normalize user-submitted video links into consistent IDs before database storage.
- Obtain the internal numeric aid needed for downstream Bilibili video endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/resolve-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.bilibili.com/video/BV1DYjA6KEJ7"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The video to convert, in any of four forms: BV ID, av number (av170001 or just the digits), video link, or b23.tv short link. Anything else returns 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "resolve_links",
  "platform": "bilibili",
  "results": {
    "aid": "116770799295304",
    "id": "BV1DYjA6KEJ7",
    "platform": "bilibili",
    "url": "https://www.bilibili.com/video/BV1DYjA6KEJ7"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation performed by the endpoint. |
| `platform` | The platform identified for the request. |
| `results` | An object containing the resolved video details. |
| `results.aid` | The numeric archive identifier of the video. |
| `results.id` | The canonical BV identifier of the video. |
| `results.platform` | The platform of the resolved video resource. |
| `results.url` | The standard web URL for the resolved video. |

### Notes

- Accepts four input formats: BV ID, AV number with or without the 'av' prefix, full video URL, or b23.tv short link.
- Input strings that do not match one of the four supported video link formats return a 422 error.
- Resolves one link or identifier per request.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/resolve-links.json`](../../../catalog/models/bilibili/resolve-links.json) · Store page: https://www.sandbase.ai/model/bilibili/resolve-links
