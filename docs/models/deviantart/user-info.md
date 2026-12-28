# DeviantArt Creator Profile Details API: pricing, parameters and code examples

`deviantart/user-info` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fuser-info#inspect)

**Price:** $0.003605 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile metrics and metadata for a DeviantArt creator using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fuser-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fuser-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/user-info", "username": "yuumei"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/user-info', {'username': 'yuumei'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/user-info", {
  "username": "yuumei"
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
	result, err := c.Run(ctx, "deviantart/user-info", sandbase.Params{
		"username": "yuumei",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/user-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A DeviantArt username such as yuumei, or a profile link such as https://www.deviantart.com/yuumei. Other forms are rejected before any charge.  |

## Details

This endpoint retrieves public profile information for a specified DeviantArt account. It returns engagement totals, watcher counts, deviation counts, and membership status. Requests require a DeviantArt username or direct profile link.

### Use cases

- Track watcher and pageview counts for artists over time.
- Verify DeviantArt membership tiers such as senior or core status.
- Inspect account metadata before cataloging digital artwork collections.
- Differentiate personal artist accounts from community group pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/user-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "yuumei"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A DeviantArt username such as yuumei, or a profile link such as https://www.deviantart.com/yuumei. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_info",
  "platform": "deviantart",
  "results": {
    "avatar_url": "https://a.deviantart.net/avatars-big/y/u/yuumei.jpg?6",
    "collected_at": "2026-12-27T09:03:22+00:00",
    "comment_count": 36191,
    "created_at": "2003-04-17T21:32:35-07:00",
    "favorite_count": 2560,
    "follower_count": 398501,
    "following_count": 196,
    "is_group": false,
    "platform": "deviantart",
    "post_count": 852,
    "tagline": "She who must not be named",
    "url": "https://www.deviantart.com/yuumei",
    "user_id": "391409",
    "user_type": "senior",
    "username": "yuumei",
    "uuid": "454c2ed9-5cc2-484f-8449-167203bd7623",
    "view_count": 22807277
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.username` | The handle identifying the creator on the platform. |
| `results.user_id` | The internal numerical identifier for the DeviantArt account. |
| `results.user_type` | The account membership level, such as regular, senior, or premium. |
| `results.follower_count` | The total number of watchers following the account. |
| `results.post_count` | The total number of deviations uploaded by the user. |
| `results.view_count` | The cumulative number of visits to the creator profile page. |
| `results.is_group` | Indicates whether the account represents a group rather than an individual artist. |
| `results.created_at` | The timestamp indicating when the user account joined the platform. |

### Notes

- Accepts either a plain username string or a full DeviantArt profile URL.
- Returns a single profile object per request without pagination.
- Inputs that do not match a valid username or URL format are rejected.

### Pricing

$0.003605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/user-info.json`](../../../catalog/models/deviantart/user-info.json) · Store page: https://www.sandbase.ai/model/deviantart/user-info
