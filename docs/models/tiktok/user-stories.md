# TikTok User Stories API: pricing, parameters and code examples

`tiktok/user-stories` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fuser-stories#inspect)

**Price:** variable (reference: $0.0011) · **Modes:** sync

Get active public stories and engagement metrics for a TikTok user by handle.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0011**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fuser-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fuser-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/user-stories", "handle": "jasonderulo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/user-stories', {'handle': 'jasonderulo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/user-stories", {
  "handle": "jasonderulo"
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
	result, err := c.Run(ctx, "tiktok/user-stories", sandbase.Params{
		"handle": "jasonderulo",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/user-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | TikTok username, without the @ (e.g. "jasonderulo").  |

## Details

Retrieve active public stories for a given TikTok user handle, including media links, timestamps, and engagement metrics. The endpoint requires a TikTok username string without the leading symbol. If the target user has no active stories or does not exist, the response indicates the missing status.

### Use cases

- Monitor recent media shared by brand partners to track active marketing campaigns.
- Archive ephemeral video and image links before they reach their expiration time.
- Track view and engagement counts on ephemeral posts for competitive intelligence.
- Verify whether a specific influencer currently has active stories before launching promotional outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/user-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "jasonderulo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | TikTok username, without the @ (e.g. "jasonderulo"). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": null,
  "found": false,
  "reason": "not_found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | Contains story details when present, or null if no active stories exist for the requested user. |
| `found` | Indicates whether stories or the requested user profile were located. |
| `reason` | Specifies the status code explaining why stories are missing, such as not_found. |

### Notes

- The handle parameter must be a TikTok username string provided without the leading @ symbol.
- Returns null for the data field and not_found for the reason field when the user has no active stories or does not exist.
- The endpoint does not use pagination parameters.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0011 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok/user-stories.json`](../../../catalog/models/tiktok/user-stories.json) · Store page: https://www.sandbase.ai/model/tiktok/user-stories
