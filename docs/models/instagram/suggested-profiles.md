# Instagram Suggested Profiles API: pricing, parameters and code examples

`instagram/suggested-profiles` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fsuggested-profiles#inspect)

**Price:** variable (reference: $0.015) · **Modes:** sync

List accounts that Instagram suggests as similar to a target public profile using its username. Returns recommended profiles with their handles, user IDs, verification flags, and avatar links.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.015**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fsuggested-profiles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fsuggested-profiles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/suggested-profiles", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/suggested-profiles', {'handle': 'nasa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/suggested-profiles", {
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
	result, err := c.Run(ctx, "instagram/suggested-profiles", sandbase.Params{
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

Same call via the path form: `POST /v1/api/instagram/suggested-profiles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Instagram username without the leading @.  |

## Details

This endpoint retrieves the full list of accounts suggested by Instagram for a designated public profile. It requires an Instagram handle provided without the leading symbol. The returned dataset contains profile details including user identifiers, display names, privacy flags, and avatar image URLs.

### Use cases

- Discover competitor accounts and relevant brands within the same industry vertical.
- Map influencer networks and identify prospective partners based on account similarity.
- Expand account watchlists for social listening and market analysis.
- Present relevant profile recommendations inside a social discovery dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/suggested-profiles" \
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
    "profiles": [
      {
        "avatarUrl": "https://scontent-mxp2-1.cdninstagram.com/v/t51.2885-19/147914317_206347881187291_3375997083502446859_n.jpg?stp=dst-jpg_s320x320_tt6&_nc_cat=111&_nc_map=urlge...",
        "displayName": "NASA's Perseverance Mars Rover",
        "private": false,
        "userId": "39238348084",
        "username": "perseverance.mars",
        "verified": true
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the query resolved and returned account recommendations. |
| `data.profiles[]` | List of user accounts suggested as related to the target profile. |
| `data.profiles[].userId` | Unique numeric identifier for the suggested account. |
| `data.profiles[].username` | Instagram handle of the suggested profile. |
| `data.profiles[].displayName` | Public name displayed on the suggested profile. |
| `data.profiles[].avatarUrl` | URL pointing to the suggested profile's avatar image. |
| `data.profiles[].verified` | True if the suggested account holds a verified badge, otherwise false. |
| `data.profiles[].private` | True if the suggested account is set to private, otherwise false. |

### Notes

- Provide the handle parameter without a leading @ symbol.
- Returns the comprehensive suggestion list matching the output of the Instagram mobile application.
- The found field indicates false if the targeted handle cannot be located or offers no suggested profiles.

### Pricing

Billed at the data source's reported cost for the call, at most $0.015 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/suggested-profiles.json`](../../../catalog/models/instagram/suggested-profiles.json) · Store page: https://www.sandbase.ai/model/instagram/suggested-profiles
