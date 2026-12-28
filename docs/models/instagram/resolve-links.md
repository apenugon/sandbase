# Instagram Post Link Resolver API: pricing, parameters and code examples

`instagram/resolve-links` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fresolve-links#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Resolve an Instagram post URL, shortcode, or numeric media ID into standard platform identifiers. Returns the canonical URL, shortcode, and numeric media ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fresolve-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fresolve-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/resolve-links", "text": "https://www.instagram.com/p/DbYmqpplO_N/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/resolve-links', {'text': 'https://www.instagram.com/p/DbYmqpplO_N/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/resolve-links", {
  "text": "https://www.instagram.com/p/DbYmqpplO_N/"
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
	result, err := c.Run(ctx, "instagram/resolve-links", sandbase.Params{
		"text": "https://www.instagram.com/p/DbYmqpplO_N/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/resolve-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | One post link, shortcode or numeric post ID, such as https://www.instagram.com/p/<shortcode>/.  |

## Details

This endpoint converts an Instagram post reference into standard post identifiers. It returns the canonical URL, alphanumeric shortcode, and numeric media ID. You provide a single post URL, shortcode, or numeric post ID in the request body.

### Use cases

- Extracting numeric media IDs from user-submitted Instagram links.
- Normalizing various post URL variations into canonical web links.
- Converting post shortcodes into internal database IDs for tracking.
- Validating and parsing Instagram post inputs across ingested datasets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/resolve-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "https://www.instagram.com/p/DbYmqpplO_N/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `text` | string | Yes | One post link, shortcode or numeric post ID, such as https://www.instagram.com/p/<shortcode>/. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "resolve_links",
  "platform": "instagram",
  "results": {
    "media_id": "3952078729724096461",
    "platform": "instagram",
    "shortcode": "DbYmqpplO_N",
    "url": "https://www.instagram.com/p/DbYmqpplO_N/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The resolution action performed by the service. |
| `platform` | The platform identified for the request. |
| `results` | An object containing the resolved post identifiers. |
| `results.media_id` | The unique numeric identifier of the post. |
| `results.platform` | The platform associated with the resolved post. |
| `results.shortcode` | The alphanumeric shortcode found in the post URL. |
| `results.url` | The canonical web URL of the post. |

### Notes

- Accepts a full post link, an alphanumeric shortcode, or a numeric media ID.
- Only one link or identifier can be processed per request.
- This endpoint does not use pagination.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/resolve-links.json`](../../../catalog/models/instagram/resolve-links.json) · Store page: https://www.sandbase.ai/model/instagram/resolve-links
