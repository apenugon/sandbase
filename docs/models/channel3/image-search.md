# Channel3 Image Search API: pricing, parameters and code examples

`channel3/image-search` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3%2Fimage-search#inspect)

**Price:** $0.007 per call · **Modes:** async

Find products across retailers that match an image URL, with offers.

## Pricing

- **$0.007 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fimage-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fimage-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Use a public product image URL in `image_url`. Include it on every page, even when using `page_token`.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3/image-search", "image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3/image-search', {'image_url': 'https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3/image-search", {
  "image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"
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
	result, err := c.Run(ctx, "channel3/image-search", sandbase.Params{
		"image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/channel3/image-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` |  |  | Products per page, 1-30. Channel3 default: 20.  |
| `config` | object |  |   |
| `filters` | object |  |   |
| `segment` |  |  | Image segmentation. Omit to search the whole image; "AUTO" crops the main product; an object name (e.g. "shoe", "mug") crops that object.  |
| `image_url` | string | yes | Publicly accessible HTTP/HTTPS URL of a product image to search by. Required on every page, including with page_token. Base64 and data: URLs are not accepted.  |
| `page_token` |  |  | next_page_token from a previous image search's output, to fetch the next page.  |

## Details

Find products across retailers that match an image URL, with offers.

---
Machine-readable: [`catalog/models/channel3/image-search.json`](../../../catalog/models/channel3/image-search.json) · Store page: https://www.sandbase.ai/model/channel3/image-search
