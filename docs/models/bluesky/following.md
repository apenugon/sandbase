# Bluesky Following List API: pricing, parameters and code examples

`bluesky/following` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Ffollowing#inspect)

**Price:** variable (reference: $0.00197) · **Modes:** sync

List the accounts that a specific Bluesky user follows, ordered newest first. Accepts a Bluesky handle, DID, or profile URL with optional pagination.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00197**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Ffollowing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Ffollowing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/following", "handle": "pfrazee.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/following', {'handle': 'pfrazee.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/following", {
  "handle": "pfrazee.com"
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
	result, err := c.Run(ctx, "bluesky/following", sandbase.Params{
		"handle": "pfrazee.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/following` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |
| `handle` | string | yes | Bluesky handle, e.g. "bsky.app" or "jay.bsky.team", with or without the @, a DID, or a bsky.app profile link.  |

## Details

This endpoint retrieves the accounts followed by a target Bluesky profile, sorted in reverse chronological order. It requires a handle, DID, or profile URL, with an optional pagination cursor for iterating through long lists. Results return each followed account's identifier, handle, display name, profile summary, and avatar link.

### Use cases

- Map social graphs and connection networks for specific Bluesky profiles.
- Discover niche accounts and content curators followed by industry experts.
- Audit outgoing follow lists for brand accounts or public figures.
- Export account relationship data to monitor community growth on the network.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/following" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "pfrazee.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Bluesky handle, e.g. "bsky.app" or "jay.bsky.team", with or without the @, a DID, or a bsky.app profile link. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_CRd-LPlyd-Ns-x7r2R-F_Q",
    "users": [
      {
        "avatarUrl": "https://cdn.bsky.app/img/avatar/plain/did:plc:rfqyqd6el63kkqckjrtq2xsi/bafkreif4i7mhs6nfzc4sz7ixpfmwu3wzvrkdfun5bb274wjxcy4qn5buhu",
        "createdUtc": 1681565918,
        "description": "building opencode.ai",
        "displayName": "dax",
        "handle": "thdxr.com",
        "id": "did:plc:rfqyqd6el63kkqckjrtq2xsi"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Boolean indicator showing whether the target user profile was located. |
| `data.nextCursor` | Pagination token used to fetch the next page of results. |
| `data.users[].id` | Decentralized Identifier (DID) of the followed account. |
| `data.users[].handle` | Bluesky handle of the followed account. |
| `data.users[].displayName` | Profile display name of the followed user. |
| `data.users[].description` | Profile bio text of the followed user. |
| `data.users[].avatarUrl` | Direct URL to the followed user's profile image. |
| `data.users[].createdUtc` | Unix timestamp in seconds indicating when the followed account was registered. |

### Notes

- The handle parameter accepts standard handles with or without an leading @, full DIDs, or complete bsky.app profile URLs.
- Accounts appear in reverse chronological order based on when they were followed.
- Pass the nextCursor value into the cursor parameter to navigate to the next page.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00197 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/following.json`](../../../catalog/models/bluesky/following.json) · Store page: https://www.sandbase.ai/model/bluesky/following
