# Google Hotels Photos API: pricing, parameters and code examples

`google-hotels/photos` · data API · Google Hotels · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-hotels.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-hotels%2Fphotos#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get photos of a hotel on Google Hotels by property token, with image URLs, categories and paging.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-hotels%2Fphotos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-hotels%2Fphotos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<property_token>` with the `property_token` from Google Hotels properties before running these examples.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-hotels/photos", "property_token": "<property_token>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-hotels/photos', {'property_token': '<property_token>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-hotels/photos", {
  "property_token": "<property_token>"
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
	result, err := c.Run(ctx, "google-hotels/photos", sandbase.Params{
		"property_token": "<property_token>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-hotels/photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `property_token` | string | yes | Parameter defines unique identifier used to identify a Google Property. You can find `property_token` from Google Hotels Properties API.  |
| `json_restrictor` | string |  | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details.  |
| `next_page_token` | string |  | Parameter defines the next page token needed to retrieve the next batch of photos of a particular section.  |

## Details

Get photos of a hotel on Google Hotels by property token, with image URLs, categories and paging.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-hotels/photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_token": "CgsIlOPW65yHnZPwARAB"}'
```

The result is returned in `outputs[0].data` as structured JSON.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `property_token` | string | Yes | Parameter defines unique identifier used to identify a Google Property. You can find `property_token` from Google Hotels Properties API. |
| `next_page_token` | string | No | Parameter defines the next page token needed to retrieve the next batch of photos of a particular section. |
| `json_restrictor` | string | No | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details. |

### Pricing

$0.010 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-hotels/photos.json`](../../../catalog/models/google-hotels/photos.json) · Store page: https://www.sandbase.ai/model/google-hotels/photos
