# Behance Profile Details API: pricing, parameters and code examples

`behance/profile` · data API · Behance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/behance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=behance%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up Behance user profile information using an account handle. Returns public account metadata and profile attributes for the matching user.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=behance%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=behance%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "behance/profile", "username": "adobe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('behance/profile', {'username': 'adobe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("behance/profile", {
  "username": "adobe"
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
	result, err := c.Run(ctx, "behance/profile", sandbase.Params{
		"username": "adobe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/behance/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Behance username extracted from the profile URL path, excluding @ symbols, slashes, or domain names (for example, <username> in behance.net/<username>). The profile action searches this string and returns…  |

## Details

Retrieve Behance profile information by providing a username. The endpoint searches the handle and returns matching account data and public metrics. Certain optional fields such as occupation, banner URL, following count, web links, and work positions may be absent from the results.

### Use cases

- Verify the identity and profile existence of a designer before collaboration.
- Ingest portfolio metadata into a talent discovery and evaluation index.
- Display public Behance artist statistics and details within an internal dashboard.
- Cross-reference design portfolio handles to enrich professional profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/behance/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "adobe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Behance username extracted from the profile URL path, excluding @ symbols, slashes, or domain names (for example, <username> in behance.net/<username>). The profile action searches this string and returns the first matching profile result; verify the returned username to confirm account ownership. |

### Notes

- Supply the username extracted from the profile URL path without '@' symbols, slashes, or domain prefixes.
- The search returns the first matching profile, so verify the returned handle to confirm account ownership.
- Fields such as occupation, banner_url, following_count, created_at, web_links, and work_positions are omitted on most requests.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/behance/profile.json`](../../../catalog/models/behance/profile.json) · Store page: https://www.sandbase.ai/model/behance/profile
