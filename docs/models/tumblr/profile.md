# Tumblr Blog Profile Details API: pricing, parameters and code examples

`tumblr/profile` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile metadata and blog information for a Tumblr username.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/profile", "username": "staff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/profile', {'username': 'staff'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tumblr/profile", {
  "username": "staff"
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
	result, err := c.Run(ctx, "tumblr/profile", sandbase.Params{
		"username": "staff",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tumblr/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only.  |

## Details

This endpoint retrieves public blog information from Tumblr, including display names, blog URLs, and activity timestamps. It requires a Tumblr username or blog subdomain as input.

### Use cases

- Verify whether a specific Tumblr blog exists and retrieve its official display name.
- Check the most recent post timestamp to identify active blogs.
- Resolve a Tumblr username into its canonical blog web address.
- Ingest public Tumblr profile details into a creator analytics database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "staff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "tumblr",
  "results": {
    "display_name": "Tumblr Staff",
    "latest_post_at": "2026-11-12T18:58:29+00:00",
    "platform": "tumblr",
    "url": "https://staff.tumblr.com/",
    "username": "staff"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The query type executed by the platform. |
| `platform` | The social network queried for the request. |
| `results` | The container object holding the blog profile details. |
| `results.display_name` | The public title or display name of the blog. |
| `results.latest_post_at` | The ISO 8601 timestamp of the blog's most recent post. |
| `results.platform` | The platform name associated with the blog result. |
| `results.url` | The full web address of the Tumblr blog. |
| `results.username` | The short handle or subdomain of the blog. |

### Notes

- Pass only the blog short name or subdomain rather than a full address containing 'https://'.
- The endpoint returns data exclusively for public blogs.
- Timestamps use ISO 8601 format with UTC offset.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/profile.json`](../../../catalog/models/tumblr/profile.json) · Store page: https://www.sandbase.ai/model/tumblr/profile
