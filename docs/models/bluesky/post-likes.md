# Bluesky Post Likes API: pricing, parameters and code examples

`bluesky/post-likes` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-likes#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List user accounts that liked a specific Bluesky post using its post URL or AT URI.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-likes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-likes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-likes", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-likes', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/post-likes", {
  "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"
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
	result, err := c.Run(ctx, "bluesky/post-likes", sandbase.Params{
		"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/post-likes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI.  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint returns accounts that liked a designated Bluesky post. It accepts either a web post URL or an AT protocol URI and outputs user identifiers, handles, display names, profile descriptions, and avatar links. Callers can fetch subsequent pages of likers by supplying a pagination cursor.

### Use cases

- Analyze audience demographics by inspecting profiles that liked a specific post.
- Identify active community members interacting with target announcements.
- Export lists of likers to evaluate post reach across user segments.
- Monitor user overlap across accounts based on post interactions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-likes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_XoF4ZGI4VeyodK707jOykQ",
    "users": [
      {
        "avatarUrl": "https://cdn.bsky.app/img/avatar/plain/did:plc:duesuqnsborbtxfmzrufbzmq/bafkreid7gpr3yjdenjhiquu2wxigxh5vh3m46oeha3zcxkfomdux6m2llq",
        "createdUtc": 1798315364,
        "description": null,
        "displayName": null,
        "handle": "winston5e.bsky.social",
        "id": "did:plc:duesuqnsborbtxfmzrufbzmq"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Boolean indicating whether the requested post was located. |
| `data.nextCursor` | Pagination token used to retrieve the next page of likers. |
| `data.users[].id` | Decentralized Identifier (DID) of the account that liked the post. |
| `data.users[].handle` | Bluesky handle of the user account. |
| `data.users[].displayName` | Display name shown on the user profile, or null if unset. |
| `data.users[].avatarUrl` | Direct URL pointing to the user profile avatar image. |
| `data.users[].description` | Biography or profile description text for the user, or null if unset. |
| `data.users[].createdUtc` | Unix timestamp in seconds associated with the user record. |

### Notes

- Accepts either a standard bsky.app post URL or an at:// URI format in the url parameter.
- Pass nextCursor from the response into the cursor parameter to paginate through additional results.
- Profile fields such as displayName and description return null when left empty by the account holder.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-likes.json`](../../../catalog/models/bluesky/post-likes.json) · Store page: https://www.sandbase.ai/model/bluesky/post-likes
