# Instagram Profile Embed API: pricing, parameters and code examples

`instagram/embed` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fembed#inspect)

**Price:** about $0.0012 per call · **Modes:** sync

Fetch the public embed HTML for an Instagram profile by handle.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fembed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fembed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/embed", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/embed', {'handle': 'nasa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/embed", {
  "handle": "nasa"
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
	result, err := c.Run(ctx, "instagram/embed", sandbase.Params{
		"handle": "nasa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/embed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Instagram username without the leading @.  |

## Details

Returns the public embed page for an Instagram profile as a single HTML string. It needs one input, the `handle` of the account without the leading @.

### Use cases

- Render a profile card for an Instagram account inside your own page or dashboard.
- Parse the returned HTML to pull public profile details that the embed page shows.
- Check whether a handle resolves to a public embed page before you run deeper lookups.
- Archive a snapshot of how an account's embed page looked on a given day.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/embed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Instagram username without the leading @. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "html": "<!DOCTYPE html><html class=\"_9dls _ar44\" lang=\"en\" dir=\"ltr\"><head><link data-de…"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.html` | The full HTML document of the profile's embed page, returned as one string. Parse it or render it in an iframe. |
| `found` | `true` when the embed page was returned for the handle. A handle with no result returns `found: false`. |

### Notes

- Pass `handle` without the leading @, for example `nasa`.
- The response is raw HTML, not structured JSON. For structured profile fields such as counts and bio, call [Instagram Profile](/apis/instagram/profile) or [Instagram Basic Profile](/apis/instagram/basic-profile).
- To list an account's posts, use [Instagram User Posts (V1)](/apis/instagram/v1/user-posts).

### Pricing

Billed at the actual cost of each call, about $0.0012 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/embed.json`](../../../catalog/models/instagram/embed.json) · Store page: https://www.sandbase.ai/model/instagram/embed
